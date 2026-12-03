"""Build a bounded common packet from the signed B191 review candidate."""
from pathlib import Path
import hashlib
import io
import json
import re
import subprocess
import tarfile
import xml.etree.ElementTree as ET

import yaml

root = Path.cwd()
files = Path(__file__).parent


def git(*args):
    return subprocess.check_output(
        ["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false", *args], cwd=root)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def blob(name):
    return git("show", snapshot + ":" + name)


def text(name):
    return blob(name).decode("utf-8").replace("\r\n", "\n")


assert not git("status", "--porcelain").strip()
snapshot = git("rev-parse", "HEAD").decode().strip()
ledger = json.loads(blob("docs/n1-sources/batch-191-progress.json"))
manifest = json.loads(blob("manifest.json"))
assert ledger["batch"] == "191" and snapshot != ledger["baseCommit"]
packet = files / ("b191-packet-" + snapshot[:12])
packet.mkdir(exist_ok=False)


def put(name, value):
    data = value.rstrip() + "\n"
    assert len(data.encode("utf-8")) <= 17000, (name, len(data.encode("utf-8")))
    (packet / name).write_text(data, "utf-8", newline="\n")


def documents(prefix, items):
    groups, current = [], ""
    for item in items:
        if len(item.encode("utf-8")) > 16500:
            parts = item.splitlines(keepends=True)
        else:
            parts = [item if item.endswith("\n") else item + "\n"]
        for part in parts:
            assert len(part.encode("utf-8")) <= 16500, prefix
            if len((current + part).encode("utf-8")) > 16500:
                groups.append(current)
                current = ""
            current += part
    if current:
        groups.append(current)
    for i, group in enumerate(groups, 1):
        put(f"{prefix}-{i:02d}.txt", group)


def document(prefix, value):
    documents(prefix, value.splitlines(keepends=True))


def json_document(prefix, value):
    document(prefix, json.dumps(value, ensure_ascii=False, indent=1))


new = [f"kanji/{ch}.md" for ch in ledger["membership"]]
new += sorted({r["article"] for r in ledger["supportMappings"] if r["newArticle"]})
reused = sorted({r["article"] for r in ledger["changedReusedPassages"]})
assert len(new) == 27 and len(reused) == 18
for name in new:
    put(name.replace("/", "-"), "FILE " + name + "\n" + text(name))
documents("reused", ["FILE " + name + "\n" + text(name) for name in reused])
document("changed", git("diff", "--unified=3", ledger["baseCommit"], snapshot,
                         "--", *reused).decode("utf-8"))
comparisons = set()
for name in new + reused:
    content = text(name)
    meta = yaml.safe_load(content.split("---", 2)[1])
    category = name.split("/")[0]
    for field in ("distractors", "quiz_exclusions"):
        comparisons.update(f"{category}/{other}.md" for other in meta.get(field, []))
    for target in re.findall(r"\]\(([^)#]+\.md)(?:#[^)]*)?\)", content):
        if target.startswith(("https:", "http:")):
            continue
        path = (root / Path(name).parent / target).resolve()
        if path.parent.name in ("kanji", "words"):
            comparisons.add(path.relative_to(root).as_posix())
comparisons -= set(new + reused)
documents("comparison", ["FILE " + name + "\n" + text(name) for name in sorted(comparisons)])

entries = ET.fromstring(text("docs/n1-sources/batch-191-jmdict.xml"))
assert len(entries) == 172
primary = {eid for r in ledger["supportMappings"] for eid in r["entryIds"]}
for group, wanted in (("primary", True), ("families", False)):
    documents(group, [ET.tostring(e, encoding="unicode") for e in entries
                      if (e.findtext("ent_seq") in primary) == wanted])
index = json.loads(blob("docs/n1-sources/source-index.json"))
json_document("frozen", [r for r in index if r["kanji"] in ledger["membership"]])
json_document("pin", json.loads(blob("docs/n1-sources/continuation-20261201-inputs.json")))
json_document("stroke-evidence", json.loads(blob("docs/n1-sources/batch-191-stroke-evidence.json")))


def neutral(value):
    hidden = {"authorCorrections", "provisionalDecisions", "reuseDecisions",
              "readingSafetyEvidence", "meaningChoiceEvidence"}
    if isinstance(value, dict):
        return {k: neutral(v) for k, v in value.items() if k not in hidden}
    if isinstance(value, list):
        return [neutral(v) for v in value]
    return value


json_document("external", neutral(json.loads(blob("docs/n1-sources/batch-191-external-evidence.json"))))
json_document("source-record", neutral(ledger["sources"]))
for field in ("supportMappings", "supplementaryMappings", "requiredReciprocalPairs",
              "readingDispositions", "curatedProjection", "quizAudit", "wordQuizAudit",
              "kanjiQuizAudit", "accounting"):
    value = ledger[field]
    if field in ("wordQuizAudit", "kanjiQuizAudit"):
        value = {k: v for k, v in value.items() if k != "evidence"}
    json_document("quiz-" + field, value)

