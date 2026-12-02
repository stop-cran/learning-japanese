"""Supply exact corrected passages and the previously unavailable quiz evidence."""
import hashlib
import json
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path

from b171_panel import PROFILES, chunks

root = Path.cwd()
files = Path(__file__).parent
state = json.loads((files / "b183-panel-state.json").read_bytes())
packet = Path(state["packet"])
runs = files / "b183-review-runs"
initial = state["snapshot"]


def git(*args):
    return subprocess.check_output(
        ["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false",
         "-c", "core.autocrlf=false", *args])


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def put(name, value):
    path = packet / name
    assert not path.exists(), name
    text = value if isinstance(value, str) else json.dumps(value, ensure_ascii=False, indent=1) + "\n"
    assert len(text.encode("utf-8")) < 19500, name
    path.write_text(text, "utf-8", newline="\n")


def document(prefix, value):
    text = value if isinstance(value, str) else json.dumps(value, ensure_ascii=False, indent=1) + "\n"
    if len(text.encode("utf-8")) < 17000:
        put(prefix + ".txt", text)
    else:
        chunks(packet, prefix, text.splitlines())


head = git("rev-parse", "HEAD").decode().strip()
assert head == "83821d0894bc2c55948399dd78382e5916467769"
assert not git("status", "--porcelain").strip()
assert not list(packet.glob("confirm-*"))
last = ""
for name, (model, _) in PROFILES.items():
    trace = json.loads((runs / f"{name}-initial-trace.json").read_bytes())
    assert trace["dispatchModels"] == trace["responseModels"] == [model]
    assert len(trace["completeSharedArticlesVerified"]) == 28
    assert trace["maxConcurrentToolCalls"] == trace["maxToolRequestsPerResponse"] == 1
    assert last < trace["firstCall"] <= trace["lastEvent"]
    last = trace["lastEvent"]
articles = git("diff", "--name-only", initial, head, "--", "kanji", "words").decode().splitlines()
assert len(articles) == 9
for name in articles:
    old = git("show", initial + ":" + name).replace(b"\r\n", b"\n").split(b"---", 2)[1]
    new = git("show", head + ":" + name).replace(b"\r\n", b"\n").split(b"---", 2)[1]
    assert old == new, name
chunks(packet, "confirm-articles", [
    "FILE " + name + "\n" + git("show", head + ":" + name).decode() for name in articles])
chunks(packet, "confirm-diff", git(
    "diff", "--unified=3", initial, head, "--", "kanji", "words").decode().splitlines())
chunks(packet, "confirm-comparison", [
    "UNCHANGED FILE " + name + "\n" + git("show", head + ":" + name).decode()
    for name in ("kanji/眉.md", "kanji/眼.md", "words/眼鏡.md")])
entries = ET.fromstring(git("show", head + ":docs/n1-sources/batch-183-jmdict.xml"))
ids = {"1642800", "2662230", "2855337", "1040380", "1693760", "1280410",
       "1486290", "2862467", "1577670"}
selected = [entry for entry in entries if entry.findtext("ent_seq") in ids]
assert len(entries) == 201 and len(selected) == len(ids)
chunks(packet, "confirm-families", [ET.tostring(entry, encoding="unicode") for entry in selected])
external = json.loads(git("show", head + ":docs/n1-sources/batch-183-external-evidence.json"))
put("confirm-source-evidence.json", external)
ledger = json.loads(git("show", head + ":docs/n1-sources/batch-183-progress.json"))
put("confirm-ledger.json", ledger["sources"]["reviewCorrections"])

manifest = json.loads((files / f"b183-manifest-{head[:12]}.json").read_bytes())
assert manifest["snapshot"] == head and not manifest["missingOrMismatchedRuntimePaths"]
document("confirm-manifest", manifest)
put("confirm-package-check.txt", (files / f"b183-package-check-{head[:12]}.txt").read_text("utf-8"))
lint = json.loads((files / "b183-local-proofs.json").read_bytes())
assert not lint["newArticleLintErrors"] and not lint["newArticleLintWarnings"]
assert len(lint["preExistingLint"]["draft"]["errors"]) == 24
assert len(lint["preExistingLint"]["draft"]["warnings"]) == 80
document("confirm-local-proofs", lint)
put("confirm-batch-audit.json", (files / "b183-gates-confirmation/audit.txt").read_text("utf-8"))
gate_equal = {}
for name in ("quiz_safety", "reading_exposure", "reading_options", "lint", "word_quiz", "grammar"):
    old = files / ("b183-gates-review-supplement" if name in ("lint", "word_quiz")
                   else "b183-gates-prefreeze") / (name + ".txt")
    new = files / "b183-gates-confirmation" / (name + ".txt")
    assert old.read_bytes() == new.read_bytes()
    gate_equal[name] = digest(new)
