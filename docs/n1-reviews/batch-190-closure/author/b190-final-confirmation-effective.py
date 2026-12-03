"""Bind the revised B190 sample, full sources and complete current option labels."""
import hashlib
import json
import re
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path

from b171_panel import PROFILES, chunks

root = Path.cwd()
files = Path(__file__).parent
state = json.loads((files / "b190-final-panel-state.json").read_bytes())
packet = Path(state["packet"])
runs = files / "b190-review-runs"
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
assert head == json.loads((files / "b190-residual-freeze.json").read_bytes())["candidate"]
assert not git("status", "--porcelain").strip() and not list(packet.glob("confirm-*"))
for name, record in json.loads((packet / "inventory.json").read_bytes()).items():
    assert digest(packet / name) == record["sha256"]
last, traces = "", {}
for name, (model, _) in PROFILES.items():
    trace = json.loads((runs / f"{name}-initial-trace.json").read_bytes())
    assert trace["dispatchModels"] == trace["responseModels"] == [model]
    assert len(trace["completeSharedArticlesVerified"]) == 28
    expected = 3 if name == "claude" else 1
    assert trace["maxConcurrentToolCalls"] == trace["maxToolRequestsPerResponse"] == expected
    assert last < trace["firstCall"] <= trace["lastEvent"]
    last = trace["lastEvent"]
    traces[name] = {key: trace[key] for key in (
        "requestedModel", "sessionId", "snapshot", "logSha256", "reportSha256",
        "firstCall", "lastEvent", "maxConcurrentToolCalls", "maxToolRequestsPerResponse",
        "unsuccessfulToolCalls")}

ledger = json.loads(git("show", head + ":docs/n1-sources/batch-190-progress.json"))
changed = git("diff", "--name-only", initial, head, "--", "kanji", "words").decode().splitlines()
assert len(changed) == 7 and changed == ledger["sources"]["reviewCorrections"]["changedArticles"]
new_articles = [f"kanji/{ch}.md" for ch in ledger["membership"]]
new_articles += sorted({r["article"] for r in ledger["supportMappings"] if r["newArticle"]})
reused = sorted({r["article"] for r in ledger["changedReusedPassages"]})
assert len(new_articles) == 28 and len(reused) == 14
assert len(ledger["requiredReciprocalPairs"]) == 32
articles = new_articles + reused
chunks(packet, "confirm-articles", [
    "FILE " + name + "\n" + git("show", head + ":" + name).decode() for name in articles])
chunks(packet, "confirm-diff", git(
    "diff", "--unified=3", initial, head, "--", "kanji", "words").decode().splitlines())
comparisons = ["words/諸侯.md", "words/しぼむ.md"]
chunks(packet, "confirm-comparison", [
    "UNCHANGED FILE " + name + "\n" + git("show", head + ":" + name).decode()
    for name in comparisons])
entries = ET.fromstring(git("show", head + ":docs/n1-sources/batch-190-jmdict.xml"))
assert len(entries) == 177
chunks(packet, "confirm-families", [ET.tostring(entry, encoding="unicode") for entry in entries])
index = {}
for path in packet.glob("confirm-families-*.txt"):
    for line, text in enumerate(path.read_text("utf-8").splitlines(), 1):
        match = re.search(r"<ent_seq>(\d+)</ent_seq>", text)
        if match:
            index[match[1]] = {"file": path.name, "ent_seqLine": line}
assert len(index) == 177
external = json.loads(git("show", head + ":docs/n1-sources/batch-190-external-evidence.json"))
document("confirm-external", external)
put("confirm-source-evidence.json", {
    **external["reviewSourceEvidence"],
    "originalCharacterEntries": ledger["sources"]["characterEntries"],
    "focusedEntryLocations": {key: index[key] for key in sorted(
        {entry for row in ledger["supportMappings"] for entry in row["entryIds"]}
        | {"1344250", "1427460", "1372430", "1481780", "2723690", "2842922",
           "1426810", "2843210", "1553100", "1236660", "2845719", "1585420", "1245270"})},
    "locationLimits": "Line numbers locate full entries inside the complete supplied files; they are not a claim that a reviewer read them.",
})
frozen = json.loads(git("show", head + ":docs/n1-sources/source-index.json"))
document("confirm-frozen", [r for r in frozen if r["kanji"] in ledger["membership"]])
put("confirm-ledger.json", ledger["sources"]["reviewCorrections"])
for field in ("supportMappings", "supplementaryMappings", "requiredReciprocalPairs",
              "readingDispositions", "curatedProjection", "quizAudit", "wordQuizAudit",
              "kanjiQuizAudit", "accounting"):
    document("confirm-ledger-" + field, ledger[field])

