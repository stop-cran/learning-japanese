"""Bind the revised B184 articles, source clauses and fresh selector evidence."""
import hashlib
import json
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path

from b171_panel import PROFILES, chunks

root = Path.cwd()
files = Path(__file__).parent
state = json.loads((files / "b184-panel-state.json").read_bytes())
packet = Path(state["packet"])
runs = files / "b184-review-runs"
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
assert head == "85448de30b4b49a757693caa64d70ce62ac7fa6c"
assert not git("status", "--porcelain").strip()
assert not list(packet.glob("confirm-*"))
last = ""
initial_traces = {}
for name, (model, _) in PROFILES.items():
    trace = json.loads((runs / f"{name}-initial-trace.json").read_bytes())
    assert trace["dispatchModels"] == trace["responseModels"] == [model]
    assert len(trace["completeSharedArticlesVerified"]) == 27
    expected = 3 if name == "claude" else 1
    assert trace["maxConcurrentToolCalls"] == trace["maxToolRequestsPerResponse"] == expected
    assert last < trace["firstCall"] <= trace["lastEvent"]
    last = trace["lastEvent"]
    initial_traces[name] = {
        key: trace[key] for key in ("requestedModel", "sessionId", "snapshot", "logSha256",
                                   "reportSha256", "firstCall", "lastEvent",
                                   "maxConcurrentToolCalls", "maxToolRequestsPerResponse")
    }

ledger = json.loads(git("show", head + ":docs/n1-sources/batch-184-progress.json"))
changed = git("diff", "--name-only", initial, head, "--", "kanji", "words").decode().splitlines()
assert len(changed) == 15
new_articles = [f"kanji/{ch}.md" for ch in ledger["membership"]]
new_articles += [row["article"] for row in ledger["supportMappings"] if row["newArticle"]]
reused = sorted({row["article"] for row in ledger["changedReusedPassages"]})
assert len(new_articles) == 27 and len(reused) == 17
assert len(ledger["requiredReciprocalPairs"]) == 35
all_articles = new_articles + reused
chunks(packet, "confirm-articles", [
    "FILE " + name + "\n" + git("show", head + ":" + name).decode()
    for name in all_articles])
chunks(packet, "confirm-diff", git(
    "diff", "--unified=3", initial, head, "--", "kanji", "words").decode().splitlines())
comparison = [
    "words/課税.md", "words/体系.md", "words/題名.md", "words/地名.md",
    "words/氏名.md", "words/名字.md", "words/題.md", "words/制度.md", "words/方法.md",
    "words/上げる.md", "words/家賃.md",
]
chunks(packet, "confirm-comparison", [
    "UNCHANGED FILE " + name + "\n" + git("show", head + ":" + name).decode()
    for name in comparison])
entries = ET.fromstring(git("show", head + ":docs/n1-sources/batch-184-jmdict.xml"))
assert len(entries) == 225
chunks(packet, "confirm-families", [ET.tostring(entry, encoding="unicode") for entry in entries])
external = json.loads(git("show", head + ":docs/n1-sources/batch-184-external-evidence.json"))
put("confirm-source-evidence.json", external["reviewSourceEvidence"])
put("confirm-ledger.json", ledger["sources"]["reviewCorrections"])
for field in ("supportMappings", "supplementaryMappings", "requiredReciprocalPairs",
              "readingDispositions", "curatedProjection", "quizAudit", "wordQuizAudit",
              "kanjiQuizAudit", "accounting"):
    document("confirm-ledger-" + field, ledger[field])

manifest = json.loads((files / f"b184-manifest-{head[:12]}.json").read_bytes())
assert manifest["snapshot"] == head and not manifest["missingOrMismatchedRuntimePaths"]
assert manifest["verifiedRuntimeHashes"] == 10650
document("confirm-manifest", manifest)
put("confirm-package-check.txt", (files / f"b184-package-check-{head[:12]}.txt").read_text("utf-8"))
lint = json.loads((files / "b184-local-proofs.json").read_bytes())
assert not lint["newArticleLintErrors"] and not lint["newArticleLintWarnings"]
assert len(lint["preExistingLint"]["draft"]["errors"]) == 9
assert len(lint["preExistingLint"]["draft"]["warnings"]) == 72
document("confirm-local-proofs", lint)
for name in ("audit", "quiz_safety", "reading_exposure", "reading_options", "meta_scan",
             "budget", "grammar", "lint", "word_quiz"):
    phase = "confirmation-supplement" if name in ("lint", "word_quiz") else "confirmation-core"
    document("confirm-gate-" + name, (files / f"b184-gates-{phase}" / (name + ".txt")).read_text("utf-8"))
