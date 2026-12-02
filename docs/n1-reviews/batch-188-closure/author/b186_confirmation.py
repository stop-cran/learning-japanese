"""Bind the revised B186 sample, full sources and complete current option labels."""
import hashlib
import json
import re
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path

from b171_panel import PROFILES, chunks

root = Path.cwd()
files = Path(__file__).parent
state = json.loads((files / "b186-panel-state.json").read_bytes())
packet = Path(state["packet"])
runs = files / "b186-review-runs"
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
assert head == json.loads((files / "b186-correction-freeze.json").read_bytes())["candidate"]
assert not git("status", "--porcelain").strip() and not list(packet.glob("confirm-*"))
for name, record in json.loads((packet / "inventory.json").read_bytes()).items():
    assert digest(packet / name) == record["sha256"]
last, traces = "", {}
for name, (model, _) in PROFILES.items():
    trace = json.loads((runs / f"{name}-initial-trace.json").read_bytes())
    assert trace["dispatchModels"] == trace["responseModels"] == [model]
    assert len(trace["completeSharedArticlesVerified"]) == 29
    expected = 2 if name == "claude" else 1
    assert trace["maxConcurrentToolCalls"] == trace["maxToolRequestsPerResponse"] == expected
    assert last < trace["firstCall"] <= trace["lastEvent"]
    last = trace["lastEvent"]
    traces[name] = {key: trace[key] for key in (
        "requestedModel", "sessionId", "snapshot", "logSha256", "reportSha256",
        "firstCall", "lastEvent", "maxConcurrentToolCalls", "maxToolRequestsPerResponse",
        "unsuccessfulToolCalls")}

ledger = json.loads(git("show", head + ":docs/n1-sources/batch-186-progress.json"))
changed = git("diff", "--name-only", initial, head, "--", "kanji", "words").decode().splitlines()
assert len(changed) == 14 and changed == ledger["sources"]["reviewCorrections"]["changedArticles"]
new_articles = [f"kanji/{ch}.md" for ch in ledger["membership"]]
new_articles += sorted({r["article"] for r in ledger["supportMappings"] if r["newArticle"]})
reused = sorted({r["article"] for r in ledger["changedReusedPassages"]})
assert len(new_articles) == 29 and len(reused) == 22
assert len(ledger["requiredReciprocalPairs"]) == 42
articles = new_articles + reused
chunks(packet, "confirm-articles", [
    "FILE " + name + "\n" + git("show", head + ":" + name).decode() for name in articles])
chunks(packet, "confirm-diff", git(
    "diff", "--unified=3", initial, head, "--", "kanji", "words").decode().splitlines())
comparisons = ["words/溶け込む.md", "words/浸る.md", "words/凝る.md",
               "words/対立.md", "words/通信.md", "words/止む.md"]
chunks(packet, "confirm-comparison", [
    "UNCHANGED FILE " + name + "\n" + git("show", head + ":" + name).decode()
    for name in comparisons])
entries = ET.fromstring(git("show", head + ":docs/n1-sources/batch-186-jmdict.xml"))
assert len(entries) == 218
chunks(packet, "confirm-families", [ET.tostring(entry, encoding="unicode") for entry in entries])
index = {}
for path in packet.glob("confirm-families-*.txt"):
    for line, text in enumerate(path.read_text("utf-8").splitlines(), 1):
        match = re.search(r"<ent_seq>(\d+)</ent_seq>", text)
        if match:
            index[match[1]] = {"file": path.name, "ent_seqLine": line}