manifest = json.loads((files / f"b190-manifest-{head[:12]}.json").read_bytes())
assert manifest["snapshot"] == head and not manifest["missingOrMismatchedRuntimePaths"]
assert manifest["verifiedRuntimeHashes"] == 10880
document("confirm-manifest", manifest)
package_text = (files / f"b190-package-check-{head[:12]}.txt").read_text("utf-8-sig")
assert head in package_text and "total 10881 files" in package_text
put("confirm-package-check.txt", package_text)
local = json.loads((files / "b190-local-proofs.json").read_bytes())
assert len(local["newArticleLintErrors"]) == 14
assert len(local["verifiedLegacyStructureErrors"]) == 10
assert len(local["newArticleLintWarnings"]) == len(local["verifiedLegacyAliasWarnings"]) == 1
assert {k: len(v) for k, v in local["preExistingLint"]["base"].items()} == {"errors": 26, "warnings": 55}
assert {k: len(v) for k, v in local["preExistingLint"]["draft"].items()} == {"errors": 26, "warnings": 52}
document("confirm-local-proofs", local)
gates = files / "b190-gates-correction"
for name in ("audit", "quiz_safety", "reading_exposure", "reading_options", "meta_scan",
             "budget", "grammar"):
    gate_dir = files / "b190-gates-final-binding" if name in ("audit", "budget") else gates
    document("confirm-gate-" + name, (gate_dir / (name + ".txt")).read_text("utf-8"))
put("confirm-supplemental-gates.json", {
    "lint": "Raw exit1:40 errors/53 warnings. Fourteen new errors are the retained obsolete fixed structure prefix/unknown optional phonetic key; one new warning checks the primary恐れ array rather than the documented rare虞 alternate. Exact base has26 errors/55 warnings; reused candidate retains26 errors/52 warnings. Added metadata resolves three prior reference warnings on待,退,野. Current validation passes. This is not a green raw lint result.",
    "readingOptions": "Raw exit1:one conservative fallback-onlyサイ diagnostic. The retained approximation reserves three fallback slots without subtracting successful curated picks. Current日/中/口 fill all three slots in every enumerated outcome; the fresh26-pool reconciliation and unchanged kanji selector headers are supplied. Not arbitrary-pool certification.",
    "wordQuiz": "Raw exit0. Full actual labels and exact committed reading evidence are supplied separately.",
    "rawFilesPreserved": {name: {"bytes": (gates / name).stat().st_size, "sha256": digest(gates / name)}
                          for name in ("lint.txt", "word_quiz.txt")},
    "limits": "Raw files will be retained in closure; this summary does not claim that a reviewer read them.",
})
reading = json.loads((files / "b190-word-reading-proof.json").read_bytes())
assert reading["candidateCommit"] == head
assert reading["candidateManifestSha256"] == manifest["manifestSha256"]
document("confirm-word-reading", reading)
invariant_name = "b190-final-correction-invariants.json"
for name, prefix in (
    ("b190-kanji-meaning-proof.json", "confirm-kanji-meaning"),
    ("b190-reverse-kanji.json", "confirm-reverse-kanji"),
    (invariant_name, "confirm-correction-invariants"),
    ("b190-meaning-delta.json", "confirm-meaning-delta"),
    ("b190-reading-reconciliation.json", "confirm-reading-reconciliation"),
):
    document(prefix, json.loads((files / name).read_bytes()))
