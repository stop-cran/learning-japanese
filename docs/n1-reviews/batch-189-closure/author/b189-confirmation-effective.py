"""Bind the revised B189 sample, full sources and complete current option labels."""
import hashlib
import json
import re
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path

from b171_panel import PROFILES, chunks

root = Path.cwd()
files = Path(__file__).parent
state = json.loads((files / "b189-panel-state.json").read_bytes())
packet = Path(state["packet"])
runs = files / "b189-review-runs"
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
assert head == json.loads((files / "b189-correction-freeze.json").read_bytes())["candidate"]
assert not git("status", "--porcelain").strip() and not list(packet.glob("confirm-*"))
for name, record in json.loads((packet / "inventory.json").read_bytes()).items():
    assert digest(packet / name) == record["sha256"]
last, traces = "", {}
for name, (model, _) in PROFILES.items():
    trace = json.loads((runs / f"{name}-initial-trace.json").read_bytes())
    assert trace["dispatchModels"] == trace["responseModels"] == [model]
    assert len(trace["completeSharedArticlesVerified"]) == 26
    expected = 2 if name == "claude" else 1
    assert trace["maxConcurrentToolCalls"] == trace["maxToolRequestsPerResponse"] == expected
    assert last < trace["firstCall"] <= trace["lastEvent"]
    last = trace["lastEvent"]
    traces[name] = {key: trace[key] for key in (
        "requestedModel", "sessionId", "snapshot", "logSha256", "reportSha256",
        "firstCall", "lastEvent", "maxConcurrentToolCalls", "maxToolRequestsPerResponse",
        "unsuccessfulToolCalls")}

ledger = json.loads(git("show", head + ":docs/n1-sources/batch-189-progress.json"))
changed = git("diff", "--name-only", initial, head, "--", "kanji", "words").decode().splitlines()
assert len(changed) == 13 and changed == ledger["sources"]["reviewCorrections"]["changedArticles"]
new_articles = [f"kanji/{ch}.md" for ch in ledger["membership"]]
new_articles += sorted({r["article"] for r in ledger["supportMappings"] if r["newArticle"]})
reused = sorted({r["article"] for r in ledger["changedReusedPassages"]})
assert len(new_articles) == 26 and len(reused) == 11
assert len(ledger["requiredReciprocalPairs"]) == 29
articles = new_articles + reused
chunks(packet, "confirm-articles", [
    "FILE " + name + "\n" + git("show", head + ":" + name).decode() for name in articles])
chunks(packet, "confirm-diff", git(
    "diff", "--unified=3", initial, head, "--", "kanji", "words").decode().splitlines())
comparisons = ["words/中心.md", "words/最近.md", "words/香水.md",
               "words/船.md", "words/舟.md"]
chunks(packet, "confirm-comparison", [
    "UNCHANGED FILE " + name + "\n" + git("show", head + ":" + name).decode()
    for name in comparisons])
entries = ET.fromstring(git("show", head + ":docs/n1-sources/batch-189-jmdict.xml"))
assert len(entries) == 211
chunks(packet, "confirm-families", [ET.tostring(entry, encoding="unicode") for entry in entries])
index = {}
for path in packet.glob("confirm-families-*.txt"):
    for line, text in enumerate(path.read_text("utf-8").splitlines(), 1):
        match = re.search(r"<ent_seq>(\d+)</ent_seq>", text)
        if match:
            index[match[1]] = {"file": path.name, "ent_seqLine": line}
