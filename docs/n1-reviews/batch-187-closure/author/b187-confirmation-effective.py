"""Bind the revised B187 sample, full sources and complete current option labels."""
import hashlib
import json
import re
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path

from b171_panel import PROFILES, chunks

root = Path.cwd()
files = Path(__file__).parent
state = json.loads((files / "b187-panel-state.json").read_bytes())
packet = Path(state["packet"])
runs = files / "b187-review-runs"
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
assert head == json.loads((files / "b187-correction-freeze.json").read_bytes())["candidate"]
assert not git("status", "--porcelain").strip() and not list(packet.glob("confirm-*"))
for name, record in json.loads((packet / "inventory.json").read_bytes()).items():
    assert digest(packet / name) == record["sha256"]
last, traces = "", {}
for name, (model, _) in PROFILES.items():
    trace = json.loads((runs / f"{name}-initial-trace.json").read_bytes())
    assert trace["dispatchModels"] == trace["responseModels"] == [model]
    assert len(trace["completeSharedArticlesVerified"]) == 30
    expected = 1
    assert trace["maxConcurrentToolCalls"] == trace["maxToolRequestsPerResponse"] == expected
    assert last < trace["firstCall"] <= trace["lastEvent"]
    last = trace["lastEvent"]
    traces[name] = {key: trace[key] for key in (
        "requestedModel", "sessionId", "snapshot", "logSha256", "reportSha256",
        "firstCall", "lastEvent", "maxConcurrentToolCalls", "maxToolRequestsPerResponse",
        "unsuccessfulToolCalls")}

ledger = json.loads(git("show", head + ":docs/n1-sources/batch-187-progress.json"))
changed = git("diff", "--name-only", initial, head, "--", "kanji", "words").decode().splitlines()
assert len(changed) == 13 and changed == ledger["sources"]["reviewCorrections"]["changedArticles"]
new_articles = [f"kanji/{ch}.md" for ch in ledger["membership"]]
new_articles += sorted({r["article"] for r in ledger["supportMappings"] if r["newArticle"]})
reused = sorted({r["article"] for r in ledger["changedReusedPassages"]})
assert len(new_articles) == 30 and len(reused) == 21
assert len(ledger["requiredReciprocalPairs"]) == 41
articles = new_articles + reused
chunks(packet, "confirm-articles", [
    "FILE " + name + "\n" + git("show", head + ":" + name).decode() for name in articles])
chunks(packet, "confirm-diff", git(
    "diff", "--unified=3", initial, head, "--", "kanji", "words").decode().splitlines())
comparisons = ["words/臍.md", "words/主要.md"]
chunks(packet, "confirm-comparison", [
    "UNCHANGED FILE " + name + "\n" + git("show", head + ":" + name).decode()
    for name in comparisons])
entries = ET.fromstring(git("show", head + ":docs/n1-sources/batch-187-jmdict.xml"))
assert len(entries) == 244
chunks(packet, "confirm-families", [ET.tostring(entry, encoding="unicode") for entry in entries])
index = {}
for path in packet.glob("confirm-families-*.txt"):
    for line, text in enumerate(path.read_text("utf-8").splitlines(), 1):
        match = re.search(r"<ent_seq>(\d+)</ent_seq>", text)
        if match:
            index[match[1]] = {"file": path.name, "ent_seqLine": line}
assert len(index) == 244
external = json.loads(git("show", head + ":docs/n1-sources/batch-187-external-evidence.json"))
document("confirm-external", external)
put("confirm-source-evidence.json", {
    **external["reviewSourceEvidence"],
    "originalCharacterEntries": ledger["sources"]["characterEntries"],
    "focusedEntryLocations": {key: index[key] for key in (
        "1571170", "1326320", "1214630", "1590870", "1408220", "1312070",
        "1312520", "1576720", "1232870", "1251620", "1404630", "1690510",
        "1351450", "1591110", "1278130")},
    "locationLimits": "Line numbers locate full entries inside the complete supplied files; they are not a claim that a reviewer read them.",
})
frozen = json.loads(git("show", head + ":docs/n1-sources/source-index.json"))
document("confirm-frozen", [r for r in frozen if r["kanji"] in ledger["membership"]])
put("confirm-ledger.json", ledger["sources"]["reviewCorrections"])
for field in ("supportMappings", "supplementaryMappings", "requiredReciprocalPairs",
              "readingDispositions", "curatedProjection", "quizAudit", "wordQuizAudit",
              "kanjiQuizAudit", "accounting"):
    document("confirm-ledger-" + field, ledger[field])

