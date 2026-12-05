"""Freeze the corrected B198 content, exact changes and bounded confirmation evidence."""
import hashlib
import io
import json
import subprocess
import tarfile
import xml.etree.ElementTree as ET
from pathlib import Path

import yaml

F, root = Path(__file__).parent, Path.cwd()
initial = "181eda62b441b4be3b8df5c191a7a81acfed2cc5"
base = "3011533ca283f8ee0205272ed98da8b37610b61b"
git = lambda *a: subprocess.check_output(
    ["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false", *a])
sha = lambda b: hashlib.sha256(b).hexdigest()
encode = lambda obj: (json.dumps(obj, ensure_ascii=False, indent=2) + "\n").encode()
load = lambda name: json.loads((F / name).read_bytes())
final = git("rev-parse", "HEAD").decode().strip()
assert git("rev-parse", "HEAD^").decode().strip() == initial
assert not git("status", "--porcelain").strip()
packet = F / ("b198-confirm-" + final[:12])
packet.mkdir(exist_ok=True)


def save(name, value):
    data = value.encode("utf-8") if isinstance(value, str) else value
    path = packet / name
    if path.exists():
        assert path.read_bytes() == data, path
    else:
        path.write_bytes(data)


def chunks(prefix, text="", blocks=None):
    pieces, group, size = [], [], 0
    for block in (blocks if blocks is not None else text.splitlines(keepends=True)):
        assert len(block.encode()) <= 16500, prefix
        if group and size + len(block.encode()) > 16500:
            pieces.append("".join(group))
            group, size = [], 0
        group.append(block)
        size += len(block.encode())
    if group:
        pieces.append("".join(group))
    for index, value in enumerate(pieces, 1):
        save(f"{prefix}-{index:02}.txt", value)


def articles(commit):
    with tarfile.open(fileobj=io.BytesIO(
            git("-c", "core.autocrlf=false", "archive", commit, "--", "kanji", "words"))) as archive:
        return {member.name: archive.extractfile(member).read()
                for member in archive if member.isfile() and member.name.endswith(".md")}


old, current = articles(initial), articles(final)
assert old.keys() == current.keys()
header_changes, body_changes = {}, []
for name in current:
    oh, ob = old[name].decode().split("---", 2)[1:]
    nh, nb = current[name].decode().split("---", 2)[1:]
    before, after = yaml.safe_load(oh), yaml.safe_load(nh)
    if before != after:
        delta = {key: {"before": before.get(key), "after": after.get(key)}
                 for key in before.keys() | after.keys() if before.get(key) != after.get(key)}
        header_changes[name] = delta
    if ob != nb:
        body_changes.append(name)
assert {name: set(delta) for name, delta in header_changes.items()} == {
    "kanji/鎮.md": {"quiz_exclusions", "distractors"},
    "words/闘争.md": {"quiz_exclusions"}, "words/閲覧.md": {"quiz_exclusions"},
}
assert set(body_changes) == {"kanji/鍛.md", "kanji/鎌.md", "kanji/鎮.md"}
paths = git("diff", "--name-only", initial, final).decode().splitlines()
runtime = [name for name in paths if name.startswith(("kanji/", "words/"))]
assert len(paths) == 7 and len(runtime) == 5
manifest = json.loads(git("show", final + ":manifest.json"))
assert manifest["contentVersion"] == "3bcb3157f425efb6"
ledger_path = "docs/n1-sources/batch-198-progress.json"
ledger = json.loads(git("show", final + ":" + ledger_path))
prior = json.loads(git("show", initial + ":" + ledger_path))
for key in ("membership", "readingDispositions", "supportMappings", "requiredReciprocalPairs",
            "dictionaryPackets", "curatedProjection", "changedReusedPassages", "sources"):
    assert ledger[key] == prior[key], key
save("selector-binding.json", encode({
    "initialSnapshot": initial, "snapshot": final, "contentVersion": manifest["contentVersion"],
    "kanjiArticles": sum(name.startswith("kanji/") for name in current),
    "wordArticles": sum(name.startswith("words/") for name in current),
    "onlyChangedHeaders": header_changes, "changedBodies": body_changes,
    "unchangedTitlesReadingsCurationLevelsIdentities": True,
    "changedSharedDistractor": "Only 鎮 changes 詰 to 銅. Meaning and reading option selection share that list; corrected reading and reverse evidence is supplied.",
    "limits": "All committed header fields were compared. This binds inputs, not semantic correctness or native execution.",
}))
save("learner.diff", git("diff", "--no-color", "--unified=5", initial, final, "--", *runtime))
chunks("articles", blocks=[
    f"SNAPSHOT {final}\nFILE {name}\n" + current[name].decode() + "\n" for name in runtime])