reading = json.loads((files / "b184-word-reading-proof.json").read_bytes())
assert reading["candidateCommit"] == head
assert reading["candidateManifestSha256"] == manifest["manifestSha256"]
document("confirm-word-reading", reading)
proofs = (
    ("b184-kanji-meaning-proof.json", "confirm-kanji-meaning"),
    ("b184-reverse-kanji.json", "confirm-reverse-kanji"),
    ("b184-meaning-delta.json", "confirm-meaning-delta"),
    ("b184-sulfur-regression.json", "confirm-sulfur-regression"),
)
for name, prefix in proofs:
    document(prefix, json.loads((files / name).read_bytes()))

meaning = json.loads((files / "b184-meaning-regressions.json").read_bytes())
dossier = json.loads((files / "b184-meaning-label-dossier.json").read_bytes())
assert dossier["snapshot"] == head and dossier["allTargets"] == 47
assert len(dossier["labels"]) == 2601
assert len(meaning["pairs"]) == 32 and len(meaning["partialPoolChecks"]) == 64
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
    "fullPairDraws": 12800, "partialPairDraws": 6400, "additionalTargetDraws": 4700,
    "legend": "Every actual label is printed once with complete target membership. tier is the retained cutoff approximation; sample is observed by the native-order port; outside-tier is a sampled label beyond that approximation. new-cutoff/new-sample compare against the named all-new-word-exclusions-removed counterfactual, not a published snapshot. No semantic filtering.",
    "limits": "The separate meaning-delta proof compares the actual initial and corrected candidates. Full label inventory and bounded ports/samples are evidence for semantic review, not semantic approval or exhaustive future-pool reachability.",
})
document("confirm-word-partial", meaning["partialPoolChecks"])
put("confirm-native-source.json", json.loads((files / "b184-native-source.json").read_bytes()))
put("confirm-selector-binding.json", {
    "initialSnapshot": initial, "candidate": head, "changedArticles": changed,
    "selectorHeaderChanges": ledger["sources"]["reviewCorrections"]["selectorHeaderChanges"],
    "runtimePaths": {
        name: hashlib.sha256(git("show", head + ":" + name)).hexdigest()
        for name in all_articles
    },
    "freshCorrectedProofHashes": {
        name: digest(files / name) for name in (
            "b184-local-proofs.json", "b184-kanji-meaning-proof.json",
            "b184-reverse-kanji.json", "b184-meaning-regressions.json",
            "b184-meaning-delta.json", "b184-word-reading-proof.json",
            "b184-meaning-label-dossier.json")
    },
    "earlierSulfurProof": {
        "sha256": digest(files / "b184-sulfur-regression.json"),
        "status": "Earlier two-state author probe, not a fresh run. No reading-selector field changed in the review corrections; fresh reading diagnostics and word-reading checks are also supplied.",
    },
    "counts": {"families": 225, "frozenRows": 26, "cardScopedKeys": 11,
               "reciprocalPairs": 35, "publishedAdditions": 858, "absentAdditions": 370},
    "limits": "Core/local/meaning/reverse and six-pair delta ran on the corrected working tree immediately before its exact 20-path signed freeze; no learner bytes changed afterward. Manifest, packages, word-reading and complete labels ran on the committed candidate. Ports are not native/device execution.",
})
put("confirm-review-process.json", {
    "initialTraces": initial_traces,
    "deviation": "The initial Claude run issued three concurrent web requests, all denied. Its failed seriality trace is retained and does not become compliant retroactively.",
    "remediationRequired": "A complete correctness re-check of every new article and changed reused passage, actual source clauses and complete dictionary families, in the original reviewer session with one tool call per response. Verify actual return coverage and serial trace before accepting.",
    "permissions": "Followups expose only view. No permission expansion or retry of denied fetches; supplied short source clauses are author evidence, not fresh reviewer retrieval.",
})
common_files = sorted(p.name for prefix in (
    "confirm-articles", "confirm-diff", "confirm-families", "confirm-comparison")
    for p in packet.glob(prefix + "*.txt")) + ["confirm-source-evidence.json"]