proof_names = ["b191-local-proofs.json", "b191-reverse-kanji.json",
               "b191-word-reading-proof.json", "b191-kanji-meaning-proof.json",
               "b191-native-source.json", "b191-reading-regressions-corrected-green.json"]
for name in proof_names:
    data = json.loads((files / name).read_bytes())
    if name == "b191-local-proofs.json":
        for row in data["verifiedLegacyStructureErrors"]:
            row.pop("disposition", None)
    json_document(Path(name).stem, data)
for name in ("audit", "quiz_safety", "reading_exposure", "reading_options", "meta_scan", "word_quiz"):
    document("gate-" + name, (files / "b191-gates-corrected" / (name + ".txt")).read_text("utf-8"))
for name in ("lint", "budget", "grammar"):
    document("gate-initial-" + name, (files / "b191-gates-initial" / (name + ".txt")).read_text("utf-8"))
document("unittest", (files / "b191-unittest.txt").read_text("utf-8-sig"))

meaning = json.loads((files / "b191-meaning-regressions.json").read_bytes())
unique = {}
for row in meaning["targets"]:
    selected = {k: row[k] for k in ("currentModeledTier", "newAtPrintedCutoff",
                                   "newSampledLabels", "sampledOutsidePrintedTier")}
    if row["target"] in unique:
        assert unique[row["target"]] == selected
    unique[row["target"]] = selected
assert {Path(n).stem for n in new if n.startswith("words/")} <= unique.keys()
labels = {}
for row in unique.values():
    for candidates in row.values():
        for candidate in candidates:
            assert candidate["word"] not in labels or labels[candidate["word"]] == candidate["title"]
            labels[candidate["word"]] = candidate["title"]
ids = {w: f"L{i:04d}" for i, w in enumerate(sorted(labels), 1)}
documents("meaning-labels", [f"{ids[w]}: {w} — {labels[w]}" for w in sorted(labels)])
for i, (target, row) in enumerate(sorted(unique.items()), 1):
    json_document(f"meaning-reach-{i:02d}", {
        "target": target, **{k: [ids[c["word"]] for c in value] for k, value in row.items()}
    })
json_document("meaning-pairs", {
    "nativeRevision": meaning["nativeRevision"], "pairs": meaning["pairs"],
    "partialPoolChecks": meaning["partialPoolChecks"], "limits": meaning["limits"],
    "dossierMethod": "Exact deduplication of existing proof vectors; no semantic filtering or new draws. The union contains every modeled candidate and every sample outside those tiers. It does not identify which inside-tier candidates were sampled."
})

for name in ("b191-native-Words.kt", "b191-native-QuizBuilder.kt", "b191-native-KanjiReadings.kt",
             "b191_word_reading.py", "b173_word_reading_proof.py",
             "b191_reading_regressions.py", "b191_extra_proofs.py",
             "b190-kanji-meaning-effective.py", "b190_meaning_regressions.py",
             "b176_meaning_regressions.py", "b173_meaning_regressions.py",
             "b190-reverse-effective.py", "b171_reverse_kanji.py"):
    document(Path(name).stem + "-port", (files / name).read_text("utf-8"))
for name in ("reading_options.py", "reading_exposure.py"):
    document(name[:-3] + "-port", text("docs/n1-handoffs/2026-11-25/code/lean/" + name))

bindings = {}
for name in new + reused:
    raw = blob(name)
    assert sha(raw.replace(b"\r\n", b"\n")) == manifest["files"][name]
    bindings[name] = {"rawGitBlobSha256": sha(raw),
                      "canonicalManifestSha256": manifest["files"][name],
                      "rawContainsCRLF": b"\r\n" in raw}
json_document("article-hash-bindings", {
    "snapshot": snapshot, "articles": bindings,
    "convention": "Raw Git blobs preserve inherited line endings. Manifest hashes normalize CRLF to LF. Packet text adds FILE citation labels; inventory hashes bind that separate payload."
})
manifest_record = json.loads((files / f"b191-manifest-{snapshot[:12]}.json").read_bytes())
assert manifest_record["snapshot"] == snapshot and manifest_record["verifiedRuntimeHashes"] == 10917
json_document("manifest", manifest_record)
package = files / f"b191-package-check-{snapshot[:12]}.txt"
package_text = package.read_text("utf-8-sig")
assert snapshot in package_text and "total 10918 files" in package_text
document("package-check", package_text)
json_document("proof-bindings", {
    "snapshot": snapshot, "baseCommit": ledger["baseCommit"],
    "contentVersion": manifest["contentVersion"],
    "files": {name: sha((files / name).read_bytes()) for name in
              proof_names + ["b191-meaning-regressions.json", "b191_document_scorecard.json"]},
    "timing": "Bounded author proofs precede the signed candidate and bind unchanged runtime bytes. Manifest and package verification use the committed snapshot. No independent approval or publication is inferred."
})
instructions = text(".github/copilot-instructions.md")
rubric = instructions.split("## Grammar exercises")[0]
rubric += "\n## Independent review and reconciliation\n" + instructions.split(
    "## Independent review and reconciliation", 1)[1].split("## Large card expansions")[0]
