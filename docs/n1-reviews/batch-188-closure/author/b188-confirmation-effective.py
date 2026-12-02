"""Bind the revised B188 sample, full sources and complete current option labels."""
import hashlib
import json
import re
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path

from b171_panel import PROFILES, chunks

root = Path.cwd()
files = Path(__file__).parent
state = json.loads((files / "b188-panel-state.json").read_bytes())
packet = Path(state["packet"])
runs = files / "b188-review-runs"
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
assert head == json.loads((files / "b188-correction-freeze.json").read_bytes())["candidate"]
assert not git("status", "--porcelain").strip() and not list(packet.glob("confirm-*"))
for name, record in json.loads((packet / "inventory.json").read_bytes()).items():
    assert digest(packet / name) == record["sha256"]
last, traces = "", {}
for name, (model, _) in PROFILES.items():
    trace = json.loads((runs / f"{name}-initial-trace.json").read_bytes())
    assert trace["dispatchModels"] == trace["responseModels"] == [model]
    assert len(trace["completeSharedArticlesVerified"]) == 30
    expected = 2 if name == "claude" else 1
    assert trace["maxConcurrentToolCalls"] == trace["maxToolRequestsPerResponse"] == expected
    assert last < trace["firstCall"] <= trace["lastEvent"]
    last = trace["lastEvent"]
    traces[name] = {key: trace[key] for key in (
        "requestedModel", "sessionId", "snapshot", "logSha256", "reportSha256",
        "firstCall", "lastEvent", "maxConcurrentToolCalls", "maxToolRequestsPerResponse",
        "unsuccessfulToolCalls")}

ledger = json.loads(git("show", head + ":docs/n1-sources/batch-188-progress.json"))
changed = git("diff", "--name-only", initial, head, "--", "kanji", "words").decode().splitlines()
assert len(changed) == 18 and changed == ledger["sources"]["reviewCorrections"]["changedArticles"]
new_articles = [f"kanji/{ch}.md" for ch in ledger["membership"]]
new_articles += sorted({r["article"] for r in ledger["supportMappings"] if r["newArticle"]})
reused = sorted({r["article"] for r in ledger["changedReusedPassages"]})
assert len(new_articles) == 30 and len(reused) == 19
assert len(ledger["requiredReciprocalPairs"]) == 39
articles = new_articles + reused
chunks(packet, "confirm-articles", [
    "FILE " + name + "\n" + git("show", head + ":" + name).decode() for name in articles])
chunks(packet, "confirm-diff", git(
    "diff", "--unified=3", initial, head, "--", "kanji", "words").decode().splitlines())
comparisons = ["words/額.md", "words/はい.md", "words/胸.md", "words/商店.md",
               "words/病気.md", "words/どう.md", "words/散歩.md", "words/敷く.md"]
chunks(packet, "confirm-comparison", [
    "UNCHANGED FILE " + name + "\n" + git("show", head + ":" + name).decode()
    for name in comparisons])
entries = ET.fromstring(git("show", head + ":docs/n1-sources/batch-188-jmdict.xml"))
assert len(entries) == 244
chunks(packet, "confirm-families", [ET.tostring(entry, encoding="unicode") for entry in entries])
index = {}
for path in packet.glob("confirm-families-*.txt"):
    for line, text in enumerate(path.read_text("utf-8").splitlines(), 1):
        match = re.search(r"<ent_seq>(\d+)</ent_seq>", text)
        if match:
            index[match[1]] = {"file": path.name, "ent_seqLine": line}
