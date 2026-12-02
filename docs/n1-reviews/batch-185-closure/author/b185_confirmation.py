"""Bind the revised B185 articles, complete sources and corrected selector evidence."""
import hashlib
import json
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path

from b171_panel import PROFILES, chunks

root = Path.cwd()
files = Path(__file__).parent
state = json.loads((files / "b185-panel-state.json").read_bytes())
packet = Path(state["packet"])
runs = files / "b185-review-runs"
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
assert head == json.loads((files / "b185-correction-freeze.json").read_bytes())["candidate"]
assert not git("status", "--porcelain").strip()
assert not list(packet.glob("confirm-*"))
initial_inventory = json.loads((packet / "inventory.json").read_bytes())
initial_inventory = initial_inventory.get("files", initial_inventory)
for name, record in initial_inventory.items():
    assert digest(packet / name) == record["sha256"]
last, initial_traces = "", {}
for name, (model, _) in PROFILES.items():
    trace = json.loads((runs / f"{name}-initial-trace.json").read_bytes())
    assert trace["dispatchModels"] == trace["responseModels"] == [model]
    assert len(trace["completeSharedArticlesVerified"]) == 28
    expected = 4 if name == "claude" else 1
    assert trace["maxConcurrentToolCalls"] == trace["maxToolRequestsPerResponse"] == expected
    assert last < trace["firstCall"] <= trace["lastEvent"]
    last = trace["lastEvent"]
    initial_traces[name] = {
        key: trace[key] for key in ("requestedModel", "sessionId", "snapshot", "logSha256",
                                   "reportSha256", "firstCall", "lastEvent",
                                   "maxConcurrentToolCalls", "maxToolRequestsPerResponse",
                                   "unsuccessfulToolCalls")
    }

ledger = json.loads(git("show", head + ":docs/n1-sources/batch-185-progress.json"))
changed = git("diff", "--name-only", initial, head, "--", "kanji", "words").decode().splitlines()
assert len(changed) == 19
new_articles = [f"kanji/{ch}.md" for ch in ledger["membership"]]
new_articles += [row["article"] for row in ledger["supportMappings"] if row["newArticle"]]
reused = sorted({row["article"] for row in ledger["changedReusedPassages"]})
assert len(new_articles) == 27 and len(reused) == 23
assert len(ledger["requiredReciprocalPairs"]) == 41
all_articles = new_articles + reused
chunks(packet, "confirm-articles", [
    "FILE " + name + "\n" + git("show", head + ":" + name).decode()
    for name in all_articles])
chunks(packet, "confirm-diff", git(
    "diff", "--unified=3", initial, head, "--", "kanji", "words").decode().splitlines())
comparison = [
    "words/厳重.md", "words/辰.md", "words/酸素.md", "words/台風.md", "words/ここ.md",
]
chunks(packet, "confirm-comparison", [
    "UNCHANGED FILE " + name + "\n" + git("show", head + ":" + name).decode()
    for name in comparison])
entries = ET.fromstring(git("show", head + ":docs/n1-sources/batch-185-jmdict.xml"))
assert len(entries) == 180
chunks(packet, "confirm-families", [ET.tostring(entry, encoding="unicode") for entry in entries])
put("confirm-reuse-families.txt", (files / "b185-review-evidence/reuse-families.xml").read_text("utf-8"))
external = json.loads(git("show", head + ":docs/n1-sources/batch-185-external-evidence.json"))
document("confirm-external", external)
put("confirm-source-evidence.json", external["reviewSourceEvidence"])
frozen = json.loads(git("show", head + ":docs/n1-sources/source-index.json"))
document("confirm-frozen", [row for row in frozen if row["kanji"] in ledger["membership"]])
put("confirm-ledger.json", ledger["sources"]["reviewCorrections"])
for field in ("supportMappings", "supplementaryMappings", "requiredReciprocalPairs",
              "readingDispositions", "curatedProjection", "quizAudit", "wordQuizAudit",
              "kanjiQuizAudit", "accounting"):
    document("confirm-ledger-" + field, ledger[field])

