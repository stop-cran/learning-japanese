"""Persist the writer's adjudication only with all original and confirmation receipts."""
import hashlib
import json
import subprocess
from pathlib import Path

F = Path(__file__).parent
sha = lambda data: hashlib.sha256(data).hexdigest()
initial = "a889f372d60b56792c7d8e768c6448e7d799aaf5"
final = "f5fc27a3df6fbe6d2e01dc3f61560ee24e47c8b7"
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == final
assert not subprocess.check_output(["git", "status", "--porcelain"]).strip()
facets = {
    "correctness": ("claude-opus-5.5", "correctness-3277d8bebb69-receipt.json", 29, 39),
    "consistency": ("gpt-6.2-sol", "consistency-2b56939ee49a-receipt.json", 80, 62),
    "comprehensibility": ("gemini-4-neon", "comprehensibility-0faef71555d6-receipt.json", 89, 32),
}
receipts, counts = {}, {}
for facet, (model, original_name, original_count, confirmation_count) in facets.items():
    original_path = F / "b199-review-runs" / original_name
    confirmation_path, = (F / "b199-confirmation-runs").glob(facet + "-*-receipt.json")
    receipts[facet], counts[facet] = {}, {}
    for stage, path, snapshot, count in (
        ("initial", original_path, initial, original_count),
        ("confirmation", confirmation_path, final, confirmation_count),
    ):
        record = json.loads(path.read_bytes())
        assert record["snapshot"] == snapshot and record["facet"] == facet
        assert record["requestedModel"] == record["selectedModel"] == model
        assert record["observedResponseModels"] == {model: count}
        assert not record["commonMissing"]
        if (facet, stage) == ("correctness", "initial"):
            assert record["maxCallsPerResponse"] == 2
            assert record["overlappingCalls"] == ["toolu_015YhN8RQS3ZXYkmsVaP38a5"]
        else:
            assert record["maxCallsPerResponse"] == 1 and not record["overlappingCalls"]
        for number, report in enumerate(record["reports"], 1):
            report_path = path.parent / f"{facet}-report-{number}.md"
            assert sha(report_path.read_bytes()) == report["sha256"]
        receipts[facet][stage] = {
            "path": path.relative_to(F).as_posix(), "sha256": sha(path.read_bytes())}
        counts[facet][stage] = count
