"""Bind B202's evidence-based dispositions to completed, original-reviewer reports."""
import hashlib
import json
import subprocess
from datetime import datetime
from pathlib import Path

F = Path(__file__).parent
INITIAL = "92667b1f6e4b3459db0bc38f0417984b0c548886"
FINAL = "02e92033219e8703616b1aa7d8e0fde3e32565da"
BASE = "8c9644c276fef74938f5bfc3c056181ee19c94db"
sha = lambda raw: hashlib.sha256(raw).hexdigest()
load = lambda path: json.loads(path.read_bytes())
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == FINAL
assert not subprocess.check_output(["git", "status", "--porcelain"])
models = {"correctness": "claude-opus-5.5", "consistency": "gpt-6.2-sol",
          "comprehensibility": "gemini-4-neon"}
receipts, counts, usage, intervals, calls = {}, {}, {}, [], []
for facet, model in models.items():
    receipts[facet], counts[facet], usage[facet] = {}, {}, {}
    stages = [
        ("initial", F / "b202-review-runs", INITIAL),
        ("confirmation", F / "b202-confirmation-runs", FINAL),
    ]
    if facet == "correctness":
        stages.append(("corrective-addendum",
                       F / "b202-confirmation-addenda" / "correctness-8de0664b11d7", FINAL))
    for stage, folder, snapshot in stages:
        path, = folder.glob(facet + "-*-receipt.json")
        record = load(path)
        assert record["snapshot"] == snapshot and record["facet"] == facet
        assert record["requestedModel"] == record["selectedModel"] == model
        assert set(record["observedResponseModels"]) == {model}
        deviation = (facet, stage) == ("correctness", "confirmation")
        assert record["maxCallsPerResponse"] == (3 if deviation else 1)
        assert len(record["overlappingCalls"]) == (3 if deviation else 0)
        extras = [p for p in folder.glob(facet + "-supplement-*.json")
                  if load(p)["originalReceiptSha256"] == sha(path.read_bytes())]
        extra, = extras
        supplement = load(extra)
        assert supplement["responseModels"] == record["observedResponseModels"]
        assert set(supplement["usageModels"]) == {model}
        if supplement["billingTokenDetailModels"]:
            assert set(supplement["billingTokenDetailModels"]) == {model}
        assert not supplement["remainingRequiredCommonGaps"]
        for number, item in enumerate(record["reports"], 1):
            report = folder / f"{facet}-report-{number}.md"
            assert sha(report.read_bytes()) == item["sha256"]
        receipts[facet][stage] = {
            "path": str(path.relative_to(F)), "sha256": sha(path.read_bytes()),
            "supplement": str(extra.relative_to(F)), "supplementSha256": sha(extra.read_bytes()),
        }
        counts[facet][stage] = record["observedResponseModels"][model]
        usage[facet][stage] = supplement["usageModels"][model]
        intervals += [(datetime.fromisoformat(row["start"]), datetime.fromisoformat(row["end"]),
                       record["sessionId"]) for row in supplement["activeTurnIntervals"]]
        calls += [(datetime.fromisoformat(row["start"]), datetime.fromisoformat(row["end"]),
                   record["sessionId"]) for row in record["timings"]]
        if facet == "comprehensibility" and stage == "confirmation":
            expected = {f"render/{width}-{i}.png"
                        for width in ("desktop", "mobile") for i in ("02", "17", "19", "20", "22")}
            expected |= {"scroll/mobile-02-right.png", "scroll/mobile-22-right.png"}
            images = {row["source"]: row["sha256"]
                      for row in record["views"] if row.get("image")}
            assert set(images) == expected
            for name, digest in images.items():
                zone, leaf = name.split("/")
                folder = F / ("b202-confirm-render-final" if zone == "render"
                              else "b202-confirm-scroll-final")
                assert sha((folder / leaf).read_bytes()) == digest, name
for rows in (intervals, calls):
    active = []
    for start, end, session in sorted(rows):
        assert end >= start
        active = [row for row in active if row[1] > start]
        assert all(row[2] == session for row in active), ("Cross-reviewer overlap", session)
        active.append((start, end, session))

complete_initial = F / "b202-review-runs" / "consistency-final-report.md"
assert sha(complete_initial.read_bytes()) == "0c6ab0bd11ece54f548c390f6f503c29835dc588625d458fed23832b80fec553"
changes = subprocess.check_output([
    "git", "-c", "core.quotepath=false", "diff", "--name-status", BASE, FINAL,
    "--", "kanji", "words", "articles",
]).decode("utf-8").splitlines()
article_verdicts = {}
for line in changes:
    status, path = line.split("\t")
    assert status in {"A", "M"} and path.endswith(".md")
    article_verdicts[path] = {
        "correctness": "CLEAN", "consistencyAndQuizSafety": "CLEAN",
        "scopedCoverage": "CLEAN", "comprehensibility": "CLEAN",
        "scope": "Complete new article" if status == "A" else "B202 changes, not all inherited content",
    }