manifest = json.loads((files / f"b185-manifest-{head[:12]}.json").read_bytes())
assert manifest["snapshot"] == head and not manifest["missingOrMismatchedRuntimePaths"]
assert manifest["verifiedRuntimeHashes"] == 10687
document("confirm-manifest", manifest)
put("confirm-package-check.txt", (files / f"b185-package-check-{head[:12]}.txt").read_text("utf-8"))
lint = json.loads((files / "b185-local-proofs.json").read_bytes())
assert not lint["newArticleLintErrors"]
assert lint["newArticleLintWarnings"] == ["kanji/箇.md: カ example 個所 does not declare 箇 in kanji:"]
assert len(lint["preExistingLint"]["draft"]["errors"]) == 11
assert len(lint["preExistingLint"]["draft"]["warnings"]) == 82
document("confirm-local-proofs", lint)
for name in ("audit", "quiz_safety", "reading_exposure", "reading_options", "meta_scan",
             "budget", "grammar"):
    document("confirm-gate-" + name,
             (files / "b185-gates-confirmation-core" / (name + ".txt")).read_text("utf-8"))
supplement = files / "b185-gates-confirmation-supplement"
assert json.loads((supplement / "results.json").read_bytes()) == {"lint": 1, "word_quiz": 0}
put("confirm-supplemental-gates.json", {
    "results": {"lint": 1, "word_quiz": 0},
    "lint": "Eleven inherited errors, 82 inherited warnings and the one explicitly proved alternate-spelling warning. Exact-base and full new-article details are in confirm-local-proofs.",
    "wordQuiz": "Zero attested/too-few problems. The complete unfiltered current label dossier and exact reading proof are supplied instead of duplicating the lengthy per-target raw tables.",
    "rawFilesPreserved": {
        name: {"bytes": (supplement / name).stat().st_size, "sha256": digest(supplement / name)}
        for name in ("lint.txt", "word_quiz.txt")
    },
    "limits": "Raw files are preserved for closure; this summary is not a claim that the reviewer read them. Concrete selector evidence and full labels remain separately supplied.",
})
reading = json.loads((files / "b185-word-reading-proof.json").read_bytes())
assert reading["candidateCommit"] == head
assert reading["candidateManifestSha256"] == manifest["manifestSha256"]
document("confirm-word-reading", reading)
reading_regression = f"b185-reading-regressions-{head[:12]}-{manifest['contentVersion']}.json"
for name, prefix in (
    ("b185-kanji-meaning-proof.json", "confirm-kanji-meaning"),
    ("b185-reverse-kanji.json", "confirm-reverse-kanji"),
    ("b185-meaning-delta.json", "confirm-meaning-delta"),
    (reading_regression, "confirm-reading-regressions"),
):
    document(prefix, json.loads((files / name).read_bytes()))