assert len(index) == 244
external = json.loads(git("show", head + ":docs/n1-sources/batch-188-external-evidence.json"))
document("confirm-external", external)
put("confirm-source-evidence.json", {
    **external["reviewSourceEvidence"],
    "originalCharacterEntries": ledger["sources"]["characterEntries"],
    "focusedEntryLocations": {key: index[key] for key in (
        "1454010", "1207500", "1207510", "1419050", "1214630", "1404630",
        "1295740", "1578070")},
    "locationLimits": "Line numbers locate full entries inside the complete supplied files; they are not a claim that a reviewer read them.",
})
frozen = json.loads(git("show", head + ":docs/n1-sources/source-index.json"))
document("confirm-frozen", [r for r in frozen if r["kanji"] in ledger["membership"]])
put("confirm-ledger.json", ledger["sources"]["reviewCorrections"])
for field in ("supportMappings", "supplementaryMappings", "requiredReciprocalPairs",
              "readingDispositions", "curatedProjection", "quizAudit", "wordQuizAudit",
              "kanjiQuizAudit", "accounting"):
    document("confirm-ledger-" + field, ledger[field])

manifest = json.loads((files / f"b188-manifest-{head[:12]}.json").read_bytes())
assert manifest["snapshot"] == head and not manifest["missingOrMismatchedRuntimePaths"]
assert manifest["verifiedRuntimeHashes"] == 10806
document("confirm-manifest", manifest)
package_text = (files / f"b188-package-check-{head[:12]}.txt").read_text("utf-8-sig")
assert head in package_text and "total 10807 files" in package_text
put("confirm-package-check.txt", package_text)
local = json.loads((files / "b188-local-proofs.json").read_bytes())
assert not local["newArticleLintErrors"]
assert len(local["newArticleLintWarnings"]) == len(local["verifiedLegacyAliasWarnings"]) == 3
assert {k: len(v) for k, v in local["preExistingLint"]["base"].items()} == {"errors": 5, "warnings": 72}
assert {k: len(v) for k, v in local["preExistingLint"]["draft"].items()} == {"errors": 5, "warnings": 69}
document("confirm-local-proofs", local)
gates = files / "b188-gates-confirmation"
for name in ("audit", "quiz_safety", "reading_exposure", "reading_options", "meta_scan",
             "budget", "grammar"):
    document("confirm-gate-" + name, (gates / (name + ".txt")).read_text("utf-8"))
put("confirm-supplemental-gates.json", {
    "lint": "Raw exit1:5 inherited errors and72 warnings, consisting of69 inherited warnings and3 verified alternate-primary-array warnings on new cards. Exact base has5 errors and72 warnings; missing-Metadata warnings on店,行 and足 were removed. The original source wording conflated the remaining inherited count with the base count. New articles have no errors; raw alias diagnostics remain visible.",
    "wordQuiz": "Raw exit0. Full actual labels and exact committed reading evidence are supplied separately.",
    "rawFilesPreserved": {name: {"bytes": (gates / name).stat().st_size, "sha256": digest(gates / name)}
                          for name in ("lint.txt", "word_quiz.txt")},
    "limits": "Raw files will be retained in closure; this summary does not claim that a reviewer read them.",
})
reading = json.loads((files / "b188-word-reading-proof.json").read_bytes())
assert reading["candidateCommit"] == head
assert reading["candidateManifestSha256"] == manifest["manifestSha256"]
document("confirm-word-reading", reading)
for name, prefix in (
    ("b188-kanji-meaning-proof.json", "confirm-kanji-meaning"),
    ("b188-reverse-kanji.json", "confirm-reverse-kanji"),
    ("b188-meaning-delta.json", "confirm-meaning-delta"),
    ("b188-reading-reconciliation.json", "confirm-reading-reconciliation"),
):
    document(prefix, json.loads((files / name).read_bytes()))
document("confirm-meaning-delta-port", (files / "b188_meaning_delta.py").read_text("utf-8"))