counterparts = ["kanji/銅.md", "kanji/詰.md", "words/紛糾.md", "words/視聴.md"]
assert all(current[name] == old[name] for name in counterparts)
chunks("counterparts", blocks=[
    f"UNCHANGED COUNTERPART AT {final}\nFILE {name}\n" + current[name].decode() + "\n"
    for name in counterparts])
for facet in ("correctness", "consistency", "comprehensibility"):
    save("original-" + facet + ".txt",
         (F / "b198-review-runs" / (facet + "-report-1.md")).read_bytes())
save("original-correctness-erratum.txt", (F / "b198-review-runs/correctness-report-2.md").read_bytes())

entries = {entry.findtext("ent_seq"): entry
           for entry in ET.fromstring(git("show", final + ":docs/n1-sources/batch-198-jmdict.xml"))}
extra = ET.parse(F / "b198-review-fix-families.xml").getroot()
for entry in extra:
    key = entry.findtext("ent_seq")
    if key in entries:
        assert ET.canonicalize(ET.tostring(entries[key]), strip_text=True) == \
            ET.canonicalize(ET.tostring(entry), strip_text=True), key
    entries[key] = entry
ids = ["1175380", "1312070", "1451020", "1505040", "1380250", "1852260"]
chunks("families", blocks=[ET.tostring(entries[key], encoding="unicode") + "\n" for key in ids])
save("supplemental-family-selection.json", (F / "b198-review-fix-selection.json").read_bytes())
chunks("source-record", git("show", final + ":" + ledger_path).decode())
save("source-record.diff", git("diff", "--no-color", "--unified=3", initial, final, "--", ledger_path))

preview = load("b198-review-preview/inventory.json")
captures = load("b198-render-review-fixes/results.json")
scroll = load("b198-scroll-review-fixes/results.json")
inventory = {row["article"]: row for row in preview["articles"]}
rendered = []
for name in body_changes:
    raw = (root / name).read_bytes()
    assert sha(raw) == inventory[name]["rawSha256"]
    assert current[name] == raw.replace(b"\r\n", b"\n")
    witnesses = [row for row in captures["captures"] if row["article"] == name]
    assert {row["viewport"] for row in witnesses} == {"desktop", "mobile"}
    table, = [row for row in scroll["records"] if row["article"] == name]
    images = []
    for folder, row in [("b198-render-review-fixes", row) for row in witnesses] + [
        ("b198-scroll-review-fixes", table)]:
        path = F / folder / row["screenshot"]
        assert sha(path.read_bytes()) == row["screenshotSha256"]
        images.append({"path": str(path), "sha256": row["screenshotSha256"]})
    rendered.append({"article": name, "committedSha256": sha(current[name]), "images": images})
unchanged_bodies = [{
    "article": name, "unchangedBodySha256": sha(current[name].split(b"---", 2)[2]),
    "originalPreviewPage": next(row["page"] for row in load("b198-preview/inventory.json")["articles"]
                                if row["article"] == name),
} for name in runtime if name not in body_changes]
save("render-binding.json", encode({
    "snapshot": final, "contentVersion": manifest["contentVersion"],
    "changedBodies": rendered, "guardOnlyBodies": unchanged_bodies,
    "renderer": preview["renderer"],
    "authorInspection": "All six corrected full pages and three real right-edge table captures inspected. The prior 23 new articles at both widths remain input-bound for unchanged bodies.",
    "limits": "Headless Edge browser evidence at 1280x900 and 390x844, not Android, physical phone, native fonts or touch discoverability.",
}))

checks = "b198-review-checks/"
k, w = load(checks + "b198-kanji-meaning-proof.json"), load(checks + "b198-meaning-regressions.json")
assert len(k["pairs"]) == 103 and len(w["pairs"]) == 125
save("all-pair-summary.json", encode({
    "kanjiPairs": len(k["pairs"]), "kanjiPartialCases": len(k["partialChecks"]),
    "kanjiFullPoolTargets": len(k["fullPoolChecks"]),
    "wordPairs": len(w["pairs"]), "wordDirectionalRows": len(w["targets"]),
    "wordPartialCases": len(w["partialPoolChecks"]),
    "artifacts": {name: sha((F / "b198-review-checks" / name).read_bytes()) for name in
                  ("b198-kanji-meaning-proof.json", "b198-meaning-regressions.json")},
    "limits": "Fresh corrected-working-tree Python ports, subsequently bound by unchanged committed inputs; not native runs. The all-pair counterfactual removes all new-card guards, not the original candidate. Use the actual word delta and before/current regression fixtures for the real correction.",
}))
pair_before, pair_after = load("b198-review-pairs-before.json"), load("b198-review-pairs-committed.json")
assert pair_after["gitHead"] == final and pair_after["successful"]
chunks("review-pairs", encode({"before": pair_before, "after": pair_after}).decode())
save("pair-regression-summary.json", encode({
    phase: {key: record[key] for key in ("initialSnapshot", "gitHead", "contentVersion",
                                        "poolCounts", "headerSha256", "successful", "testsRun",
                                        "failures", "errors", "limits")}
           | {"cases": {name: {key: item[key] for key in ("kind", "pair", "guarded", "partial")}
                        | {"full": [{key: value for key, value in row.items() if key != "labels"}
                                    | {"distinctLabels": len(row["labels"])} for row in item["full"]]}
                        for name, item in record["cases"].items()}}
    for phase, record in (("before", pair_before), ("corrected", pair_after))
}))
delta = load(checks + "b198-word-meaning-delta.json")
save("word-meaning-delta.json", encode({
    key: value for key, value in delta.items() if key != "targets"} | {
        "targets": [{key: value for key, value in row.items() if key != "currentModeledTier"}
                    | {"modeledLabels": len(row["currentModeledTier"])} for row in delta["targets"]],
        "fullArtifact": checks + "b198-word-meaning-delta.json",
        "fullArtifactSha256": sha((F / checks / "b198-word-meaning-delta.json").read_bytes()),
    }))