assert len(article_verdicts) == 23
record = {
    "schemaVersion": 1, "batch": 202, "baseCommit": BASE,
    "selectionBase": "301651e1f6b8dc9adce43fab0da206a3ec9a9089",
    "initialSnapshot": INITIAL, "snapshot": FINAL, "contentVersion": "d120cecf5f4d0fdc",
    "reviewsAccepted": list(models), "receipts": receipts,
    "responseCounts": counts, "usageCounts": usage, "articleVerdicts": article_verdicts,
    "actionableOpenFindings": [], "pendingReportClarifications": [],
    "additionalCompleteReports": [{
        "facet": "consistency", "stage": "initial", "path": str(complete_initial.relative_to(F)),
        "sha256": sha(complete_initial.read_bytes()),
        "method": "Complete task_complete report extracted unchanged from the sealed initial event prefix; the cross-session summary is retained separately.",
    }],
    "verdicts": {
        "correctness": {
            "assignedFacet": "CLEAN", "scopedCoverage": "CLEAN",
            "scope": "All 23 focal articles initially; all five revised articles confirmed. Forty-one complete pinned families carried forward; frozen records, pin, reading-source/stroke/policy evidence and applicable kanji comparison headings/readings completed in confirmation. No quiz or visual certification.",
        },
        "consistency": {
            "assignedFacet": "CLEAN", "scopedCoverage": "CLEAN",
            "scope": "All 23 focal articles, 41 complete families, 61 of 158 comparisons and 34 initial vectors/1,302 labels/244 reverse exposures in the bounded initial review. All five revised articles, both changed guarded vectors and actual literal native/port witnesses confirmed; 32 vectors explicitly carried forward.",
        },
        "comprehensibility": {
            "assignedFacet": "CLEAN", "scopedCoverage": "CLEAN",
            "scope": "All 23 initial article texts; 34 initial images covering all 10 new articles at both widths and all six new table ends plus selected retained views. Five revised articles and 12 current images confirmed; other initial evidence explicitly carried forward. No dictionary or quiz-safety takeover.",
        },
    },
    "findings": [
        {"id": "ichinomiya-type", "report": "correctness F1, first part",
         "originalSeverity": "low, medium confidence", "disposition": "withdrawn",
         "evidence": "The existing format explicitly classifies on-first mixed compounds as kango. 一之宮's body already explains イチ plus の and みや; no metadata change was needed."},
        {"id": "proverb-coarse-type", "report": "correctness F1, second part",
         "originalSeverity": "low, medium confidence", "disposition": "optional",
         "evidence": "The four-value schema has no dedicated sentence/expression type. The proverb explicitly explains its mixed whole-sentence structure. Bounded c253e source tracing shows a raw type tag on the study screen, origin-tag suppression in the English prompt, and a type-equality score point, not an automatic Sino-Japanese-compound gloss. No whole-app or UI-execution claim."},
        {"id": "amount-completion", "report": "correctness F2",
         "severity": "minor", "disposition": "resolved",
         "evidence": "Word也 now says the stated sum is complete with no further amount following, avoiding a decimal-only implication. The original reviewer confirmed it against the headed Daijisen/Nikkoku evidence."},
        {"id": "proverb-condition", "report": "correctness F3",
         "severity": "minor", "disposition": "resolved",
         "evidence": "The composition row now says the form expresses a general condition here. The original reviewer freshly checked Gakkenば(二)3 and its historical qualification. The usable if/when gloss is not turned into a universal classical/modern framework claim."},
        {"id": "range-interruption", "report": "correctness optional O1",
         "disposition": "resolved",
         "evidence": "The interruption qualification is now explicitly limited to the preceding separate-occasions use, not a denial of Daijisen's continuous-time sense."},
        {"id": "shrine-example-scope", "report": "correctness optional O2",
         "disposition": "resolved",
         "evidence": "Both examples explicitly refer to a shrine title; surviving place names are acknowledged and a bare sign is no longer asserted to exclude a town name. This clarification was also checked in the other facets."},
        {"id": "nari-noun-wording", "report": "correctness optional O3",
         "disposition": "optional",
         "evidence": "The contrast with the ordinary noun money remains a bounded teaching distinction, not a denial of JMdict's noun/suffix POS for the formula."},
        {"id": "ichinomiya-jingu", "report": "consistency F1",
         "severity": "minor", "disposition": "resolved",
         "evidence": "Direct 一之宮/神宮 guard protects possible dual shrine titles without treating them as synonyms. The actual initial RED exposes the pair; both-order/both-direction GREEN retains only the correct shrine plus camera/hotel instead of padding with the excluded card. Current30-case native and30-pair port proofs are bound to02e. Only two guarded vectors change; no replacement ambiguity was established in their actual labels."},
        {"id": "standalone-receipt-reading", "report": "comprehensibility F1",
         "severity": "minor", "disposition": "resolved",
         "evidence": "The kanji也 reading row now supplies きんさんまんえんなり and explains formal参 as三, consistent with the word card. The original reviewer checked the current text and desktop/mobile table rendering."},
        {"id": "retained-fire-day-note", "report": "consistency optional",
         "disposition": "optional",
         "evidence": "The inherited 火/day wording is unchanged at the base; the new proverb's 火/ひ assignment is correct. The old note is not certified or silently repaired in B202."},
        {"id": "reader-polish", "report": "comprehensibility optional notes",
         "disposition": "optional",
         "evidence": "Extra Japanese range contrast, explicit monetary-prefix金 explanation and よみます kana in the proverb's second sentence were not added. No optional expansion was used to prolong review."},
    ],
    "execution": {
        "initialReviewsBlind": True, "reviewerProcessesSerial": True,
        "crossReviewerToolOverlap": False, "crossReviewerActiveTurnOverlap": False,
        "allInitialMaxCallsPerResponse": 1, "allInitialToolOverlaps": 0,
        "firstCorrectnessConfirmationMaxCalls": 3,
        "firstCorrectnessConfirmationOverlappingCalls": 3,
        "firstCorrectnessConfirmationOverlappingGroups": 2,
        "correctiveAddendumMaxCalls": 1, "correctiveAddendumOverlaps": 0,
        "otherConfirmationMaxCalls": 1, "otherConfirmationOverlaps": 0,
        "processDeviation": "The first correctness confirmation's serial claim was contradicted by two overlapping-call groups. That report and receipt remain unchanged. Acknowledged, bounded serial rereads reconfirmed its dispositions; they do not erase the earlier deviation.",
        "responseAndUsageFamiliesAgree": True, "separateDispatchModelExposed": False,
        "countLimit": "Initial GPT has79 response and78 usage events; actual model family agrees, not a one-to-one response/billing mapping. Exact counts for every later segment are above.",
        "sourceDelivery": "View-only receipts remain intact. Supplements credit two complete identified shell deliveries where overview/diff were not view calls. Text delivery and model records do not establish comprehension.",
    },
    "coverageClarifications": [
        "The first correctness review's missing source/comparison coverage was completed selectively in its original-reviewer confirmation; no claim that all158 comparison articles were read.",
        "The five revised runtime articles are the entire diff since initial review. The other18 articles and41 canonical dictionary families remain unchanged, not freshly reread by every reviewer.",
        "The new 神宮 guarded-target vector has11 current labels but no old guarded-target vector. It is not a list of11 newly reachable labels.",
        "All five new word Meaning sections have two translated sentences; the proverb's second is metalinguistic recognition, not independent transfer evidence.",
        "The original raw meaning JSON was displaced by a nested generator filename error, then reconstructed byte-identically to its pre-existing frozen SHA. The immutable initial packet and reports were untouched; continuous raw-file preservation is not claimed.",
    ],
    "limits": [
        "CLEAN is bounded to assigned facets and inspected scope, not exhaustive linguistic or native-speaker certification.",
        "Raw reading_options and lint return1. Ten errors and55 retained warnings are reproduced at the base; one intentional kana-alias warning remains. Conservative fallback signals, name-only exposures and arbitrary tiny pools are not universally cleared.",
        "The kana-headed にわたって reading proof's attested inventory is empty; canonical pinned support and sampled noncollision are not exhaustive alternative-reading evidence.",
        "Finite Python/native draws, approximate cutoff tiers and source hashes do not guarantee arbitrary future pools or readers. Extracted JVM code uses disclosed stand-ins.",
        "Browser renders are not installed Android, physical-phone, native-font, Room/Compose, touch or assistive-technology acceptance. Android#147 follows final N1 coverage.",
        "Public signatures, exact-SHA CI, immutable ZIP and anonymous indexed-package verification remain separate pending publication gates.",
    ],
    "runtimePublished": False,
}
target = F / "b202-acceptance.json"
assert not target.exists()
target.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"snapshot": FINAL, "facets": list(models), "responseCounts": counts,
                  "usageCounts": usage, "actionableOpenFindings": 0, "runtimePublished": False}))
