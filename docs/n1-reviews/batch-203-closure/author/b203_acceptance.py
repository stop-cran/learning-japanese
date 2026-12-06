"""Bind B203 dispositions to the original reviews and their verified follow-ups."""
import hashlib
import json
import subprocess
from datetime import datetime
from pathlib import Path

F = Path(__file__).parent
BASE = "32498175e80dfa17a5c3846d5a3c058bcd053bcd"
INITIAL = "4dceeea9541e674633d5a7419694160651a6a6b7"
LEARNER = "fa83f731a870bb959707f7cd64e4b54c7b8a69bf"
FINAL = "d4454ffa0fe3c8132d6715cc60cba7795e955569"
VERSION = "b088cf159de0befb"
sha = lambda raw: hashlib.sha256(raw).hexdigest()
load = lambda path: json.loads(path.read_bytes())
git = lambda *args: subprocess.check_output(
    ["git", "-c", "core.quotepath=false", *args]).decode("utf-8").strip()
assert git("rev-parse", "HEAD") == FINAL and not git("status", "--porcelain")
assert git("rev-parse", "origin/main") == BASE
assert not git("diff", "--name-only", LEARNER, FINAL, "--",
               "kanji", "words", "articles", "strokes", "manifest.json")
models = {"correctness": "claude-opus-5.5", "consistency": "gpt-6.2-sol",
          "comprehensibility": "gemini-4-neon"}
receipts, counts, usage, launches, intervals, calls = {}, {}, {}, {}, [], []


def reference(path):
    return {"path": path.relative_to(F).as_posix(), "sha256": sha(path.read_bytes())}


for facet, model in models.items():
    receipts[facet], counts[facet], usage[facet], launches[facet] = {}, {}, {}, {}
    stages = [
        ("initial", F / "b203-review-runs", INITIAL),
        ("confirmation", F / "b203-confirmation-runs", LEARNER),
    ]
    if facet == "consistency":
        stages.append(("code-followup", F / "b203-code-followup-runs", FINAL))
    for stage, folder, snapshot in stages:
        path, = folder.glob(facet + "-*-receipt.json")
        record = load(path)
        assert record["snapshot"] == snapshot and record["facet"] == facet
        assert set(record["observedResponseModels"]) == {model}
        deviation = (facet, stage) == ("correctness", "initial")
        assert record["maxCallsPerResponse"] == (2 if deviation else 1)
        assert len(record["overlappingCalls"]) == (1 if deviation else 0)
        extra, = [p for p in folder.glob(facet + "-supplement-*.json")
                  if load(p)["originalReceiptSha256"] == sha(path.read_bytes())]
        supplement = load(extra)
        assert supplement["responseModels"] == record["observedResponseModels"]
        assert set(supplement["usageModels"]) == {model}
        assert set(supplement["billingTokenDetailModels"]) <= {model}
        additional = []
        if facet == "consistency":
            if stage == "initial":
                delivery = F / "b203-consistency-snapshot-exposure.json"
                item = load(delivery)
                assert item["originalReceiptSha256"] == sha(path.read_bytes())
                assert all(not row["missingLines"] for row in item["snapshots"])
            elif stage == "confirmation":
                delivery, = folder.glob("consistency-shell-ranges-*.json")
                item = load(delivery)
                assert item["originalReceiptSha256"] == sha(path.read_bytes())
                assert not item["remainingRequiredDeliveryGaps"]
            else:
                delivery, = folder.glob("consistency-delivery-*.json")
                item = load(delivery)
                assert item["receiptSha256"] == sha(path.read_bytes())
                assert item["supplementSha256"] == sha(extra.read_bytes())
                assert not item["remainingSubstantiveDeliveryGaps"]
                assert sum(row["unobservableTerminalBlankLines"]
                           for row in item["deliveries"]) == 2
            additional.append(reference(delivery))
        else:
            assert not supplement["remainingRequiredCommonGaps"]
            assert not record.get("confirmationMissing", {})
        for number, item in enumerate(record["reports"], 1):
            report = folder / f"{facet}-report-{number}.md"
            assert sha(report.read_bytes()) == item["sha256"]
        receipts[facet][stage] = {
            **reference(path), "supplement": extra.relative_to(F).as_posix(),
            "supplementSha256": sha(extra.read_bytes()), "deliverySupplements": additional,
        }
        counts[facet][stage] = record["observedResponseModels"][model]
        usage[facet][stage] = supplement["usageModels"][model]
        launches[facet][stage] = {
            "requested": record["requestedModel"], "selected": record["selectedModel"],
            "responseAndUsage": model,
            "labelsAgree": record["requestedModel"] == record["selectedModel"] == model,
        }
        intervals += [(datetime.fromisoformat(row["start"]), datetime.fromisoformat(row["end"]),
                       record["sessionId"]) for row in supplement["activeTurnIntervals"]]
        calls += [(datetime.fromisoformat(row["start"]), datetime.fromisoformat(row["end"]),
                   record["sessionId"]) for row in record["timings"]]
        if facet == "comprehensibility":
            image_rows = [row for row in record["views"]
                          if row.get("image") or row.get("imageRequest")]
            assert len(image_rows) == (39 if stage == "initial" else 14)
            for row in image_rows:
                zone, name = row["source"].split("/", 1)
                folders = ({"render": "b203-author-final-render",
                            "scroll": "b203-author-final-right"} if stage == "initial" else
                           {"render": "b203-review-v1-render",
                            "scroll": "b203-review-v1-right"})
                assert sha((F / folders[zone] / name).read_bytes()) == row["sha256"]

