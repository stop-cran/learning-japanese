"""Preserve the initial review's observed overlap and unresolved scope without rewriting it."""
import hashlib
import json
from pathlib import Path

F = Path(__file__).parent
sha = lambda raw: hashlib.sha256(raw).hexdigest()
path, = (F / "b204-review-runs").glob("correctness-*-receipt.json")
receipt = json.loads(path.read_bytes())
supplement_path, = (F / "b204-review-runs").glob("correctness-supplement-*.json")
supplement = json.loads(supplement_path.read_bytes())
assert supplement["originalReceiptSha256"] == sha(path.read_bytes())
assert receipt["maxCallsPerResponse"] == 3 and len(receipt["overlappingCalls"]) == 5
assert not supplement["remainingRequiredCommonGaps"]
views = {row["toolCallId"]: row for row in receipt["views"]}
active, pairs = [], []
for row in receipt["timings"]:
    active = [previous for previous in active if previous["end"] > row["start"]]
    for previous in active:
        pairs.append({
            "first": previous["id"], "second": row["id"],
            "firstSource": views.get(previous["id"], {}).get("source"),
            "secondSource": views.get(row["id"], {}).get("source"),
            "overlapStart": row["start"], "overlapEnd": min(previous["end"], row["end"]),
        })
    active.append(row)
record = {
    "snapshot": receipt["snapshot"], "sessionId": receipt["sessionId"],
    "originalReceipt": path.relative_to(F).as_posix(), "originalReceiptSha256": sha(path.read_bytes()),
    "deliverySupplement": supplement_path.relative_to(F).as_posix(),
    "deliverySupplementSha256": sha(supplement_path.read_bytes()),
    "observedResponseModels": receipt["observedResponseModels"],
    "observedUsageModels": supplement["usageModels"],
    "maxCallsPerResponse": receipt["maxCallsPerResponse"],
    "overlappingCallCount": len(receipt["overlappingCalls"]),
    "overlappingPairs": pairs,
    "claim": "The original report says its listed reads were all serial.",
    "disposition": "Contradicted by recorded tool starts/completions. Original reports remain unchanged; explicit correction and bounded serial completion are pending.",
    "requiredTextDelivery": "All shared new/retained texts and diff were returned; the snapshot's view-only gap is closed by the exact complete shell-delivery supplement. This does not establish comprehension.",
    "pendingCoverage": [
        "Mechanical entry points and the report's unread applicable source/comparison material remain unreviewed by this facet.",
        "The original 天佑 alternative premise incorrectly treats 助 as a new partner; 救 is also already present for 匡救. Both exact accepted-base cards are preserved in the separate finding check.",
        "Aggregate scoped coverage cannot be promoted to CLEAN while consequential assigned claims remain explicitly UNVERIFIED."
    ],
    "limits": [
        "This records an initial-review deviation rather than retroactively making its calls serial.",
        "Only one reviewer session was active; cross-reviewer seriality will be checked against all sealed review intervals.",
        "No learner change or publication acceptance is implied."
    ],
}
target = F / "b204-correctness-process-exception.json"
assert not target.exists()
target.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"overlappingPairs": len(pairs), "affectedSources": sorted({
    value for pair in pairs for value in (pair["firstSource"], pair["secondSource"]) if value
}), "receiptSha256": sha(target.read_bytes())}, ensure_ascii=False))