meaning = json.loads((files / "b188-meaning-regressions.json").read_bytes())
dossier = json.loads((files / "b188-meaning-label-dossier.json").read_bytes())
assert dossier["snapshot"] == head and dossier["newTargets"] == 20
assert len(meaning["pairs"]) == 39 and len(meaning["partialPoolChecks"]) == 78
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
    "fullPairDraws": 15600, "partialPairDraws": 7800,
    "additionalTargetDraws": 100 * dossier["allTargets"],
    "legend": "Every actual label is printed once with complete target membership. tier is the retained cutoff approximation; sample is observed by the native-order port; outside-tier is sampled beyond that approximation. new-cutoff/new-sample compare with an all-new-word-exclusions-removed counterfactual, not a published snapshot. No semantic filtering.",
    "limits": "The separate one-pair delta uses the actual initial corpus. These are bounded Python checks, not native execution or semantic approval.",
})
document("confirm-word-partial", meaning["partialPoolChecks"])
put("confirm-native-source.json", json.loads((files / "b188-native-source.json").read_bytes()))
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
        "b188-local-proofs.json", "b188-kanji-meaning-proof.json", "b188-reverse-kanji.json",
        "b188-meaning-regressions.json", "b188-meaning-delta.json", "b188-word-reading-proof.json",
        "b188-meaning-label-dossier.json", "b188-reading-reconciliation.json")},
    "counts": {"families": 244, "frozenRows": 19, "selectedRows": 16, "cardScopedKeys": 15,
               "reciprocalPairs": 39, "publishedAdditions": 898, "absentAdditions": 330},
    "limits": "Local/meaning/reverse and exact initial/current meaning delta ran on the corrected working tree before its byte-exact23-path freeze. A subsequent source-only commit clarified the baseline lint count without changing runtime bytes. Manifest, packages, word reading, reading reconciliation and full labels ran on the final committed candidate. Raw reading-options exit1 is preserved and reconciled, not suppressed. Not native/device execution.",
})
put("confirm-review-process.json", {
    "initialTraces": traces,
    "deviation": "One initial Claude response batched two reads, which ran concurrently. Its original remains noncompliant. A full serial correctness replay is required, not just a changed-line check.",
    "permissions": "Followups expose only view. No denied fetch is retried and no permission is expanded. All inventory-listed files are permitted evidence; file groups are navigation aids, not exclusive allowlists. Existing Kanjipedia observations and the newly inspected short Daijisen clause are attributed author evidence, not fresh reviewer retrieval. Original unsuccessful tool calls remain preserved.",
})
common_files = sorted(p.name for prefix in (
    "confirm-articles", "confirm-diff", "confirm-families", "confirm-comparison",
    "confirm-external", "confirm-frozen")
    for p in packet.glob(prefix + "*.txt")) + ["confirm-source-evidence.json"]
all_files = sorted(p.name for p in packet.glob("confirm-*"))