recheck = json.loads((F / "b199-correctness-execution-recheck.json").read_bytes())
assert recheck["maxCallsPerRecheckResponse"] == 1
assert not recheck["recheckOverlappingCalls"] and not recheck["sharedSampleMissingAfterExcludingOverlappedCalls"]
record = {
    "schemaVersion": 1, "batch": 199, "initialSnapshot": initial, "snapshot": final,
    "baseCommit": "8be6fc0e22dc1a0eea45ad2467f9b73316adb79b",
    "contentVersion": "863bba5d5ea68add",
    "reviewsAccepted": list(facets), "receipts": receipts, "responseCounts": counts,
    "actionableOpenFindings": [], "pendingReportClarifications": [],
    "verdicts": {
        "correctness": {"assignedFacet": "CLEAN", "scopedCoverage": "CLEAN",
                        "scope": "Original complete 25 new and 13 retained sample plus all seven corrected bodies, actual source confirmation of the original consequential external claims, and original source/whole-body limits."},
        "consistency": {"assignedFacet": "CLEAN", "scopedCoverage": "CLEAN",
                        "scope": "Assigned B199 sample and bounded selector/source/accounting evidence, including all fifteen new-target modeled label sets and all ten new kanji choice sets; not every old-corpus sense or arbitrary pool."},
        "comprehensibility": {"assignedFacet": "CLEAN", "scopedCoverage": "CLEAN",
                             "scope": "Original article sample, seven corrected bodies and all nineteen fresh images; unchanged bodies retain their original visual coverage limits."},
    },
    "findings": [
        {"id": "exhibition-label", "reports": ["consistency F1"], "severity": "moderate",
         "disposition": "resolved", "evidence": "Direct 陳列–展覧会 guard; full families1432210/1440660; three four-card before/after witnesses; no new modeled or sampled labels in the actual one-edge delta."},
        {"id": "shin-companion-note", "reports": ["correctness F2", "consistency F2", "comprehensibility F2"],
         "severity": "minor", "disposition": "resolved", "evidence": "審 names and links both 判 in 審判 and 陪 in 陪審."},
        {"id": "ki-companion-note", "reports": ["correctness F3", "comprehensibility F3"],
         "severity": "minor", "disposition": "resolved", "evidence": "器 includes 陶 from 陶器 in its companion-kanji inventory."},
        {"id": "mi-prefix-allocation", "reports": ["correctness F4", "comprehensibility F1", "consistency optional"],
         "severity": "minor", "disposition": "resolved", "evidence": "御's reading row allocates 御=み and 霊=たま in 御霊; legacy curation is unchanged."},
        {"id": "miyabi-grammar", "reports": ["consistency F3"], "severity": "minor",
         "disposition": "resolved", "evidence": "雅 explicitly allows independent noun/な-adjective uses from full family2056470 while preserving recognition-only selection."},
        {"id": "sueki-spelling-order", "reports": ["correctness F1"],
         "disposition": "withdrawn", "evidence": "Actual Seisenban/Heibonsha evidence and the absence of a frequency claim refute the defect classification. JMdict order is not frequency evidence. The neutral rewrite is optional, not proof of an original error."},
        {"id": "rei-recognition-clarity", "reports": ["correctness O1"],
         "disposition": "resolved", "originalClassification": "optional",
         "evidence": "Add the source-backed mountain-demon/archaic qualifications and distinguish standalone readings from current compound リョウ."},
        {"id": "remaining-polish", "disposition": "optional",
         "reports": ["correctness O2-O4", "comprehensibility optional 1-4"],
         "evidence": "Unchanged suggestions concern reading-row links, a 花 rendaku note, 陳 terminology/header signposting, 陶's component gloss and inherited 審 filler; none is a remaining actionable defect."},
    ],
    "executionDeviation": {
        "status": "original deviation preserved; affected reads serially rechecked",
        "source": "b199-correctness-execution-recheck.json",
        "sourceSha256": sha((F / "b199-correctness-execution-recheck.json").read_bytes()),
        "originalFirstReportResponses": 25, "serialRecheckResponses": 4,
        "limits": "The original two-view overlap is not erased, called compliant or treated as a fresh blind review. The other initial reviews and all confirmations are serial; closure separately checks cross-reviewer tool intervals.",
    },
    "coverageClarifications": [
        "The comprehension confirmation's shorthand 'ten retained kanji without desktop/mobile captures' means not visually inspected by that reviewer. Those images exist in the original 76-image set; its original report explicitly lists them as uninspected. No additional image-read coverage is inferred.",
        "Correctness source confirmation used six complete headed dictionary inspections, one whole character page and targeted excerpts for nine others, not nineteen whole pages or fresh retrieval. Three images were viewed; two other variants were checked by accompanying text only.",
        "The corrected source ledger's draft pending-proof sentence is replaced at closure by links to the completed bounded evidence; the signed draft and packet retain the original wording.",
    ],
    "limits": [
        "CLEAN means no actionable defect established in the inspected scope, not exhaustive correctness.",
        "Raw reading_options, legacy lint, strict metadata assertion and whole-file 審 readability remain red with specific preserved reconciliations; they are not reported as passing commands.",
        "No arbitrary-pool/full-corpus, native Android/phone/native-font/touch, native-speaker or future publication certification.",
        "Source and receipt hashes establish byte consistency and delivered extents, not comprehension. Full proprietary source entries are not archived.",
    ],
    "runtimePublished": False,
}
out = F / "b199-acceptance.json"
assert not out.exists()
out.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"snapshot": final, "acceptedFacets": list(facets),
                  "responseCounts": counts, "actionableOpenFindings": 0,
                  "runtimePublished": False}, ensure_ascii=False))