assert len(index) == 218
external = json.loads(git("show", head + ":docs/n1-sources/batch-186-external-evidence.json"))
document("confirm-external", external)
put("confirm-source-evidence.json", {
    **external["reviewSourceEvidence"],
    "focusedEntryLocations": {key: index[key] for key in (
        "1239070", "1362570", "1410290", "1546090", "1505010", "1505040",
        "1320660", "1376630", "1610220", "1957080", "1685060", "1849240",
        "1364950", "1364970")},
    "locationLimits": "Line numbers locate full entries inside the complete supplied files; they are not a claim that a reviewer read them.",
})
frozen = json.loads(git("show", head + ":docs/n1-sources/source-index.json"))
document("confirm-frozen", [r for r in frozen if r["kanji"] in ledger["membership"]])
put("confirm-ledger.json", ledger["sources"]["reviewCorrections"])
for field in ("supportMappings", "supplementaryMappings", "requiredReciprocalPairs",
              "readingDispositions", "curatedProjection", "quizAudit", "wordQuizAudit",
              "kanjiQuizAudit", "accounting"):
    document("confirm-ledger-" + field, ledger[field])

manifest = json.loads((files / f"b186-manifest-{head[:12]}.json").read_bytes())
assert manifest["snapshot"] == head and not manifest["missingOrMismatchedRuntimePaths"]
assert manifest["verifiedRuntimeHashes"] == 10726
document("confirm-manifest", manifest)
package_text = (files / f"b186-package-check-{head[:12]}.txt").read_text("utf-8-sig")
assert head in package_text and "total 10727 files" in package_text
put("confirm-package-check.txt", package_text)
local = json.loads((files / "b186-local-proofs.json").read_bytes())
assert not local["newArticleLintErrors"] and not local["newArticleLintWarnings"]
assert {k: len(v) for k, v in local["preExistingLint"]["base"].items()} == {"errors": 14, "warnings": 76}
assert {k: len(v) for k, v in local["preExistingLint"]["draft"].items()} == {"errors": 14, "warnings": 71}
document("confirm-local-proofs", local)
gates = files / "b186-gates-confirmation"
for name in ("audit", "quiz_safety", "reading_exposure", "reading_options", "meta_scan",
             "budget", "grammar"):
    document("confirm-gate-" + name, (gates / (name + ".txt")).read_text("utf-8"))
put("confirm-supplemental-gates.json", {
    "lint": "Raw exit1:14 inherited errors and71 remaining warnings, versus14/76 at the exact base. New articles clean.",
    "wordQuiz": "Raw exit0. Full actual labels and exact committed reading evidence are supplied separately.",
    "rawFilesPreserved": {name: {"bytes": (gates / name).stat().st_size, "sha256": digest(gates / name)}
                          for name in ("lint.txt", "word_quiz.txt")},
    "limits": "Raw files will be retained in closure; this summary does not claim that a reviewer read them.",
})
reading = json.loads((files / "b186-word-reading-proof.json").read_bytes())
assert reading["candidateCommit"] == head
assert reading["candidateManifestSha256"] == manifest["manifestSha256"]
document("confirm-word-reading", reading)
regression_name = f"b186-reading-regressions-{head[:12]}-{manifest['contentVersion']}.json"
for name, prefix in (
    ("b186-kanji-meaning-proof.json", "confirm-kanji-meaning"),
    ("b186-reverse-kanji.json", "confirm-reverse-kanji"),
    ("b186-meaning-delta.json", "confirm-meaning-delta"),
    (regression_name, "confirm-reading-regressions"),
):
    document(prefix, json.loads((files / name).read_bytes()))
document("confirm-meaning-delta-port", (files / "b186_meaning_delta.py").read_text("utf-8"))