carry_names = ("b183-kanji-meaning-proof.json", "b183-reverse-kanji.json",
               "b183-blind-regression.json", "b183-meaning-regressions.json",
               "b183-meaning-label-dossier.json")
put("confirm-selector-binding.json", {
    "initialSnapshot": initial, "candidate": head, "changedArticles": articles,
    "allSelectorHeadersByteIdentical": True,
    "carriedProofHashes": {name: digest(files / name) for name in carry_names},
    "rerunGateOutputHashes": gate_equal,
    "counts": {"families": 201, "frozenRows": 26, "cardScopedKeys": 14,
               "reciprocalPairs": 45, "publishedAdditions": 848, "absentAdditions": 380},
    "limits": "Earlier meaning, reverse and three-state samples carry forward by exact selector equality, not fresh execution. Word-reading and manifest/package checks were rerun on this candidate. Retained lint and the approximate reading-options report remain nonzero as disclosed.",
})
reading = json.loads((files / "b183-word-reading-proof.json").read_bytes())
assert reading["candidateCommit"] == head
assert reading["candidateManifestSha256"] == manifest["manifestSha256"]
document("confirm-word-reading", reading)
for name, prefix in (
    ("b183-kanji-meaning-proof.json", "confirm-kanji-meaning"),
    ("b183-reverse-kanji.json", "confirm-reverse-kanji"),
    ("b183-blind-regression.json", "confirm-blind-regression"),
):
    document(prefix, json.loads((files / name).read_bytes()))

meaning = json.loads((files / "b183-meaning-regressions.json").read_bytes())
dossier = json.loads((files / "b183-meaning-label-dossier.json").read_bytes())
assert dossier["snapshot"] == initial and dossier["allTargets"] == 45
assert len(dossier["labels"]) == 4083
by_id = {row["id"]: row for row in dossier["labels"]}
labels = {row["word"]: {"title": row["title"], "membership": {}} for row in dossier["labels"]}
for row in dossier["targets"]:
    for field, flag in (("modeledWords", "tier"), ("sampledWords", "sample"),
                        ("sampledOutsideModeledTier", "outside-tier")):
        for key in row[field]:
            labels[by_id[key]["word"]]["membership"].setdefault(row["target"], set()).add(flag)
for row in meaning["targets"]:
    for field, flag in (("newAtPrintedCutoff", "new-cutoff"), ("newSampledLabels", "new-sample")):
        for item in row[field]:
            assert labels[item["word"]]["title"] == item["title"]
            labels[item["word"]]["membership"].setdefault(row["target"], set()).add(flag)
chunks(packet, "confirm-labels", [
    word + " — " + item["title"] + " | " +
    "; ".join(target + ":" + ",".join(sorted(flags))
              for target, flags in sorted(item["membership"].items()))
    for word, item in sorted(labels.items())
])
put("confirm-word-meaning-scope.json", {
    "sourceSnapshot": initial, "candidateBySelectorEquality": head,
    "allTargets": [{"word": r["target"], "title": r["title"], "newArticle": r["newArticle"]}
                   for r in dossier["targets"]],
    "distinctLabels": len(labels), "directPairs": meaning["pairs"],
    "fullPairDraws": 11200, "partialPairDraws": 5600, "additionalTargetDraws": 4500,
    "legend": "Every actual label is printed once with complete target membership. tier is the retained cutoff approximation; sample is observed by the native-order port; outside-tier is a sampled label beyond that approximation. new-cutoff/new-sample compare against the named all-new-word-exclusions-removed counterfactual, not a published snapshot. No semantic filtering.",
    "limits": "Full label inventory and bounded ports/samples are evidence for semantic review, not semantic approval or exhaustive future-pool reachability.",
})
document("confirm-word-partial", meaning["partialPoolChecks"])
put("confirm-native-source.json", json.loads((files / "b183-native-source.json").read_bytes()))