manifest = json.loads((files / f"b187-manifest-{head[:12]}.json").read_bytes())
assert manifest["snapshot"] == head and not manifest["missingOrMismatchedRuntimePaths"]
assert manifest["verifiedRuntimeHashes"] == 10766
document("confirm-manifest", manifest)
package_text = (files / f"b187-package-check-{head[:12]}.txt").read_text("utf-8-sig")
assert head in package_text and "total 10767 files" in package_text
put("confirm-package-check.txt", package_text)
local = json.loads((files / "b187-local-proofs.json").read_bytes())
assert not local["newArticleLintErrors"]
assert len(local["newArticleLintWarnings"]) == len(local["verifiedLegacyAliasWarnings"]) == 2
assert {k: len(v) for k, v in local["preExistingLint"]["base"].items()} == {"errors": 11, "warnings": 69}
assert {k: len(v) for k, v in local["preExistingLint"]["draft"].items()} == {"errors": 11, "warnings": 62}
document("confirm-local-proofs", local)
gates = files / "b187-gates-confirmation-final"
for name in ("audit", "quiz_safety", "reading_exposure", "reading_options", "meta_scan",
             "budget", "grammar"):
    document("confirm-gate-" + name, (gates / (name + ".txt")).read_text("utf-8"))
put("confirm-supplemental-gates.json", {
    "lint": "Raw exit1:11 inherited errors and64 warnings. The latter are62 inherited warnings and2 verified primary-array alias warnings on new cards. Exact base has11 errors and69 warnings; seven old warnings were removed. The alias proof and raw diagnostics are both retained.",
    "wordQuiz": "Raw exit0. Full actual labels and exact committed reading evidence are supplied separately.",
    "rawFilesPreserved": {name: {"bytes": (gates / name).stat().st_size, "sha256": digest(gates / name)}
                          for name in ("lint.txt", "word_quiz.txt")},
    "limits": "Raw files will be retained in closure; this summary does not claim that a reviewer read them.",
})
reading = json.loads((files / "b187-word-reading-proof.json").read_bytes())
assert reading["candidateCommit"] == head
assert reading["candidateManifestSha256"] == manifest["manifestSha256"]
document("confirm-word-reading", reading)
for name, prefix in (
    ("b187-kanji-meaning-proof.json", "confirm-kanji-meaning"),
    ("b187-reverse-kanji.json", "confirm-reverse-kanji"),
    ("b187-meaning-delta.json", "confirm-meaning-delta"),
):
    document(prefix, json.loads((files / name).read_bytes()))
document("confirm-meaning-delta-port", (files / "b187_meaning_delta.py").read_text("utf-8"))

meaning = json.loads((files / "b187-meaning-regressions.json").read_bytes())
dossier = json.loads((files / "b187-meaning-label-dossier.json").read_bytes())
assert dossier["snapshot"] == head and dossier["newTargets"] == 20
assert len(meaning["pairs"]) == 29 and len(meaning["partialPoolChecks"]) == 58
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
    "fullPairDraws": 11600, "partialPairDraws": 5800,
    "additionalTargetDraws": 100 * dossier["allTargets"],
    "legend": "Every actual label is printed once with complete target membership. tier is the retained cutoff approximation; sample is observed by the native-order port; outside-tier is sampled beyond that approximation. new-cutoff/new-sample compare with an all-new-word-exclusions-removed counterfactual, not a published snapshot. No semantic filtering.",
    "limits": "The separate two-pair delta uses the actual initial corpus. These are bounded Python checks, not native execution or semantic approval.",
})
document("confirm-word-partial", meaning["partialPoolChecks"])
put("confirm-native-source.json", json.loads((files / "b187-native-source.json").read_bytes()))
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
        "b187-local-proofs.json", "b187-kanji-meaning-proof.json", "b187-reverse-kanji.json",
        "b187-meaning-regressions.json", "b187-meaning-delta.json", "b187-word-reading-proof.json",
        "b187-meaning-label-dossier.json")},
    "counts": {"families": 244, "frozenRows": 25, "selectedRows": 16, "cardScopedKeys": 14,
               "reciprocalPairs": 41, "publishedAdditions": 888, "absentAdditions": 340},
    "limits": "Local/meaning/reverse and exact initial/current meaning delta ran on the corrected working tree before its byte-exact18-path freeze. Manifest, packages, word reading and complete labels ran on the committed candidate. Grouping stemこ is not queued answerこえる. Not native/device execution.",
})
put("confirm-review-process.json", {
    "initialTraces": traces,
    "deviation": "None: all three initial processes and tool traces were serial, with all30 shared articles fully returned. Original failed calls and reports remain archived.",
    "permissions": "Followups expose only view. No denied fetch is retried and no permission is expanded. Prior Kanjipedia observations remain attributed author evidence, not fresh reviewer retrieval. A separate public-government search did not attest耐震工事 and is not evidence.",
})
common_files = sorted(p.name for prefix in (
    "confirm-articles", "confirm-diff", "confirm-families", "confirm-comparison",
    "confirm-external", "confirm-frozen")
    for p in packet.glob(prefix + "*.txt")) + ["confirm-source-evidence.json"]
all_files = sorted(p.name for p in packet.glob("confirm-*"))