chunks("word-delta-details", encode(delta).decode())
unguarded = load(checks + "b198-unguarded-meaning.json")
new_words = {Path(row["article"]).stem for row in ledger["supportMappings"] if row["newArticle"]}
label_map = {}
for row in w["targets"] + unguarded["targets"]:
    if row["target"] not in new_words:
        continue
    labels = sorted((item["word"], item["title"]) for item in row["currentModeledTier"])
    assert row["target"] not in label_map or label_map[row["target"]] == labels
    label_map[row["target"]] = labels
assert set(label_map) == new_words
chunks("new-word-labels", "TARGET :: CANDIDATE :: DISPLAYED TITLE\n" + "".join(
    target + " :: " + name + " :: " + title + "\n"
    for target, labels in sorted(label_map.items()) for name, title in labels))
new_kanji = set(ledger["membership"])
kanji_records = [row for row in k["fullPoolChecks"] if row["target"] in new_kanji]
missing = new_kanji - {row["target"] for row in kanji_records}
for ch in sorted(missing):
    header = yaml.safe_load(current[f"kanji/{ch}.md"].decode().split("---", 2)[1])
    assert not header.get("quiz_exclusions"), ch
    kanji_records.append({"target": ch, "fixedMetadataOptions": [
        {"kanji": value, "title": yaml.safe_load(current[f"kanji/{value}.md"].decode().split("---", 2)[1])["title"]}
        for value in header["distractors"]],
        "limits": "Unpaired card: actual fixed metadata, not an all-pair draw receipt."})
save("new-kanji-choices.json", encode(kanji_records))
for name in ("b198-word-reading-proof.json", "b198-reverse-kanji.json", "b198-local-proofs.json"):
    chunks(name.removesuffix(".json"), (F / "b198-review-checks" / name).read_text("utf-8"))
save("metadata-delta.json", (F / "b198-review-checks/b198-meta-delta-3bcb3157f425efb6.json").read_bytes())
save("audit-after-ledger-sync.json", (F / "b198-review-checks/audit-after-ledger-sync.json").read_bytes())
save("raw-gates.json", (F / "b198-gates-review-fixes/results.json").read_bytes())
for name in ("reading_exposure", "reading_options", "quiz_safety"):
    chunks("gate-" + name, (F / "b198-gates-review-fixes" / (name + ".txt")).read_text("utf-8"))
save("manifest.json", (F / ("b198-manifest-" + final[:12] + ".json")).read_bytes())
save("package-check.txt", (F / ("b198-package-check-" + final[:12] + ".txt")).read_bytes())
save("readability-and-visual-inspection.json",
     (F / "b198-review-readability-3bcb3157f425efb6.json").read_bytes())
save("correction-hypotheses.txt",
     "Confirm against evidence, not agreement with the writer.\n"
     "The 鎮 fixed 詰 label has been replaced by 銅/copper; a direct 鎮–詰 exclusion also covers fallback. "
     "The shared distractor list affects reading choices, so those results and reverse evidence are supplied.\n"
     "闘争–紛糾 is a direct guard for the unqualified dispute label and the sourced labor-dispute sense, not Japanese interchangeability.\n"
     "Author-origin hypothesis, not a peer's linguistic finding: 閲覧–視聴 conservatively separates the broad English viewing "
     "button from written-material/page viewing. The Japanese uses remain distinct. The supplied JMdict family qualifies "
     "視聴 as (television) viewing; judge whether the unqualified displayed label warrants this direct guard. "
     "No usable external English-dictionary retrieval was obtained or relied on.\n"
     "鍛 now names 金 beside 段; 鎌 supplies an inline English idiom gloss and its existing full-family source ID1852260. "
     "No readings, titles, stable IDs, levels, source membership or selected senses were changed.\n"
     "Read only your original facet report. Initial reviews remain independent records; this is a correction confirmation.\n")