all_files = sorted(p.name for p in packet.glob("confirm-*"))
common = (
    f"Original-reviewer confirmation of B184 {head} against {initial}. "
    f"The EXACT approved packet directory is {packet}. Use its absolute path verbatim. "
    "Repository-relative FILE labels are citation labels, not alternative filesystem paths. "
    "Your initial report remains in this session; no other review is supplied. "
    "Read every common file below completely: all 27 new articles, all 17 reused articles, the actual "
    "15-article diff, 11 complete comparison articles, all 225 complete pinned families and 21 short "
    "public-source records with a separately attributed PDF attestation. "
    "Reconcile every own finding, optional suggestion and consequential limit as resolved, partially resolved, "
    "unresolved, withdrawn or optional. Supply separate facet and scoped-coverage verdicts and per-article "
    "dispositions; unassigned facets are not reviewed. Check changed passages for regressions. "
    "Short source clauses are recovered from successful author fetches, with timestamps and result hashes. "
    "They are supplied evidence, not your fresh web access. No native/device acceptance is claimed. "
    "Use ONLY ONE view call per response, serially. Do not batch even independent reads. "
    "This followup exposes view only; do not retry denied network access or request new permissions. "
    "No edits, commands, delegation or unrelated directories. Do not turn uncertainty into a new rule "
    "or require optional expansion. Common files:\n" + "\n".join(str(packet / name) for name in common_files)
)
specific = {
    "claude": (
        "Your initial run issued three concurrent fetches, contrary to the serial constraint. The preserved "
        "trace remains noncompliant. This must be a COMPLETE serial correctness re-check of the current "
        "27 new articles and 17 reused articles, using all the complete families and relevant short clauses, "
        "not just a diff confirmation. Do not read another review. Reassess the exact F1 claim against the "
        "Seisenban clause and existing 課税 article rather than assuming JMdict excludes that sense. The PDF "
        "attests 碑（いしぶみ）を読む but is not frequency evidence; the article does not claim frequency. "
        "The second 禍根 sentence is simplified; distinguish this clarity change from evidence that the old "
        "translation contradicted the noun. Every F5 source has a short actual clause/header. 座礁's broader "
        "shoal definition is from Seisenban, not Daijisen. Check 租's paid-borrowing direction and all source-only "
        "rows carefully. Explain any consequential evidence still missing without inventing rarity."
    ),
    "gpt": (
        "Read EVERY confirm-* evidence file listed below completely. Reassess all four findings and the 禅/せん "
        "limit against the actual noun entries headed ぜん, including historical succession; character セン alone "
        "does not establish a lexical alternative. This is bounded evidence, not proof of universal absence. "
        "Three selector headers changed: 租 title, 名称 exclusions, 秩序 exclusions. Fresh corrected meaning, "
        "kanji, reverse, manifest, packages, word-reading and complete labels are supplied. Do not infer selector "
        "equality or safety from a green count. Inspect all 2601 unfiltered labels and their full membership for "
        "47 targets, including newly promoted fallback choices and partial/reverse cases. Six new direct "
        "exclusion pairs include your three reported collisions and three tightly related naming pairs; "
        "meaning-delta compares actual initial/corrected candidates, while the other counterfactual removes "
        "new-word exclusions. The earlier sulfur probe is explicitly not fresh. Check unchanged identities, "
        "26 source rows, 11 selected keys, 35 required mappings and all 17 reused changes. All evidence:\n"
        + "\n".join(str(packet / name) for name in all_files)
    ),
    "grok": (
        "Reassess all five findings and the historical-source limits against the exact revised text and short "
        "source clauses. The 黄 row now uses 黄金/おうごん, while こがね remains separately explained. "
        "石文 has いしぶみ and the ひ restriction; 禅 points to the Readings table; 禍 names the archaic versus "
        "musical-word distinction without reuse jargon. 租 says tax; renting, explains paid borrowing and glosses "
        "みつぎ/ちんがり against 家賃. Check clarity, not merely the presence of edits. 発祥's researching "
        "description and kana on 坐礁/坐禅/賞賛 are corrected. No new frequency claim, 発祥する lesson, "
        "death-anniversary expansion or paragraph-density rewrite was added. Report source attribution "
        "limits honestly; no fresh independent web or phone rendering is claimed."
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