meaning = json.loads((files / "b186-meaning-regressions.json").read_bytes())
dossier = json.loads((files / "b186-meaning-label-dossier.json").read_bytes())
assert dossier["snapshot"] == head and dossier["newTargets"] == 19
assert len(meaning["pairs"]) == 54 and len(meaning["partialPoolChecks"]) == 108
by_id = {r["id"]: r for r in dossier["labels"]}
labels = {r["word"]: {"title": r["title"], "membership": {}} for r in dossier["labels"]}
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
    "candidate": head,
    "allTargets": [{"word": r["target"], "title": r["title"], "newArticle": r["newArticle"]}
                   for r in dossier["targets"]],
    "distinctLabels": len(labels), "directPairs": meaning["pairs"],
    "fullPairDraws": 21600, "partialPairDraws": 10800,
    "additionalTargetDraws": 100 * dossier["allTargets"],
    "legend": "Every actual label is printed once with complete target membership. tier is the retained cutoff approximation; sample is observed by the native-order port; outside-tier is sampled beyond that approximation. new-cutoff/new-sample compare with an all-new-word-exclusions-removed counterfactual, not a published snapshot. No semantic filtering.",
    "limits": "The separate four-pair delta uses the actual initial corpus. These are bounded Python checks, not native execution or semantic approval.",
})
document("confirm-word-partial", meaning["partialPoolChecks"])
put("confirm-native-source.json", json.loads((files / "b186-native-source.json").read_bytes()))
runtime_manifest = json.loads(git("show", head + ":manifest.json"))
bindings = {}
for name in articles:
    raw = git("show", head + ":" + name)
    canonical = hashlib.sha256(raw.replace(b"\r\n", b"\n")).hexdigest()
    assert canonical == runtime_manifest["files"][name], name
    bindings[name] = {"rawGitBlobSha256": hashlib.sha256(raw).hexdigest(),
                      "canonicalManifestSha256": canonical, "rawContainsCRLF": b"\r\n" in raw}
document("confirm-article-hash-bindings", {
    "snapshot": head, "articles": bindings,
    "convention": "Raw Git bytes retain inherited line endings. Manifest hashes normalize CRLF to LF. Packet hashes bind separately labeled and normalized review payloads.",
})
put("confirm-selector-binding.json", {
    "initialSnapshot": initial, "candidate": head, "changedArticles": changed,
    "selectorHeaderChanges": ledger["sources"]["reviewCorrections"]["selectorHeaderChanges"],
    "freshCorrectedProofHashes": {name: digest(files / name) for name in (
        "b186-local-proofs.json", "b186-kanji-meaning-proof.json", "b186-reverse-kanji.json",
        "b186-meaning-regressions.json", "b186-meaning-delta.json", "b186-word-reading-proof.json",
        "b186-meaning-label-dossier.json", regression_name)},
    "counts": {"families": 218, "frozenRows": 22, "selectedRows": 15, "cardScopedKeys": 13,
               "reciprocalPairs": 42, "publishedAdditions": 878, "absentAdditions": 350},
    "limits": "Local/meaning/reverse and exact initial/current meaning delta ran on the corrected working tree before its byte-exact19-path freeze. Manifest, packages, word reading, four reading regressions and full labels ran on the committed candidate. Not native/device execution.",
})
put("confirm-review-process.json", {
    "initialTraces": traces,
    "deviation": "One initial Claude response batched two reads, which ran concurrently. Its original remains noncompliant. A full serial correctness replay is required, not just a changed-line check.",
    "permissions": "Followups expose only view. No denied fetch is retried and no permission is expanded. Existing Kanjipedia observations and the new Daijisen observation are attributed author evidence, not fresh reviewer retrieval.",
})
common_files = sorted(p.name for prefix in (
    "confirm-articles", "confirm-diff", "confirm-families", "confirm-comparison",
    "confirm-external", "confirm-frozen")
    for p in packet.glob(prefix + "*.txt")) + ["confirm-source-evidence.json"]