common = (
    f"Original-reviewer confirmation of B187 {head} against {initial}. "
    f"Read only in the exact absolute directory {packet}. FILE labels are citation labels, "
    "not alternative paths. Your own initial report remains in this session; no other review is supplied. "
    "Read every common file below completely: all30 new and21 reused articles, the13-article diff, "
    "two unchanged comparison articles, all244 full pinned families, frozen metadata and attributed "
    "source evidence. Reconcile each own finding, optional suggestion and consequential limit as "
    "resolved, partially resolved, unresolved, withdrawn or optional. Give distinct assigned-facet "
    "and scoped-coverage verdicts and explicit per-article dispositions; unassigned facets remain "
    "unreviewed. Check changed passages for regressions. ONLY ONE view call per response, serially: "
    "do not batch even independent reads. No commands, edits, delegation or new permissions. "
    "Do not retry denied web access. Distinguish supplied source observations from fresh retrieval. "
    "No native/device approval or finding quota. Common files:\n"
    + "\n".join(str(packet / name) for name in common_files)
)
specific = {
    "claude": (
        "Reassess F1:太る no longer carries肥る's rare flag. F2 now says試聴 is a different word "
        "with the same reading, not a spelling variant. For U1 read confirm-external and "
        "confirm-source-evidence, plus the original sources-sources.txt where characterEntries "
        "records the actual author-inspected reading headers. Those supplied files were not read "
        "in your initial run; this is not a successful retry of your denied fetch. The original "
        "翁 lexical observation specifically supports the cultural uses; its JMdict family alone "
        "does not. Assess whether the attributed evidence supports the bounded claims, preserving "
        "any consequential uncertainty rather than automatically calling every unavailable fresh "
        "fetch a content defect. 経典's broader scripture sense is now explicit. 肝'sカン disposition "
        "directly names肝臓. The肥やし pattern remains valid withも replacingを; other optional "
        "extra contexts were not required changes. 耐震工事 is explicitly explained as a productive "
        "noun combination, not a pinned headword or a quoted public-source sentence. Two guarded "
        "meaning pairs use complete newly supplied families; do not broaden them into unrestricted "
        "synonymy. No frozen reading, level or primary identity changed."
    ),
    "gpt": (
        "Read EVERY confirm-* evidence file listed below completely. Only肝 and肝心 selector "
        "headers changed, adding the two direct pairs from your sampled witnesses. Full pinned "
        "臍1571170 sense3 and主要1326320 sense1 were inspected, not merely their printed labels. "
        "The exact initial/current delta checks four directions in full and partial pools, with "
        "800 full-pool and800 partial draws and no corrected forbidden hits; two wrong choices "
        "remain rather than restoring an excluded label. Inspect all current unfiltered labels "
        f"and membership for{dossier['allTargets']} targets, including fallback promotions. "
        "There are29 word pairs,39 kanji pairs,41 mappings,25 frozen rows,16 selected rows and14 "
        "queued keys. 肥 uses grouping stemこ but queuesこ.える, with key/displayこえる. The initial "
        "snapshot's wording was wrong; its immutable packet is preserved, not silently rewritten. "
        "Check the rarity, register, lexical-identity and learner wording fixes and source records. "
        "Raw Git and canonical manifest hashes remain separately identified. Legacy lint has11 "
        "inherited errors and64 warnings:62 inherited plus2 verified alternate-mapping warnings. "
        "The exact base had69 warnings. The source-only marker is retained to satisfy the unchanged "
        "auditor, with the recognition/practice distinction stated in plain English. Raw reading "
        "options still has zero problems. No native or arbitrary-pool certification. All filenames "
        "below are relative to the exact packet directory; prepend it when calling view:\n"
        + "\n".join(all_files)
    ),
    "grok": (
        "Reassess all five original findings. 太る's rare qualifier is removed. 聞 again has a "
        "concrete 音楽を聞く/先生に聞く contrast, and both聞く sections distinguish everyday "
        "questions from聴く's official/legal questioning without dictionary-id commentary. "
        "羅,肖 and肢 replace process jargon with recognize-versus-practise guidance;薄物 has "
        "うすもの, and足's ride/transport sense is explained. The standalone textile noun羅/ら "
        "is distinguished from the whole wordsもうら/られつ: this does NOT deny theirラ constituent. "
        "肥 distinguishes shared grouping stemこ from the queued full answerこえる. 四肢 is "
        "marked anatomical/formal on四. The format-required source-only row labels remain, with "
        "their practical meaning explained. 耐震工事 is now explicitly a productive耐震+工事 "
        "combination, with construction-work meaning and no engineering guarantee. It is not "
        "claimed as a pinned headword, quotation, attested public sentence or native certification. "
        "A separate public-government search returned no exact phrase evidence; do not treat it "
        "as attestation. Assess your stated productive-combination remedy rather than assuming "
        "missing exact headword means the ordinary compound is invalid. Other optional extra "
        "examples were not required changes. Preserve any remaining consequential concern."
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