common = (
    f"Original-reviewer confirmation of B188 {head} against {initial}. "
    f"Read only in the exact absolute directory {packet}. FILE labels are citation labels, "
    "not alternative paths. Your own initial report remains in this session; no other review is supplied. "
    "Every inventory-listed file is permitted evidence; the grouped lists are navigation aids, "
    "not exclusive allowlists. Read every common file below completely: all30 new and19 reused "
    "articles, the18-article diff, eight unchanged comparison articles, all244 full pinned families, "
    "frozen metadata and attributed source evidence. Reconcile each own finding, optional suggestion "
    "and consequential limit as resolved, partially resolved, unresolved, withdrawn or optional. "
    "Give distinct assigned-facet and scoped-coverage verdicts and explicit per-article dispositions; "
    "unassigned facets remain unreviewed. Check changed passages for regressions. ONLY ONE view "
    "call per response, serially: do not batch even independent reads. No commands, edits, "
    "delegation, web requests or new permissions. Do not retry denied access. Distinguish supplied "
    "source observations from independent fresh retrieval. No native/device approval or finding "
    "quota. Common files:\n" + "\n".join(str(packet / name) for name in common_files)
)
specific = {
    "claude": (
        "Your initial trace contained a two-call concurrent response, so this is a COMPLETE "
        "serial correctness replay, not a diff-only confirmation. Reassess all30 new articles "
        "and the changed reused scope. D1 now explicitly leaves the threatened person's compliance "
        "unstated. For U1 and U2 inspect confirm-source-evidence and confirm-external, including "
        "the original characterEntries observations you did not read initially. They identify "
        "the actual author-inspected entries for胞's cell/womb association and脚's physical-support "
        "use. These are attributed observations, not a successful retry of your denied fetch. "
        "Assess their fit to the precise bounded claims; preserve consequential uncertainty if "
        "they remain insufficient. Do not equate omission from frozen English glosses with a "
        "contradiction or invent a new learner rule merely to close a source question. The "
        "gallbladder example uses pinned胆のう/たんのう1419050. 脅かす now includes one brief "
        "cited person-intimidation clause from the explicitly labeled Daijisenおびやかす sense1, "
        "with only its lemma mark expanded; distinguish it from the two endangering examples. "
        "The Kanjipedia humanity example was NOT used as intimidation evidence. Verify translation, "
        "anatomy/figurative branches, lexical allocation, source-only rows and navigation. The "
        "脅威 pattern note matches its example; the vague historical胴 aside is removed. "
        "Other optional examples were not required changes. No frozen reading or primary identity changed."
    ),
    "gpt": (
        "Read EVERY confirm-* evidence file listed below completely. Only胴's selector header "
        "changed, adding額 to quiz_exclusions. Full pinned1454010 sense3 (drum frame),1207500 "
        "sense1 (picture frame) and the separate1207510 forehead family were inspected together "
        "with the actual額 card. This is ambiguous displayed English, not a Japanese synonym "
        "claim. The exact initial/current delta checks both directions:400 full-pool and400 "
        "partial draws, with two wrong choices retained instead of restoring the excluded label. "
        "Inspect every current unfiltered label and membership, including fallback promotions, "
        f"for{dossier['allTargets']} targets. There are39 word pairs,34 kanji pairs,39 required "
        "mappings,19 frozen rows,16 selected rows and15 scheduled keys. All eight comparison "
        "links are added, plus the optional newly available胆 link from肝. Current raw reading "
        "options still exits1 for膜/ばく: the static approximation does not subtract already-filled "
        "curated slots. Check the exact native-order reconciliation, production/Starter and "
        "one-holder exposure and its bounded samples; do not convert it to native or arbitrary-pool "
        "certification. Characterトウ is not by itself evidence for lexical胴/とう; pinned1454010 "
        "hasどう only. 細胞 remains withheld because its validさいほう alternate is generated as "
        "a reading distractor, not because the word is rare or invalid. Raw Git and canonical "
        "manifest hashes remain distinct. Raw lint has5 inherited errors and72 warnings:69 "
        "inherited plus3 verified alternate-primary-array warnings. The exact base had72 warnings; "
        "the three removed warnings were missing Metadata lines on店,行 and足. The original source "
        "wording and its repeated69-base claim were inaccurate; the immutable initial packet "
        "and reports are preserved rather than rewritten. Check content/source/count "
        "consistency and actual changed reused passages, including the restored original肝 EOF. "
        "All filenames below are relative to the exact packet directory; prepend it for view:\n"
        + "\n".join(all_files)
    ),
    "grok": (
        "Reassess all four original findings. 胆 now illustrates the organ with胆のう/たんのう, "
        "while identifying大胆/落胆 as the courage branch;肝 explains胆/きも's recognition-only "
        "gallbladder/spirit branches without mapping/sense-number jargon. 脅かす now contrasts a "
        "brief cited person-intimidation pattern from the actual Daijisenおびやかす sense1 with "
        "the two endangering examples. The source observation expands only the lemma marker, "
        "not an invented collocation or a machine-generated Weblio example. Assess whether the "
        "readings and sense labels make the contrast usable. 脚/腸 replace process terminology "
        "with recognition/practice guidance, retaining the auditor-required source-only marker, "
        "the word/readings and the not-a-rarity-judgment qualification. 行's summary no longer "
        "limitsアン to Buddhist/old use. Optional changes clarify the competitor gloss in脅威, "
        "translate文字 as characters, and link newly available胆 from肝. Other optional extra "
        "examples and spacing changes are not claimed as required defects. Read the actual "
        "changed passages and complete related source evidence; preserve any remaining material concern."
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
