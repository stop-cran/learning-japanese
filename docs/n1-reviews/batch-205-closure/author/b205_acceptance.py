"""Reconcile the six preserved review segments against exact delivery evidence."""
import hashlib
import json
import subprocess
from pathlib import Path

F = Path(__file__).parent
SNAPSHOT = "87919d6d087083f727bf01fd30513ef7aa9c5110"
INITIAL = "1319c8e35ea327d6c9742c0a6ca7d9d3b1a875b1"
sha = lambda raw: hashlib.sha256(raw).hexdigest()
encode = lambda value: (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
blob = lambda name: subprocess.check_output(["git", "show", SNAPSHOT + ":" + name])
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == SNAPSHOT
checks = json.loads(blob("docs/n1-sources/batch-205-review-checks.json"))
prior_reconciliation = json.loads(blob("docs/n1-sources/batch-205-review-reconciliation.json"))
expected_models = {
    "correctness": "gpt-6.2-sol",
    "consistency": "claude-opus-5.5",
    "comprehensibility": "gemini-4-neon",
}
receipts, counts, usage_counts, identities, execution = {}, {}, {}, {}, []
records = {}
for stage, directory, expected_snapshot in (
    ("initial", "b205-review-runs", INITIAL),
    ("confirmation", "b205-confirmation-runs", SNAPSHOT),
):
    for facet, model in expected_models.items():
        path, = (F / directory).glob(facet + "-*-receipt.json")
        raw = path.read_bytes()
        record = json.loads(raw)
        assert record["snapshot"] == expected_snapshot
        assert set(record["observedResponseModels"]) == {model}
        supplements = []
        for candidate in (F / directory).glob(facet + "-supplement-*.json"):
            value = json.loads(candidate.read_bytes())
            if value["originalReceiptSha256"] == sha(raw):
                supplements.append((candidate, value))
        (supplement_path, supplement), = supplements
        assert set(supplement["usageModels"]) == {model}
        assert not supplement["remainingRequiredCommonGaps"]
        if stage == "confirmation":
            assert record["maxCallsPerResponse"] == 1
            assert record["overlappingCalls"] == record["batchedToolRequests"] == []
        elif facet == "consistency":
            assert record["maxCallsPerResponse"] == 2 and len(record["overlappingCalls"]) == 3
        else:
            assert record["maxCallsPerResponse"] == 1 and not record["overlappingCalls"]
        for number, item in enumerate(record["reports"], 1):
            report = path.parent / f"{facet}-report-{number}.md"
            assert sha(report.read_bytes()) == item["sha256"]
        intervals = supplement["activeTurnIntervals"]
        assert intervals
        interval = {
            "facet": facet, "stage": stage,
            "firstTurn": min(item["start"] for item in intervals),
            "lastTurn": max(item["end"] for item in intervals),
            "maxCallsPerResponse": record["maxCallsPerResponse"],
            "overlappingCalls": len(record["overlappingCalls"]),
        }
        if execution:
            assert execution[-1]["lastTurn"] <= interval["firstTurn"]
        execution.append(interval)
        chosen = {
            "path": path.relative_to(F).as_posix(), "sha256": sha(raw),
            "supplement": supplement_path.relative_to(F).as_posix(),
            "supplementSha256": sha(supplement_path.read_bytes()),
            "deliverySupplements": [],
        }
        if facet == "comprehensibility":
            image_path, = path.parent.glob(facet + "-image-delivery-*.json")
            images = json.loads(image_path.read_bytes())
            expected_images = 21 if stage == "initial" else 18
            assert images["receiptSha256"] == sha(raw)
            assert images["imageRequestsAudited"] == images["matchingImageBinaryRecords"] == expected_images
            if stage == "confirmation":
                assert {row["source"] for row in images["images"]} == {
                    row["file"] for row in checks["renders"]["actuallyViewedByAuthor"]
                }
            chosen["deliverySupplements"].append({
                "path": image_path.relative_to(F).as_posix(),
                "sha256": sha(image_path.read_bytes()),
            })
        receipts.setdefault(facet, {})[stage] = chosen
        counts.setdefault(facet, {})[stage] = record["observedResponseModels"][model]
        usage_counts.setdefault(facet, {})[stage] = supplement["usageModels"][model]
        identities.setdefault(facet, {})[stage] = {
            "requested": record["requestedModel"], "selectedAtSessionStart": record["selectedModel"],
            "responseAndUsage": model,
            "explicitDispatchModel": supplement["explicitDispatchModel"],
            "scope": supplement["dispatchLimit"],
        }
        records[(facet, stage)] = record

findings = [
    {"id": "C1", "disposition": "resolved",
     "evidence": "嘉 now distinguishes verified lexical 嘉/佳 alternatives from free substitution; 嘉納 has no 佳納 in its cited family. Original correctness reviewer confirmed at 87919d6d."},
    {"id": "C2", "disposition": "resolved",
     "evidence": "喬/喬木 teach recognition, recommend current 高木, and use recognition-in-text examples. Correctness and comprehensibility confirmations found no regression."},
    {"id": "C3", "disposition": "resolved",
     "evidence": "喬い/たかい is a verified reference spelling with explicit たか plus written い; it is not newly selected."},
    {"id": "C4", "disposition": "resolved",
     "withdrawnPremise": "The original written-example-only objection is withdrawn under the existing issue60 body route, not a new waiver.",
     "evidence": "啄/つつ.く and 嘉/よい now have attributed character-level meanings and bounded lack-of-verified-written-example explanations. No invented 啄く/嘉い or metadata deletion. Original correctness reviewer confirmed the substantive qualification gap resolved."},
    {"id": "S1", "disposition": "resolved",
     "evidence": "啄木 limits whole-word allocation to きつつき and separately names regular たくぼくちょう, citing1415740. This source observation was shared with correctness's initial optional/support discussion, not a unique finding merely because its label differed."},
    {"id": "S2", "disposition": "resolved",
     "evidence": "圭角 cites1206110 sense3 and makes clear that the linked角 article teaches physical corners/edges."},
    {"id": "H1", "disposition": "resolved",
     "evidence": "圭 identifies 字通 (じつう) as a Japanese character dictionary, with no dangling separate-entry reference. Original reviewer confirmed both text and revised browser renders."},
    {"id": "S-O2", "disposition": "resolved",
     "withdrawnPremise": "The original small-tree dismissal and reverse-only exposure description were corrected by their author.",
     "evidence": "Named botanical evidence supports the conservative 喬木/杏 category-member guard. The exact source-bound witness reproduced838 violations before it and0 after it; the direct ledger entry matches. No synonymy or Type claim."},
]
optional = prior_reconciliation["optionalDispositions"]
for item in optional:
    if item["id"] == "H-O3":
        item["disposition"] = "resolved"
        item["decision"] = "The dictionary-backed Japanese-lute gloss was confirmed in the corrected 啄木 article and both viewport captures."
optional.append({
    "id": "H-O4", "disposition": "optional",
    "decision": "No further frozen-article edit solely to gloss the Latin-script dictionary name Nikkoku. The original reviewer judged it nonblocking and the production guidance clear. Preserve the suggestion rather than forcing another content round.",
})
changed = {row["article"] for row in checks["articles"] if row["changedSinceInitialReview"]}
assert len(changed) == 7 and len(checks["articles"]) == 17
article_verdicts = [{
    "article": row["article"], "runtimeSha256": row["runtimeSha256"],
    "correctness": "CLEAN", "consistencyAndQuizSafety": "CLEAN",
    "comprehensibility": "CLEAN", "scopedCoverage": "CLEAN",
    "reviewBasis": "initial and bounded confirmation" if row["article"] in changed else
                   "initial review, current blob verified unchanged; not a new read",
    "scope": "Changed passages and their new-card interactions only." if row["article"] in
             {"kanji/快.md", "kanji/木.md", "kanji/納.md", "kanji/角.md"} else
             "Complete new article within each assigned facet and its disclosed evidence limits.",
} for row in checks["articles"]]
kei = blob("kanji/圭.md").decode("utf-8").splitlines()
assert kei[45].startswith("Metadata:") and kei[33].startswith("KANJIDIC2, the source used here")
errata = {
    "snapshot": SNAPSHOT, "article": "kanji/圭.md",
    "articleGitSha256": sha(blob("kanji/圭.md")),
    "confirmationReports": [row["sha256"] for row in records[("comprehensibility", "confirmation")]["reports"]],
    "correction": "The confirmation's Metadata locator says line43; the quoted Metadata is at line46 in the reviewed Git object. The revised no-kun explanation is at line34. H1's main sentence remains at line23.",
    "sourceLines": {"23": kei[22], "34": kei[33], "46": kei[45]},
    "scope": "Writer's mechanically verified citation annotation only. Preserve both original confirmation reports unchanged; no new reviewer endorsement or learner-text change is claimed.",
}
record = {
    "schemaVersion": 1, "batch": "205", "snapshot": SNAPSHOT, "initialSnapshot": INITIAL,
    "baseCommit": checks["canonicalAudit"]["baseCommit"],
    "contentVersion": checks["contentVersion"], "manifestSha256": checks["manifestSha256"],
    "reviewsAccepted": list(expected_models), "actionableOpenFindings": [],
    "pendingReportClarifications": [], "receipts": receipts,
    "responseCounts": counts, "usageCounts": usage_counts, "launchAndActualModels": identities,
    "execution": execution, "articleVerdicts": article_verdicts,
    "findings": findings, "optionalDispositions": optional,
    "citationErrata": errata,
    "verdictScopes": {
        "correctness": "Initially all17 bodies, all130 complete families,53/125 comparison bodies and named publisher checks; no images. Confirmation read all7 changed bodies,15 complete relevant families and2 peer bodies, with fresh limited botanical/bibliographic checks and explicit carried sources.",
        "consistency": "Initially all17 bodies, targeted families/comparisons and native sources, plus a qualified Python projection; no images. Confirmation covered all7 changed bodies,15 families,2 peers, ledger/package/runtime records and all6 bounded serial-reinspection excerpts. RED/GREEN evidence was partial/carried, not rerun by the reviewer.",
        "comprehensibility": "Initially all17 bodies and21/49 browser images;28 images unseen. Confirmation read all7 revised bodies and the exact diff, and all18 revised desktop/mobile/table-edge images have matching binary-delivery records. Source/correctness/quiz-engine checks remain unassigned.",
    },
    "processDisposition": "All six reviewer-process intervals are disjoint. The initial consistency run had three overlapping view-call pairs and falsely claimed strict serialization; its complete report and correction remain. The same reviewer reinspected four immutable source excerpts and two retained historical tool outputs serially. All three confirmation runs have maximum one direct call per response, no overlaps or batched requests, and complete required deliveries. This does not retroactively make the original run compliant.",
    "documentScoring": {
        "initialRecord": "batch-205-author-scorecard.json",
        "correctiveRecord": "batch-205-review-scorecard.json",
        "targetMet": False,
        "disposition": "Preserve genuine round-zero scores, two rejected formatting trials and the permitted no-gain stop.13 new cards remain4.45/min3, chiefly prose comparisons; four retained scopes4.55. Required factual repairs are not a fabricated numeric improvement or another optional formatting trial.",
    },
    "limits": [
        "CLEAN is a bounded facet verdict, not exhaustive linguistic or corpus certification. The ten unchanged shared bodies were not freshly reread in confirmation.",
        "Publisher observations, source copies, partial comparison coverage and native reports retain each reviewer's fresh/carried/unread boundaries.",
        "Native witnesses are finite and source-bound; no Type grading, importer, arbitrary-pool, native Android, phone, font, accessibility or native-speaker certification.",
        "哉/か and 叶/かの are absent from frozen metadata; their observed shipped-pool safety relies on pool composition, not a new protected metadata key.",
        "The original Type observation for 啄木 was not executed and remains an optional hypothesis, not a demonstrated runtime defect or an acceptance claim.",
        "Legacy lint remains six errors/15 warnings under obsolete field/prefix assumptions. The canonical validator and exact current-ledger audit passed; the original audit failure and CRLF log-parser diagnostic remain preserved.",
        "The original below-target document-scoring result is not relabeled a pass.",
        "Local Git-archive/package checks are not yet GitHub publication evidence. Accepted source delivery remains1049/1228 with179 absent until exact public receipts verify the batch.",
        "The overall N1 mission, deferred source rows, historical reconciliation and separate Android font issue147 remain open.",
    ],
}
target = F / "b205-acceptance.json"
assert not target.exists(), target
target.write_bytes(encode(record))
print(json.dumps({
    "snapshot": SNAPSHOT, "facets": record["reviewsAccepted"], "articles": len(article_verdicts),
    "changedConfirmed": len(changed), "responseCounts": counts, "usageCounts": usage_counts,
    "actionableOpenFindings": [], "allConfirmationCallsSerial": True,
    "initialConsistencyExceptionPreserved": True,
    "currentImagesWithBinaryDelivery": 18, "sha256": sha(target.read_bytes()),
}))