meaning = json.loads((files / "b185-meaning-regressions.json").read_bytes())
dossier = json.loads((files / "b185-meaning-label-dossier.json").read_bytes())
assert dossier["snapshot"] == head and dossier["allTargets"] == 38
assert len(dossier["labels"]) == 3432
assert len(meaning["pairs"]) == 26 and len(meaning["partialPoolChecks"]) == 52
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
    "candidate": head,
    "allTargets": [{"word": r["target"], "title": r["title"], "newArticle": r["newArticle"]}
                   for r in dossier["targets"]],
    "distinctLabels": len(labels), "directPairs": meaning["pairs"],
    "fullPairDraws": 10400, "partialPairDraws": 5200, "additionalTargetDraws": 3800,
    "legend": "Every actual label is printed once with complete target membership. tier is the retained cutoff approximation; sample is observed by the native-order port; outside-tier is a sampled label beyond that approximation. new-cutoff/new-sample compare against the all-new-word-exclusions-removed counterfactual, not a published snapshot. No semantic filtering.",
    "limits": "The separate meaning-delta proof reconstructs the actual entire initial word header corpus, including the removed optional target. Full label inventory and bounded ports/samples are evidence for semantic review, not semantic approval or exhaustive future-pool reachability.",
})
document("confirm-word-partial", meaning["partialPoolChecks"])
put("confirm-native-source.json", json.loads((files / "b185-native-source.json").read_bytes()))
put("confirm-selector-binding.json", {
    "initialSnapshot": initial, "candidate": head, "changedArticles": changed,
    "removedUnpublishedArticle": "words/竜.md",
    "selectorHeaderChanges": ledger["sources"]["reviewCorrections"]["selectorHeaderChanges"],
    "runtimePaths": {
        name: hashlib.sha256(git("show", head + ":" + name)).hexdigest()
        for name in all_articles
    },
    "freshCorrectedProofHashes": {
        name: digest(files / name) for name in (
            "b185-local-proofs.json", "b185-kanji-meaning-proof.json",
            "b185-reverse-kanji.json", "b185-meaning-regressions.json",
            "b185-meaning-delta.json", "b185-word-reading-proof.json",
            "b185-meaning-label-dossier.json", reading_regression)
    },
    "counts": {"families": 180, "frozenRows": 27, "cardScopedKeys": 13,
               "reciprocalPairs": 41, "publishedAdditions": 868, "absentAdditions": 360},
    "limits": "Core/local/meaning/reverse and two-pair delta ran on the corrected working tree immediately before its exact 24-path signed freeze; no learner bytes changed afterward. Manifest, packages, word-reading, complete labels and the four two-state reading regressions ran on the committed candidate. Ports are not native/device execution.",
})
put("confirm-review-process.json", {
    "initialTraces": initial_traces,
    "deviation": "The initial Claude run had seven batched responses, with up to four concurrent view calls. Its failed seriality trace is preserved and does not become compliant retroactively.",
    "remediationRequired": "A complete correctness replay of all 27 new articles and 23 reused articles, actual source clauses and complete dictionary families, in the original reviewer session with one tool call per response. Verify actual return coverage and serial trace before accepting.",
    "initialGrokFailures": "One denied web request, six out-of-bounds ranges, one nonexistent path. Three reuse families were already in original primary-1.txt at lines 452, 525 and 606; separately supplied complete entries now close that discovery gap.",
    "permissions": "Followups expose only view. No permission expansion or retry of denied fetches; supplied source observations are author evidence, not fresh reviewer retrieval.",
})
common_files = sorted(p.name for prefix in (
    "confirm-articles", "confirm-diff", "confirm-families", "confirm-comparison", "confirm-external",
    "confirm-frozen", "confirm-reuse-families")
    for p in packet.glob(prefix + "*.txt")) + ["confirm-source-evidence.json"]