all_files = sorted(p.name for p in packet.glob("confirm-*"))
common = (
    f"Original-reviewer confirmation of B186 {head} against {initial}. "
    f"Read files only in the exact absolute directory {packet}. FILE labels are citation labels, "
    "not alternative paths. Your own initial report remains in this session; no other review is supplied. "
    "Read every common file below completely: all29 new and22 reused articles, the14-article diff, "
    "six unchanged comparison articles, all218 full pinned families, frozen metadata and attributed "
    "source evidence. Reconcile each own finding, optional suggestion and consequential limit as "
    "resolved, partially resolved, unresolved, withdrawn or optional. Keep separate facet and scoped "
    "coverage verdicts and per-article dispositions; unassigned facets remain unreviewed. Check "
    "changed passages for regressions. ONLY ONE view call per response, serially: do not batch "
    "even independent reads. No commands, edits, delegation or new permissions. Do not retry denied "
    "web access. Do not infer native/device approval or invent a finding quota. Common files:\n"
    + "\n".join(str(packet / name) for name in common_files)
)
specific = {
    "claude": (
        "Your initial trace had one two-call batched response. This is a COMPLETE serial correctness "
        "replay, not a diff-only confirmation. Reassess F1: the initial 紳士 article already cited "
        "the exact lexical entry and its original author observation recorded the adult-male use; "
        "the footer now explicitly attributes that use. This is not a successful retry of your denied "
        "fetch. The two backward references and 糾 citation label are fixed. 累積 now uses the "
        "actually attested compound 累積赤字 in a simple author-written sentence, preserving が/を "
        "guidance without declaring the old score sentence incorrect. Inspect theただす spelling "
        "overlap, recognition-only累/るい, complete sense citations, translations and unchanged "
        "frozen metadata. No rare/frequency rule follows from missing tags."
    ),
    "gpt": (
        "Read EVERY confirm-* evidence file listed below completely. Only 紛れる and紛糾 selector "
        "headers changed, adding the four direct guards from your sampled witnesses. The exact "
        "initial/current delta checks both directions in full and partial pools, including refusal "
        "to restore an excluded label when only two wrong choices remain. Inspect all current "
        f"{len(labels)} unfiltered labels and target membership for{dossier['allTargets']} targets, "
        "including fallback promotions. There are54 word pairs,51 kanji pairs,42 mappings,22 frozen "
        "rows,15 selected rows but13 scheduled keys. Check all source/navigation changes and distinct "
        "raw-Git/canonical-manifest hashes. The14 inherited lint errors remain; exact base warnings "
        "are76, with71 retained. Three raw reading-option over-approximations remain explicit. "
        "No native or arbitrary-pool certification. All filenames below are relative to the exact "
        "packet directory above; prepend it when calling view:\n" + "\n".join(all_files)
    ),
    "grok": (
        "Reassess the sharedただす readings and spelling overlap: 正す is ordinary in1376630 "
        "and irregular in the usually-kana1320660 and1610220 families, not a strict spelling wall. "
        "The long warning is outside the table. Both backward references now point above. The "
        "previously unlocated1957080 supplies recognition-only累/るい, trouble/harmful involvement; "
        "it is not a new kun reading or word-practice card. Exact locations of that full family, "
        "苦し紛れ1685060 and罷り通る1849240 are supplied to close the earlier discovery limits. "
        "The 糾 source label is fixed. Other optional extra examples, primary-spelling link labels "
        "and the 士 note are not claimed as required defects; their relevant word articles already "
        "state the distinctions. Inspect the changed examples and citation explanations for regressions."
    ),
}
for name in PROFILES:
    put(f"{name}-followup-task.txt", common + "\n\n" + specific[name] + "\n")
(runs / "followup-snapshot").write_text(head + "\n", "ascii")
inventory = {p.name: {"bytes": p.stat().st_size, "sha256": digest(p)}
             for p in sorted(packet.glob("confirm-*"))}
assert all(row["bytes"] < 20000 for row in inventory.values())
put("confirmation-inventory.json", {"snapshot": head, "files": inventory})
print(json.dumps({"snapshot": head, "changedArticles": len(changed),
                  "confirmationFiles": len(inventory), "commonFiles": len(common_files),
                  "completeFamiliesSupplied": len(entries), "distinctLabels": len(labels)}))