document("rubric", rubric)
document("format", text(".github/instructions/content-structure.instructions.md"))
document("content-contract", text("docs/content-format.md"))
json_document("render-evidence", {
    "contentVersion": manifest["contentVersion"],
    "renderer": "GitHub Markdown API; local responsive CSS; headless Edge. Not native Android.",
    "desktop": [1280, 900], "mobile": [390, 844], "capturedArticles": new + reused,
    "captureRecordSha256": sha((files / "b191-render-final" / "results.json").read_bytes()),
    "screenshotsDirectory": str(files / "b191-render-final"),
    "limits": "Screenshots are available through normal view permission. No native/phone acceptance. Two unrelated whole-file readability diagnostics on 胸 and 訴 also occur at the exact base."
})

put("snapshot.txt", f"""Snapshot: {snapshot}
Base: {ledger['baseCommit']}
Content version: {manifest['contentVersion']}
Ten new kanji: 褒 襟 襲 覇 訂 託 訟 詐 詔 詠.
Seventeen new words and eighteen reused articles; 35 required reciprocal mappings.
The common shared sample is all 27 kanji-*.md/words-*.md files and all reused-*.txt.
The actual reused diff is in changed-*.txt. FILE labels identify repository citations, not filesystem paths.
172 complete pinned dictionary families are supplied in primary-* and families-*.
Comparison scope: {len(comparisons)} complete baseline articles; these include links from reused articles for context.
Meaning evidence covers 70 direct word pairs, 140 directional partial fixtures, {len(unique)} target vectors and {len(labels)} distinct unfiltered labels.
Kanji evidence covers 44 direct pairs, 132 partial fixtures and 53 full-pool targets.
The reading exposure report has no production, plain-Starter or non-name one-holder hits. Nine latent inventories and one name-only one-holder case remain explicit; arbitrary pools are not certified.
Word-reading proof checks 17 new targets, including separately sourced alternative 世襲/せいしゅう and classical 詠む/ながむ without changing the runtime dictionary cache.
Reverse proof uses exact base blobs: 10 meaning fallback prompts and 23 reading checks, no newly drawable non-name or name-only keys in those bounded pools.
The current validator/auditor and 488 content-tool tests pass. Raw legacy lint remains red: 17 new obsolete structure/phonetic schema diagnostics, one alternate-primary-array warning, and 14 unchanged baseline errors. Complete raw outputs and exact-base reconciliation are supplied; neither a red count nor a passing mechanical check is linguistic approval.
The signed candidate verifies 10,917 runtime hashes; package evidence is for this exact commit.
Accepted delivery at base is 928/1228 additions (922 N1 and six preserved N2), with 300 absent. These ten draft additions are not yet published.
No native-speaker, Android or phone acceptance is claimed. Native source hashes and Python ports are supplied, not a native execution.
Initial reviewers receive the same packet and no other reviewer reports or author adjudication. Source observations are supplied evidence, not fresh external verification by a reviewer.
Read complete new/reused articles and the full applicable dictionary families and comparison articles for the assigned facet. No mandatory finding quota.
Report the assigned facet and scoped coverage separately for each article; leave unassigned facets UNVERIFIED. Identify consequential unresolved claims and exact evidence limits.
All packet files except inventory.json are at most 17,000 UTF-8 bytes; paginate inventory if needed. If a view is truncated, complete the missing range. Stop on denied access instead of trying an alternate reader or path.
""")
inventory = {p.name: {"bytes": p.stat().st_size, "sha256": sha(p.read_bytes()),
                       "lines": len(p.read_text("utf-8").splitlines())}
             for p in sorted(packet.iterdir())}
(packet / "inventory.json").write_text(json.dumps(inventory, ensure_ascii=False, indent=1) + "\n", "utf-8")
(files / "b191-panel-state.json").write_text(json.dumps({
    "snapshot": snapshot, "base": ledger["baseCommit"], "packet": str(packet),
    "commonNewArticles": new, "commonReusedArticles": reused,
    "comparisonArticles": sorted(comparisons), "packetFiles": len(inventory),
    "meaningTargets": len(unique), "distinctMeaningLabels": len(labels)
}, ensure_ascii=False, indent=2) + "\n", "utf-8")
print(json.dumps({"snapshot": snapshot, "packet": str(packet), "files": len(inventory),
                  "comparisonArticles": len(comparisons), "meaningTargets": len(unique),
                  "distinctMeaningLabels": len(labels)}, ensure_ascii=False))