all_files = sorted(p.name for p in packet.glob("confirm-*"))
common = (
    f"Original-reviewer confirmation of B185 {head} against {initial}. "
    f"The EXACT approved packet directory is {packet}. Use its absolute path verbatim. "
    "Repository-relative FILE labels are citation labels, not alternative filesystem paths. "
    "Your initial report remains in this session; no other review is supplied. "
    "Read every common file below completely: all 27 retained new articles, all 23 reused articles, "
    "the actual 19-article diff including the removed optional word, five comparison articles, all 180 "
    "complete pinned dictionary families, frozen metadata and attributed external evidence. "
    "Reconcile every own finding, optional suggestion and consequential limit as resolved, partially resolved, "
    "unresolved, withdrawn or optional. Supply separate facet and scoped-coverage verdicts and per-article "
    "dispositions; unassigned facets are not reviewed. Check changed passages for regressions. "
    "The two fresh external records are author-fetched evidence, not your fresh web access. "
    "No native/device acceptance is claimed. Use ONLY ONE view call per response, serially. "
    "Do not batch even independent reads. This followup exposes view only; do not retry denied network "
    "access or request new permissions. No edits, commands, delegation or unrelated directories. "
    "Do not turn uncertainty into a new rule or require optional expansion. Common files:\n"
    + "\n".join(str(packet / name) for name in common_files)
)
specific = {
    "claude": (
        "Your initial tool trace was noncompliant (seven batched responses, up to four simultaneous reads). "
        "This must be a COMPLETE serial correctness replay of all retained new and changed reused articles "
        "with the complete families and relevant source evidence, not merely a diff confirmation. "
        "The optional standalone 竜 article is removed. Native たつ is attested by actual Daijisen lexical "
        "entries, as is りょう; neither a frequency rule nor a categorical ban is inferred. リュウ in 恐竜 "
        "and たつ in 竜巻 still support both selected character readings. Check all remaining noun/compound "
        "claims instead of assuming deletion resolves unrelated issues. Kanjipedia explicitly attests "
        "友情に―い under 篤い: reassess your F2 gap against this exact evidence. The Common words item "
        "now says recognition spelling, without inventing rarity. Check the intransitive risk example, "
        "慎む/謹む sense boundaries, source-only readings and the preserved frozen radical/reading metadata. "
        "The historical 名簿 ID in 帳簿's footer remains optional trace information, not a learner reading."
    ),
    "gpt": (
        "Read EVERY confirm-* evidence file listed below completely. Only two retained headers changed: "
        "direct 厳粛/厳重 and 窮屈/厳重 exclusions. The optional standalone 竜 target is removed, not repaired "
        "by a kanji exclusion or a change to the app. Actual initial/corrected corpus probes reproduce the "
        "two strictness collisions and the removed 竜/辰 partial-pool ambiguity. Inspect all 3432 unfiltered "
        "labels and complete target membership for 38 targets, including fallback promotions. There are "
        "17 new words, 41 mapped reciprocal pairs, 27 frozen rows and 13 selected keys; preserved N2/N5 "
        "identities and source-only alternatives remain unchanged. Review all source-footer, navigation "
        "and five reused-character-list corrections. Raw legacy reading_options still flags three "
        "over-approximations; fresh exact enumeration and 64 two-state cases/6400 draws explain why curated "
        "slots prevent them in these named pools. Lint retains 11 exact-base errors and 82 warnings plus "
        "one proved alternate-spelling warning; do not relabel them green. The summary avoids duplicating "
        "raw word-option tables: full labels, source-bound word-reading checks and exact raw hashes remain. "
        "No native, arbitrary-pool or phone approval follows. All evidence names below are relative "
        "to the exact packet directory above; prepend that directory when calling view:\n"
        + "\n".join(all_files)
    ),
    "grok": (
        "Reassess all four findings, three unresolved reuse claims and optional suggestions. 窒息 now has "
        "a positive intransitive 子どもが窒息する risk example, with cause で and an explicit not-yet-occurred "
        "distinction; the noun-use training example remains. 慎む/謹む have つつしむ plus the sourced "
        "careful/refrain versus reverent distinction; the kiln alternatives have かま. Kanjipedia's actual "
        "篤い entry explicitly attests 友情に―い, so reassess the collocation gap rather than infer rarity. "
        "The three complete families 1590250,1591970,1600180 WERE in original primary-1.txt at lines "
        "452,525,606; your initial report did not locate them. They are separately supplied in "
        "confirm-reuse-families.txt as well as the complete ordered source packet. Inspect their full "
        "restrictions to resolve each claim; no absence assertion should survive merely from the prior "
        "read gap. The optional standalone dragon article is deferred, not declared invalid; the kanji "
        "uses 恐竜 and 竜巻 for practice. Alternate-compound readings were added, but optional table "
        "reformatting and extra construction examples were not required. No phone/native rendering is claimed."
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