document("confirm-correction-invariants-port", (files / "b190_correction_invariants.py").read_text("utf-8"))
document("confirm-meaning-delta-port", (files / "b190-meaning-delta-effective.py").read_text("utf-8"))
retained_functions = (files / "b173_meaning_regressions.py").read_text("utf-8")
document("confirm-word-selector-functions", retained_functions[
    retained_functions.index("def summary("):retained_functions.index("\nrows = []")])

meaning = json.loads((files / "b190-meaning-regressions.json").read_bytes())
dossier = json.loads((files / "b190-meaning-label-dossier.json").read_bytes())
assert dossier["snapshot"] == head and dossier["newTargets"] == 18
assert len(meaning["pairs"]) == 44 and len(meaning["partialPoolChecks"]) == 88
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
    "fullPairDraws": 17600, "beforeAndAfterPartialPairDraws": 17600,
    "additionalTargetDraws": 100 * dossier["allTargets"],
    "legend": "Every actual label is printed once with complete target membership. tier is the retained cutoff approximation; sample is observed by the native-order port; outside-tier is sampled beyond that approximation. new-cutoff/new-sample compare with an all-new-word-exclusions-removed counterfactual, not a published snapshot. No semantic filtering.",
    "limits": "The separate actual initial/current delta checks both new edges in both directions and reports promoted labels. Identical-title blocking for均衡/バランス is not credited to its explicit exclusion. These are bounded Python checks, not native execution or semantic approval.",
})
document("confirm-word-partial", meaning["partialPoolChecks"])
put("confirm-native-source.json", json.loads((files / "b190-native-source.json").read_bytes()))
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
        "b190-local-proofs.json", "b190-kanji-meaning-proof.json", "b190-reverse-kanji.json",
        "b190-meaning-regressions.json", "b190-word-reading-proof.json",
        "b190-meaning-label-dossier.json", invariant_name,
        "b190-meaning-delta.json", "b190-reading-reconciliation.json")},
    "counts": {"families": 177, "frozenRows": 25, "selectedRows": 14, "cardScopedKeys": 14,
               "reciprocalPairs": 32, "publishedAdditions": 918, "absentAdditions": 310},
    "limits": "Local/meaning/reverse, actual initial/current meaning delta and26-pool reading checks ran before the first12-path correction freeze. The later3-path residual changes one Notes sentence only; exact invariants preserve all selector inputs and other runtime bytes. Audit/budget, manifest, packages, word reading, final invariants and all unfiltered labels were refreshed at the final signed candidate. Other raw gates are preserved from the first correction, not relabelled as fresh runs. Seven articles differ from initial review, with exactly two exclusion-header additions. No reading, title, membership or reciprocal mapping changed. Not native/device execution.",
})
put("confirm-review-process.json", {
    "initialTraces": traces,
    "deviation": "Seven initial Claude responses batched reads, with a maximum of three concurrent calls. Its original remains noncompliant. A full serial correctness replay is required, not just a changed-line check.",
    "permissions": "Followups expose only view. No denied URL or out-of-packet path is retried and no permission is expanded. Use the exact packet directory, not its parent or the session root. All inventory-listed payloads are permitted evidence; grouped lists are navigation, not exclusive allowlists. Kanjipedia observations are attributed author evidence, not fresh reviewer retrieval. Original unsuccessful calls remain preserved.",
})
guide = git("show", head + ":.github/copilot-instructions.md").decode()
large = guide[guide.index("## Large card expansions"):guide.index("### N1 kanji batches")]
scoped = git("show", head + ":.github/instructions/content-structure.instructions.md").decode()
document("confirm-contract", "Existing public large-expansion contract:\n" + large
         + "\nComplete applicable scoped format instructions:\n" + scoped)

residual_record = json.loads((files / "b190-final-candidate.json").read_bytes())
assert residual_record["candidate"] == head
put("confirm-residual-article.txt", git("show", head + ":kanji/藩.md").decode())
put("confirm-residual-diff.txt", git(
    "diff", "--unified=3", residual_record["firstCorrection"], head, "--", "kanji/藩.md").decode())