for rows in (intervals, calls):
    active = []
    for start, end, session in sorted(rows):
        assert end >= start
        active = [row for row in active if row[1] > start]
        assert all(row[2] == session for row in active), ("Cross-reviewer overlap", session)
        active.append((start, end, session))

changes = git("diff", "--name-status", BASE, FINAL, "--", "kanji", "words", "articles").splitlines()
verdicts = {}
for line in changes:
    status, path = line.split("\t")
    assert status in {"A", "M"} and path.endswith(".md")
    verdicts[path] = {
        "correctness": "CLEAN", "consistencyAndQuizSafety": "CLEAN",
        "scopedCoverage": "CLEAN", "comprehensibility": "CLEAN",
        "scope": "Complete new article" if status == "A" else "B203 edits and relevant contradictions, not all inherited content",
    }
assert len(verdicts) == 14 and sum(line.startswith("A\t") for line in changes) == 9
assert load(Path("manifest.json"))["contentVersion"] == VERSION
checks = load(F / "b203-audit-edge-final-checks" / "results.json")
assert checks["runtimeManifestUnchanged"]
assert all(row["exitCode"] == row["expectedExitCode"] for row in checks["commands"])
code_report = (F / "b203-code-followup-runs" / "consistency-report-1.md").read_text("utf-8")
assert "Both original code findings are resolved" in code_report
assert "No consequential remaining issue" in code_report
record = {
    "schemaVersion": 1, "batch": 203, "baseCommit": BASE, "selectionBase": BASE,
    "initialSnapshot": INITIAL, "learnerReviewedSnapshot": LEARNER, "snapshot": FINAL,
    "contentVersion": VERSION, "reviewsAccepted": list(models), "receipts": receipts,
    "responseCounts": counts, "usageCounts": usage, "launchAndActualModels": launches,
    "articleVerdicts": verdicts, "actionableOpenFindings": [], "pendingReportClarifications": [],
    "codeVerdicts": {name: {"consistency": "CLEAN", "scopedCoverage": "CLEAN"}
                     for name in ("tools/audit_n1_batch.py", "tools/audit_n1_pilot.py",
                                  "tools/test_audit_n1_batch.py", "docs/n1-authoring-notes.md")},
    "verdictScopes": {
        "correctness": "All 14 focal texts, full selected primary/support families and bounded applicable comparisons initially; all 14 revised texts and exact diff reread in confirmation, with a fresh headed Daijisen 了察 check. Other source/comparison judgments explicitly carried. No code, quiz, visual or device certification.",
        "consistency": "All 14 texts and nine reciprocal links; complete applicable families and bounded comparison/option semantics, not all 83 comparison articles or every modeled label. Original learner/evidence findings confirmed at fa83. Only the four-file auditor correction and its evidence freshly reviewed at d445; original qualified learner verdicts carried.",
        "comprehensibility": "All 14 initial texts, 39 reported initial browser-image inspections; all revised texts reread, four changed articles and 14 revised captures confirmed. Unchanged source/comparison/visual work carried rather than called fresh. No linguistic or quiz-safety takeover.",
    },
    "findings": [
        {"id": "five-type-operation", "report": "consistency initial F1",
         "severity": "moderate", "disposition": "resolved",
         "evidence": "words/五.md:9 adds a Type-only ordinary-numeral cue. Same compiled source/JAR RED to GREEN includes both resource-prefix captions while shared choice hint remains number. Grading remains 五 Exact, 伍 and 5 Wrong, ご KanaOnly. Recognition is not a new identity."},
        {"id": "ryosatsu-construction", "report": "consistency initial F2",
         "severity": "minor", "disposition": "resolved",
         "evidence": "words/亮察.md:27-34 gives the attributed を/する construction using Daijisen's actual 了察 spelling, with kana, translation, dash explanation and explicit non-attestation of 亮 spelling. Fresh original correctness retrieval and both other confirmations support the bounded note."},
        {"id": "meaning-option-availability", "report": "consistency initial F3",
         "severity": "minor", "disposition": "resolved",
         "evidence": "The corrected port distinguishes loss of four-option format from a still-drawable three-option question; both before and after counts are 2800 partial and 2800 full draws. The before state removes guards counterfactually, not accepted main. Current native outputs retain the actual three-choice labels."},
        {"id": "go-alternate-reading-reachability", "report": "consistency initial F4",
         "originalStatus": "UNVERIFIED", "disposition": "resolved",
         "evidence": "Both い and いつ are included conservatively in the additional family-key inventory, without changing frozen ゴ/いつつ. Whole supported stack pools, Starter preservation/padding and all four 供 branches fill the three curated wrong slots before fallback. All16 branch fixtures and1472 sampled draws pass. Raw analytical reading_options remains exit1 with one い HIT, and the reduced伍+伊 counterexample remains real; no arbitrary/manual damaged-pool guarantee."},
        {"id": "count-denominators", "report": "consistency initial F5",
         "severity": "minor", "disposition": "resolved",
         "evidence": "Ledger separates10204 manifest.files,11272 runtime hash entries,11273 package files including manifest,11280 exported regular files. Four package counts sum to11273. No promotion of local candidates into delivery accounting."},
        {"id": "undotted-jargon", "report": "comprehensibility initial F1",
         "severity": "minor", "disposition": "resolved",
         "evidence": "kanji/亮.md:38 removes unexplained internal metadata jargon while retaining あき/らか allocation, frozen あきらか and recognition-only scope."},
        {"id": "name-use-antecedent", "report": "comprehensibility initial F2",
         "severity": "minor", "disposition": "resolved",
         "evidence": "kanji/伽.md:68-70 names KANJIDIC2's jinmeiyo classification before explaining that Buddhist vocabulary is not thereby personal-name vocabulary."},
        {"id": "raw-cue-coercion", "report": "consistency confirmation code F1",
         "severity": "moderate", "disposition": "resolved",
         "evidence": "Ordered raw declarations now compare even without a separate decision; 5/05 and true/yes no longer collapse under YAML equality. Exact passage and other-metadata checks remain. Original reviewer freshly reproduced both rejection and exact-decision acceptance."},
        {"id": "cue-delimiters-and-shared-reader", "report": "consistency confirmation code F2",
         "severity": "minor", "disposition": "resolved",
         "evidence": "Line-boundary front matter and cue extraction outside YAML support embedded--- and lone-/?, including through ordinary metadata(). Canonical word suffix rules and inherited nonword behavior remain. Controlled old-code42/11 RED, current42/507 GREEN and7828 unchanged corpus metadata records bind the correction."},
        {"id": "correctness-optional", "report": "correctness O1-O6",
         "disposition": "optional",
         "evidence": "Additional help gloss, explicit older 伊 use, ateji/rare wording, 楽人 source citation, adding 伽藍 to retained 藍's source-only row and language-neutral cue preference remain nonblocking. Fresh Daijisen supports がくにん. EN content remains English; locale-caption probes do not claim translated cue content."},
        {"id": "comprehension-optional", "report": "comprehensibility optional notes",
         "disposition": "optional",
         "evidence": "GFM hard-break wrapping, mobile キ/ャ wrap, source-internal phrasing, inline longer Italy spellings and an extra register note remain nonblocking. No expansion was added to force agreement."},
    ],
    "execution": {
        "initialReviewsBlind": True, "reviewerProcessesSerial": True,
        "crossReviewerToolOverlap": False, "crossReviewerActiveTurnOverlap": False,
        "initialCorrectnessMaxCallsPerResponse": 2, "initialCorrectnessOverlappingCalls": 1,
        "initialCorrectnessException": reference(F / "b203-correctness-process-exception.json"),
        "processDisposition": "The initial correctness report falsely said all calls were serial and misstated one source-contract scope. Its original report and exception remain unchanged. The original reviewer explicitly corrected both claims and reread the two affected contracts completely and serially in confirmation. This does not erase the initial exception.",
        "otherInitialAndAllFollowupMaxCalls": 1, "otherInitialAndAllFollowupOverlaps": 0,
        "responseAndUsageFamiliesAgree": True, "separateDispatchModelExposed": False,
        "sourceDelivery": "View-only receipts remain intact. Additive exact-shell/range receipts close their substantive delivery gaps. Code follow-up loses only two final blank lines before shell footers; those blanks are not claimed delivered. Text delivery and model records do not establish comprehension.",
    },
    "visualEvidence": {
        "initialImageRequests": 39, "confirmationImageRequests": 14,
        "reviewerReportedInspections": {"initial": 39, "confirmation": 14},
        "writerRevisedObservations": reference(F / "b203-review-visual-observations.json"),
        "independentPixelExposureAttestation": False,
        "limits": "Hashes and successful requests do not independently prove pixel exposure. Original reviewer observations and disclosed history-retention notices are preserved; their absence or later removal is not used as exposure proof. Browser captures are not Android/device/font acceptance. Historical411-candidate visual limits are separate and unchanged.",
    },
    "verification": reference(F / "b203-audit-edge-final-checks" / "results.json"),
    "coverageClarifications": [
        "All 14 article bytes at d445 equal fa83; the code-only follow-up is not another linguistic or visual review.",
        "The initial and revised packet raw-input inventories contain71 and80 entries respectively; reviewer-specific smaller checked subsets are not relabeled complete inventory reads.",
        "The two learner examples of 亮察 remain metalinguistic recognition; the added construction is attributed under 了察 and is not independent transfer or contemporary-frequency evidence.",
        "Default Windows Git archive changed manifest newline bytes; process-only core.autocrlf=false produced exact committed bytes. The failed original packet attempt and its diagnosis remain retained.",
        "The code packet's first build stopped before output creation on unchanged validate.py's CRLF checkout/LF Git mismatch. Both hashes and the exact tested copy are retained, with normalized equality rather than byte identity.",
    ],
    "limits": [
        "CLEAN is bounded to assigned facets and inspected scope, not exhaustive linguistic or native-speaker certification.",
        "reading_options and lint both return1. One conservative analytical い HIT remains with no sampled PROBLEM. Lint retains13errors/20warnings versus3/20 at the exact base;10 added legacy phonetic disagreements are allowed by the current sourced format. Raw diagnostics are preserved, not relabeled green.",
        "Metadata scan exit0 still contains17 whole-run and10 substring signals; canonical citation placement and context families have explicit dispositions, not a blanket semantic clearance.",
        "Finite modeled/native draws and complete-stack availability do not guarantee arbitrary future/damaged pools. Extracted JVM witnesses use disclosed stand-ins and do not replay Room/Compose.",
        "Native, port and render reports retain their actual dirty-HEAD or missing-HEAD fields. Input binding to signed snapshots is not a claim that those runs happened at that commit.",
        "No installed Android, physical-phone, rare-font, touch or assistive-technology certification. Android#147 follows final N1 coverage.",
        "Exact public signatures, CI, immutable ZIP and anonymous indexed-package verification remain separate pending publication gates.",
    ],
    "runtimePublished": False, "overallN1TaskComplete": False,
}
target = F / "b203-acceptance.json"
assert not target.exists()
target.write_bytes((json.dumps(record, ensure_ascii=False, indent=2) + "\n").encode())
print(json.dumps({"snapshot": FINAL, "responseCounts": counts, "usageCounts": usage,
                  "articles": len(verdicts), "actionableOpenFindings": 0,
                  "runtimePublished": False}))