assert len(index) == 211
external = json.loads(git("show", head + ":docs/n1-sources/batch-189-external-evidence.json"))
document("confirm-external", external)
put("confirm-source-evidence.json", {
    **external["reviewSourceEvidence"],
    "originalCharacterEntries": ledger["sources"]["characterEntries"],
    "focusedEntryLocations": {key: index[key] for key in (
        "1365010", "1475450", "1517760", "1549400", "1578885", "1589820",
        "1589830", "1214740", "1214760", "1247370", "2464550", "1208780",
        "1695530", "1424550", "1293780", "2004710", "1602800", "2146300",
        "1283060", "1517740", "2073750")},
    "locationLimits": "Line numbers locate full entries inside the complete supplied files; they are not a claim that a reviewer read them.",
})
frozen = json.loads(git("show", head + ":docs/n1-sources/source-index.json"))
document("confirm-frozen", [r for r in frozen if r["kanji"] in ledger["membership"]])
put("confirm-ledger.json", ledger["sources"]["reviewCorrections"])
for field in ("supportMappings", "supplementaryMappings", "requiredReciprocalPairs",
              "readingDispositions", "curatedProjection", "quizAudit", "wordQuizAudit",
              "kanjiQuizAudit", "accounting"):
    document("confirm-ledger-" + field, ledger[field])

manifest = json.loads((files / f"b189-manifest-{head[:12]}.json").read_bytes())
assert manifest["snapshot"] == head and not manifest["missingOrMismatchedRuntimePaths"]
assert manifest["verifiedRuntimeHashes"] == 10842
document("confirm-manifest", manifest)
package_text = (files / f"b189-package-check-{head[:12]}.txt").read_text("utf-8-sig")
assert head in package_text and "total 10843 files" in package_text
put("confirm-package-check.txt", package_text)
local = json.loads((files / "b189-local-proofs.json").read_bytes())
assert len(local["newArticleLintErrors"]) == 18
assert len(local["verifiedLegacyStructureErrors"]) == 10
assert len(local["newArticleLintWarnings"]) == len(local["verifiedLegacyAliasWarnings"]) == 1
assert {k: len(v) for k, v in local["preExistingLint"]["base"].items()} == {"errors": 2, "warnings": 43}
assert {k: len(v) for k, v in local["preExistingLint"]["draft"].items()} == {"errors": 2, "warnings": 39}
document("confirm-local-proofs", local)
gates = files / "b189-gates-confirmation"
for name in ("audit", "quiz_safety", "reading_exposure", "reading_options", "meta_scan",
             "budget", "grammar"):
    document("confirm-gate-" + name, (gates / (name + ".txt")).read_text("utf-8"))
put("confirm-supplemental-gates.json", {
    "lint": "Raw exit1:20 errors and40 warnings. Eighteen new errors reflect the retained obsolete fixed structure prefix/unknown optional phonetic key; one new warning is the explicitly verified薫/香る alternate-primary-array mapping. Exact base has2 errors/43 warnings; the reused candidate retains2 errors/39 warnings. Added metadata resolves missing-Metadata warnings on来,船,風 and the no-JMdict-ids warning on類. Full raw diagnostics and current contract remain supplied; this is not a green raw lint result.",
    "wordQuiz": "Raw exit0. Full actual labels and exact committed reading evidence are supplied separately.",
    "rawFilesPreserved": {name: {"bytes": (gates / name).stat().st_size, "sha256": digest(gates / name)}
                          for name in ("lint.txt", "word_quiz.txt")},
    "limits": "Raw files will be retained in closure; this summary does not claim that a reviewer read them.",
})
reading = json.loads((files / "b189-word-reading-proof.json").read_bytes())
assert reading["candidateCommit"] == head
assert reading["candidateManifestSha256"] == manifest["manifestSha256"]
document("confirm-word-reading", reading)
invariant_name = "b189-correction-invariants.json"
for name, prefix in (
    ("b189-kanji-meaning-proof.json", "confirm-kanji-meaning"),
    ("b189-reverse-kanji.json", "confirm-reverse-kanji"),
    (invariant_name, "confirm-correction-invariants"),
):
    document(prefix, json.loads((files / name).read_bytes()))
document("confirm-correction-invariants-port", (files / "b189_correction_invariants.py").read_text("utf-8"))