put("confirm-residual-source.json", {
    "character": ledger["sources"]["characterEntries"]["藩"],
    "freshObservation": next(row for row in external["reviewSourceEvidence"]["freshObservations"]
                             if row["url"] == "https://www.kanjipedia.jp/kanji/0005771800"),
    "limits": "Previously inspected author evidence, not a fresh independent reviewer fetch.",
})
put("confirm-residual-invariants.json", residual_record)
document("confirm-residual-port", (files / "b190_residual.py").read_text("utf-8"))
common_files = sorted(p.name for prefix in (
    "confirm-articles", "confirm-diff", "confirm-families", "confirm-comparison",
    "confirm-external", "confirm-frozen", "confirm-contract")
    for p in packet.glob(prefix + "*.txt")) + ["confirm-source-evidence.json"]
all_files = sorted(p.name for p in packet.glob("confirm-*"))


common = (
    f"Original-reviewer confirmation of B190 {head} against {initial}. "
    f"Use only the exact absolute packet directory {packet}. FILE labels are citation labels, "
    "not alternative paths. Your own initial report remains available; no other review is supplied. "
    "Read every common file below completely: all28 new and14 reused articles, the7-article diff, "
    "two complete comparison articles, all177 complete pinned families, frozen metadata, "
    "attributed source observations and the complete applicable source-only contract. "
    "Exact entry locations are indexed; do not infer missing evidence from a failed search. "
    "Reconcile every own finding, optional item and consequential limit as resolved, partially "
    "resolved, unresolved, withdrawn or optional. Preserve separate assigned-facet and scoped-"
    "coverage verdicts and explicit per-article dispositions; unassigned facets are not reviewed. "
    "Check changed passages for regressions. ONLY ONE view call per response, sequentially; "
    "never batch tool calls. No commands, edits, delegation, web requests or new permissions. "
    "Do not retry denied targets or use parent directories. Inventory lists are navigation, not "
    "exclusive allowlists. Supplied author observations are not fresh reviewer retrieval. "
    "Do not invent frequency, native/device acceptance, examples or a finding quota. Common files:\n"
    + "\n".join(str(packet / name) for name in common_files)
)
specific = {
    "claude": (
        "Your initial seven batched responses were noncompliant. Perform a COMPLETE serial "
        "correctness replay of all28 new articles and the14 changed reused articles, not just "
        "the correction diff. F1 now has the exact lexical page0000980400 and short clause "
        "identifyingカチ as呉音; the learner note explains go-on without adding a practice key. "
        "F2's actual page0004747700 supplies the short model that expands to衷心より同情する; "
        "the original attribution remains and the evidence record is repaired. These fresh "
        "author observations are not independent fetches. 藩 now separates艸+潘 formation from "
        "the separately listed fence sense, with no chronological assertion. 虐 explains the "
        "いじ/める allocation and recognition-only boundary. Check the two new semantic "
        "comparisons against complete1344250/1481780 and1427460/1372430. 虞's shortened cells "
        "retain all seven unverified verbal rows and the qualified source-only boundary. "
        "Other optional expansions were not treated as mandatory defects. All175 initial "
        "families remain; inspect complete supplied families relevant to footer claims too. "
        "The initial report's phrase '28 new word articles' was a counting slip: there are "
        "10 kanji and18 words. Keep linguistic acceptance separate from trace compliance."
    ),
    "gpt": (
        "Read EVERY confirm-* evidence file listed below completely. Confirm G1藩主/諸侯 and "
        "G2衰える/しぼむ against both complete families and actual labels. Two direct edges "
        "were added; both directions and fewer-than-three-choice cases are tested against the "
        "actual initial corpus. Inspect newly promoted modeled and sampled labels as well as "
        f"all current unfiltered labels for{dossier['allTargets']} targets. There are44 word "
        "pairs,38 kanji pairs and5633 bound word files. Distinguish the existing identical-title "
        "block for均衡/バランス from explicit exclusions. For G3, the initial shortened rubric "
        "omitted the existing large-expansion paragraph allowing a qualified source-only "
        "explanation. Both that paragraph and the complete scoped format instructions are now "
        "supplied. Adjudicate their application explicitly: no new policy exception, fabricated "
        "虜/とりく or虞-written verbs, removed metadata or promoted practice keys. Those lexical "
        "uses remain unverified/unpracticed, even if qualified coverage is accepted. The exact "
        "invariants preserve25 raw reading rows,14 selected rows/keys and32 reciprocal pairs. "
        "Raw lint remains40 errors/53 warnings, with14 obsolete-schema errors and one verified "
        "alternate-array warning new. Exact base has26 errors/55 warnings; the reused scope "
        "retains26 errors/52 warnings after metadata references resolve three on待,退,野. "
        "Raw reading_options still has one conservativeサイ diagnostic; the deficit-aware "
        "26-pool proof and unchanged kanji headers remain explicit. No arbitrary-pool or native "
        "certification. Preserve original denied-path and denied-fetch limits. Use only exact "
        "packet files, never a parent/session-root path. The file names below are relative to "
        "the exact directory above; prepend that directory for every view:\n" + "\n".join(all_files)
    ),
    "grok": (
        "Reassess both findings: 虞 no longer points below and its seven source-only rows have "
        "short cells plus a shared qualification; every reading and explicit unverified/no-"
        "practice status remains. 平衡 replaces the unexplained street analogy with the "
        "reinforcing evenness/balance explanation. Check all changed passages, including two "
        "new overlap comparisons, the explained go-on label, separated藩 formation/sense and "
        "虐's exactいじ/める allocation. Some authoring vocabulary was replaced with practice "
        "wording; optional place-name/additional-noun examples, broader恐れ comparison and "
        "心 same-reading cue were not treated as defects. The original28-file sample and14 "
        "reused articles must receive explicit comprehensibility/coverage dispositions. "
        "Source-only qualification is not evidence that the unsupported verbs are natural. "
        "The supplied public contract was already present at the initial snapshot; it is not "
        "a weakened rule introduced for confirmation. No phone-rendering acceptance is claimed."
    ),
}