common_files = sorted(p.name for prefix in (
    "confirm-articles", "confirm-diff", "confirm-families", "confirm-comparison")
    for p in packet.glob(prefix + "*.txt")) + ["confirm-source-evidence.json"]
all_files = sorted(p.name for p in packet.glob("confirm-*"))
common = (
    f"Original-reviewer confirmation of B183 {head} against {initial}. "
    f"The EXACT approved packet directory is {packet}. Do not remove the files or b183-packet directory "
    "segments from absolute paths. Earlier denied local reads requested nonexistent paths outside this directory, "
    "not the supplied packet files. No permission expansion is requested. If a local read fails, compare its path "
    "with the exact directory once; do not loop through parent directories. "
    "Your initial report remains in this session; no other review is supplied. "
    "Read every common file listed below completely. Check revised passages and scoped coverage in your original facet. "
    "Reconcile every own finding, optional suggestion and consequential limit as resolved, partially resolved, "
    "unresolved, withdrawn or optional. Supply separate facet and scoped-coverage verdicts; unassigned facets are not reviewed. "
    "Short source clauses are recovered from earlier successful author fetches, with timestamps and result hashes. "
    "They are supplied evidence, not your fresh web access. No native/device acceptance is claimed. "
    "Use one tool call per response, serially; no edits, commands, delegation or new permissions. Common files:\n"
    + "\n".join(str(packet / name) for name in common_files)
)
specific = {
    "claude": (
        "The free-use まなこ model is removed, not declared universally impossible. The remaining 寝ぼけ眼 example "
        "is supported by the complete 1642800 family and the short Kanjipedia clause. Verify the 眉間/ビカン and "
        "瞭らか/あき－らか clauses against your exact unresolved claims. The latter card now links the lexical entry. "
        "The separate しょうし clarification does not invalidate ガラス; historical framing around 皇子/みこ is removed. "
        "Check all changed passages. Omitted archaic senses and the optional 開眼 wording were not expanded."
    ),
    "gpt": (
        "Read EVERY confirm-* evidence file listed below completely, not guessed shortened paths. Resolve the 焦 "
        "note and your consequential semantic/reverse coverage limits. Complete current labels for ALL 18 new words "
        "and all direct-pair counterparts (45 targets, 4083 distinct labels) are printed with target membership, "
        "including every outside-tier sampled label and cutoff change. All raw kanji partial/full/reverse and "
        "three-state 盲 cases are supplied. Read actual labels rather than inferring safety from their counts or hashes. "
        "No selector header changed after the initial proofs; six rerun diagnostics are byte-identical. Inspect the "
        "carry-forward limitation rather than calling these fresh samples. The native source remains the verified "
        "revision in the source record. The current manifest and word-reading proof are bound to the corrected commit. "
        "All complete evidence files:\n" + "\n".join(str(packet / name) for name in all_files)
    ),
    "grok": (
        "Review the same bounded changes against your findings. The ガラス no-split warning was already limited "
        "to that reading; the added しょうし sentence clarifies a separate dictionary reading rather than correcting "
        "ガラス. 子 now explains the whole-word spelling. The unsupported free-use まなこ example is removed; the "
        "remaining fixed expression has its complete family. 睦/瞭 no longer use below or priority/query jargon. "
        "The 皇子/みこ historical framing is removed and 硝煙 now explains the long しょう. No extra がんきょう lesson "
        "or full sensitive-sense list was added. Assess remaining suggestions proportionately, without required expansion."
    ),
}
for name in PROFILES:
    put(f"{name}-followup-task.txt", common + "\n\n" + specific[name] + "\n")
(runs / "followup-snapshot").write_text(head + "\n", "ascii")
inventory = {p.name: {"bytes": p.stat().st_size, "sha256": digest(p)}
             for p in sorted(packet.glob("confirm-*"))}
assert all(row["bytes"] < 20000 for row in inventory.values())
put("confirmation-inventory.json", {"snapshot": head, "files": inventory})
print(json.dumps({"snapshot": head, "changedArticles": len(articles),
                  "confirmationFiles": len(inventory), "commonFiles": len(common_files),
                  "completeFamiliesSupplied": len(selected), "distinctLabels": len(labels)}))