meaning = json.loads((files / "b189-meaning-regressions.json").read_bytes())
dossier = json.loads((files / "b189-meaning-label-dossier.json").read_bytes())
assert dossier["snapshot"] == head and dossier["newTargets"] == 16
assert len(meaning["pairs"]) == 33 and len(meaning["partialPoolChecks"]) == 66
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
    "fullPairDraws": 13200, "partialPairDraws": 6600,
    "additionalTargetDraws": 100 * dossier["allTargets"],
    "legend": "Every actual label is printed once with complete target membership. tier is the retained cutoff approximation; sample is observed by the native-order port; outside-tier is sampled beyond that approximation. new-cutoff/new-sample compare with an all-new-word-exclusions-removed counterfactual, not a published snapshot. No semantic filtering.",
    "limits": "Exact initial/current invariants show zero selector-header changes; there is no new exclusion-pair delta. These are bounded Python checks, not native execution or semantic approval.",
})
document("confirm-word-partial", meaning["partialPoolChecks"])
put("confirm-native-source.json", json.loads((files / "b189-native-source.json").read_bytes()))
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
        "b189-local-proofs.json", "b189-kanji-meaning-proof.json", "b189-reverse-kanji.json",
        "b189-meaning-regressions.json", "b189-word-reading-proof.json",
        "b189-meaning-label-dossier.json", invariant_name)},
    "counts": {"families": 211, "frozenRows": 19, "selectedRows": 13, "cardScopedKeys": 13,
               "reciprocalPairs": 29, "publishedAdditions": 908, "absentAdditions": 320},
    "limits": "Local/meaning/reverse checks ran on the corrected working tree before its byte-exact18-path freeze. Manifest, packages, word reading, exact correction invariants and all unfiltered labels ran on the signed candidate. Thirteen article bodies changed; no header, selector, membership or reciprocal mapping changed. Not native/device execution.",
})
put("confirm-review-process.json", {
    "initialTraces": traces,
    "deviation": "One initial Claude response batched two reads, which ran concurrently. Its original remains noncompliant. A full serial correctness replay is required, not just a changed-line check.",
    "permissions": "Followups expose only view. No denied URL or out-of-packet path is retried and no permission is expanded. Use the exact packet directory, not its parent or the session root. All inventory-listed payloads are permitted evidence; grouped lists are navigation, not exclusive allowlists. Kanjipedia observations are attributed author evidence, not fresh reviewer retrieval. Original unsuccessful calls remain preserved.",
})
common_files = sorted(p.name for prefix in (
    "confirm-articles", "confirm-diff", "confirm-families", "confirm-comparison",
    "confirm-external", "confirm-frozen")
    for p in packet.glob(prefix + "*.txt")) + ["confirm-source-evidence.json"]
all_files = sorted(p.name for p in packet.glob("confirm-*"))