required_by_reviewer = {}
for name in PROFILES:

    if name == "claude":
        required = ["confirm-residual-article.txt", "confirm-residual-diff.txt",
                    "confirm-residual-source.json", "confirm-residual-invariants.json"]
        prompt = (
            f"Bounded final correctness confirmation of B190 {head}, after your complete "
            f"serial replay at {residual_record['firstCorrection']}. Remain in the exact "
            f"absolute directory {packet}. Read ONLY the four listed files completely, "
            "one view call per response; no commands, web, delegation, edits or new permissions. "
            "Reconcile residual F3/O6 against the actual complete藩 card, its one-sentence "
            "diff and the same attributed source observation. The final statement now says "
            "the enclosure meaning is listed separately from the domain sense. Exact "
            "invariants establish that all other runtime bytes and selector inputs equal "
            "your complete serial replay; do not repeat that full reading pass or describe "
            "this bounded check as one. Keep correctness and scoped-coverage verdicts "
            "separate and disclose reliance on the previous full pass for unchanged articles. "
            "Retain optional items and genuine limits. The earlier denied dictionary calls "
            "were review fetches, not successful independent verification or new author "
            "refetches; do not misattribute them. No native/device approval. Files:\n"
            + "\n".join(str(packet / item) for item in required)
        )
    else:
        required = all_files if name == "gpt" else common_files
        prompt = common + "\n\n" + specific[name]
    required_by_reviewer[name] = required
    put(f"{name}-final-task.txt", prompt + "\n")

(runs / "final-snapshot").write_text(head + "\n", "ascii")
inventory = {p.name: {"bytes": p.stat().st_size, "sha256": digest(p)}
             for p in sorted(packet.glob("confirm-*"))}
assert all(row["bytes"] < 20000 for row in inventory.values())
put("confirmation-inventory.json", {"snapshot": head, "files": inventory})
print(json.dumps({"snapshot": head, "changedArticles": len(changed),
                  "confirmationFiles": len(inventory), "commonFiles": len(common_files),
                  "completeFamiliesSupplied": len(entries), "distinctLabels": len(labels)}))

state["requiredFinalFiles"] = required_by_reviewer
(files / "b190-final-panel-state.json").write_text(json.dumps(state, indent=2) + "\n", "utf-8")