save("evidence-summary.txt",
     f"Snapshot {final}, contentVersion {manifest['contentVersion']}. Signed local, NOT published.\n"
     "10 new kanji, 13 new words, 14 reused articles, 28 reciprocal pairs, 20 raw reading dispositions "
     "(15 selected/5 recognition-only;14 offered keys),141 original complete source families. These counts are unchanged.\n"
     "Original raw corrected-tree gates: audit1,quiz_safety0,reading_exposure0,reading_options0,lint1,"
     "meta_scan0,word_quiz0,budget0,grammar0. The stale quizAudit label snapshot caused audit1; it is now "
     "synchronized and the separate official audit rerun passes. Do not relabel the first run green.\n"
     "Raw legacy lint remains42 errors/40 warnings:17 obsolete new structure/optional-field checks and2 "
     "verified alternate-spelling warnings;25 errors and38 warnings inherited. Baseline equality is not approval "
     "of every older explanation. The new metadata-delta receipt explicitly names uncommitted input, null snapshot "
     "and all scanned manifest hashes; the original incorrectly attributed receipt is retained, not rewritten.\n"
     "Fresh all-pair models:103 kanji pairs and125 word pairs. The word proof was rerun for the changed headers; "
     "the old123-pair proof is not substituted. The unpaired 鎌 word has its own new committed100-draw proof.\n"
     "The real two-word-guard delta restores only those initial headers; it is distinct from stripping all guards. "
     "The three four-card regression fixtures reproduce forward, reverse and third-target co-presence before and "
     "suppress it after. Pair co-presence is not a count of incorrect answers or a claim of bidirectional lexical equivalence.\n"
     "New-word label shards cover all13 new target modeled tiers. Kanji choices cover all10 new cards. "
     "Finite draws and approximate cutoff tiers cannot certify arbitrary custom/partial/multi-holder pools. "
     "The source record and supplied counterpart bodies allow bounded completion of initial coverage gaps, "
     "without certifying every old article or every possible display.\n"
     "The rendered three changed bodies and two unchanged guard-only word bodies are byte-bound. No native Android, "
     "physical phone, touch discovery, native speaker, future CI/ZIP or public delivery evidence is claimed.\n"
     "Published total remains998/1228,230 absent; this unpublished ten-card candidate is not yet counted delivered.\n")
save("overview.txt",
     f"B198 original-reviewer confirmation, not a new blind review.\nInitial {initial}\nCorrected {final}\nBase {base}\n"
     "Required for every facet: overview.txt,learner.diff,all articles-*.txt,your own original-<facet>.txt,"
     "selector-binding.json,evidence-summary.txt,correction-hypotheses.txt. Do not read another facet's original report.\n"
     "Correctness: also original-correctness-erratum.txt,complete families-*.txt and counterparts-*.txt. "
     "Check changed claims and regressions; preserve optional original findings as optional unless evidence changes.\n"
     "Consistency/quiz safety: also the complete source-record shards and diff,counterparts,families,all new-word-labels "
     "and new-kanji-choices,all-pair-summary,pair-regression-summary,word-meaning-delta,metadata-delta,manifest/package "
     "and relevant current reading/reverse gate evidence. Address the original bounded source/label/counterpart gaps "
     "explicitly; do not manufacture exhaustive coverage or a CLEAN verdict. Full raw proofs remain available by hash/path.\n"
     "Comprehensibility: render-binding.json and all9 referenced full-resolution images (six full pages and three "
     "right-edge reading tables). The two header-only word edits have unchanged bodies.\n"
     "Use one tool request per response; inspect each result before the next request. No batching,parallel calls,"
     "subagents or other reviewers' reports. Stop and report a permission denial; do not work around it.\n"
     "Reconcile findings as resolved/partially resolved/unresolved/withdrawn/optional, give separate scoped coverage "
     "and assigned-facet verdicts, exact read and image extents, actual observable model and limitations. "
     "A narrow clean correction review does not retroactively close an unreviewed original facet. "
     "Send one complete report to the writer when finished.\n")
contents = {p.name: {"sha256": sha(p.read_bytes()), "bytes": p.stat().st_size,
                     "lines": len(p.read_text("utf-8-sig").splitlines())}
            for p in packet.iterdir() if p.is_file() and p.name != "inventory.json"}
assert max(row["bytes"] for name, row in contents.items()
           if name.startswith(("articles-", "counterparts-", "families-", "new-word-labels-"))) <= 16500
save("inventory.json", encode(contents))
print(json.dumps({"snapshot": final, "packet": str(packet), "files": len(contents),
                  "changedArticles": len(runtime), "newWordLabelTargets": len(label_map)}, ensure_ascii=False))