common = (
    f"Original-reviewer confirmation of B189 {head} against {initial}. "
    f"Read only in the exact absolute directory {packet}. FILE labels are citation labels, "
    "not alternative paths. Your own initial report remains available; no other review is supplied. "
    "Every inventory-listed file is permitted evidence. Grouped lists are navigation aids, not "
    "exclusive allowlists. Read every common file below completely: all26 new and11 reused "
    "articles, the13-article diff, five complete comparison articles, all211 complete pinned "
    "families, frozen metadata and attributed source observations. Exact focused family locations "
    "are in confirm-source-evidence.json; do not assume an entry is missing without checking "
    "that index. Reconcile each own finding, optional item and consequential limit as resolved, "
    "partially resolved, unresolved, withdrawn or optional. Keep distinct assigned-facet and "
    "scoped-coverage verdicts and explicit per-article dispositions; unassigned facets remain "
    "unreviewed. Check changed passages for regressions. ONLY ONE view call per response, "
    "serially: never batch reads. No commands, edits, delegation, web requests or new permissions. "
    "Do not retry denied access, use parent directories or treat a supplied observation as fresh "
    "retrieval. No native/device approval, frequency invention or finding quota. Common files:\n"
    + "\n".join(str(packet / name) for name in common_files)
)
specific = {
    "claude": (
        "Your initial two-read concurrent response was noncompliant. This is a COMPLETE serial "
        "correctness replay of all26 new articles and the changed reused scope, not a diff-only "
        "confirmation. Reassess the fragrance concern using the actualかんばしい Kanjipedia "
        "entry0006341500: its short flower/fragrance model is now attributed, with kana and "
        "translation. The separately inspectedかぐわしい entry does not invalidateかんばしい "
        "or establish comparative frequency; no unsupported rare/literary claim was added. "
        "Inspect originalCharacterEntries, not only frozen glosses. 薪 now distinguishes the "
        "standard-use table from validまき, preserves1365010 sense restrictions, and avoids "
        "kindling-branch jargon. 舟's small/hand-propelled tendency is qualified. ボートレース "
        "now cites complete2004710 and its broad boat-race gloss without making it exclusive to "
        "motorboats. The English kunpuu romanization is removed. 舶来's proposed dated register "
        "remains unverified optional polish, not a learner claim. Verify the newなかご comparison, "
        "usually-kanaつづらふじ plant sense, seasonal phrase parsing and all changed translations. "
        "No header, frozen reading, selection, title, primary identity or mapped support changed."
    ),
    "gpt": (
        "Read EVERY confirm-* evidence file listed below completely. Both original navigation "
        "findings are corrected: 茎 explicitly contrastsなかご1695530's中子/中心/茎 spellings "
        "with linked中心/ちゅうしん1424550; 細菌 links最近1293780. 芳香 also links香水. "
        "The exact committed correction-invariants proof checks13 changed bodies, zero changed "
        "headers, unchanged reused articles,29 reciprocal mappings,19 frozen rows and13 selected "
        "rows/keys. Two complete comparison families were added; all209 original families are "
        "preserved. There is NO new exclusion-pair delta. Inspect all current unfiltered labels "
        f"and target membership for{dossier['allTargets']} targets, including fallback promotions. "
        "There are33 direct word pairs,26 kanji pairs and5615 bound word files. Raw lint remains "
        "20 errors/40 warnings with the explicit obsolete-schema and alternate-array boundaries. "
        "Exact base is2 errors/43 warnings, with2 errors/39 warnings retained in reused cards "
        "after the four metadata-reference improvements on来,船,風 and類; "
        "current validation/audit pass. Raw reading options has zero problems. Name-only exposure "
        "is not promoted to non-name evidence. Your initial13 denied file requests addressed "
        "incorrect parent/outside-packet paths, and one web fetch was denied. Preserve these "
        "limits; use only the correct inventory-listed files inside the exact packet directory, "
        "without any permission expansion. No denied path or web request is retried. Hash "
        "delivery and Python ports are not native/device or exhaustive semantic certification. "
        "Files below are relative to the exact packet directory; prepend it for each view:\n"
        + "\n".join(all_files)
    ),
    "grok": (
        "Reassess all four original concerns. 薪's word and kanji prose now explains overlapping "
        "firewood uses without dictionary-branch jargon; complete1365010 gives the exact "
        "たきぎ-only second sense. 香る names the薫 spelling and parses風薫る as describing "
        "五月, without unexplained predicate terminology. 茎 explainsなかご's actual spellings "
        "and links the distinct中心/ちゅうしん card. 藤 names the usually-kana Chinese-moonseed "
        "sense ofつづらふじ2464550 separately fromかっとう1208780. Your previously unlocated "
        "primary entries and2464550 are explicitly indexed and fully supplied: this is a source "
        "discovery limit, not evidence that the frozen packet lacked them. Confirm the full "
        "entries rather than removing an attested reading. Optional improvements clarify艦艇's "
        "reinforcing combination, keep薪能 within2146300's night/by-fire scope, and simplify "
        "source-only prose while retaining required markers. The existingかんばしくない reading "
        "and evaluation explanation remain explicit; optional extra風/来/態 explanations were "
        "not treated as demonstrated defects. No dated舶来 or rag/tatter learner claim was added. "
        "Read the actual revised bodies and full sources; preserve any remaining consequential concern."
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
