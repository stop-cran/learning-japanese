"""Preserve the newly observed correctness-confirmation pacing exception."""
import hashlib
import json
from datetime import datetime
from pathlib import Path

F = Path(__file__).parent
receipt_path = F / "b204-confirmation-runs" / "correctness-012d2520dee6-receipt.json"
raw = receipt_path.read_bytes()
receipt = json.loads(raw)
supplement_path = receipt_path.parent / "correctness-supplement-012d2520dee6-e6fc259ef9b3.json"
supplement = json.loads(supplement_path.read_bytes())
sha = lambda data: hashlib.sha256(data).hexdigest()
assert supplement["originalReceiptSha256"] == sha(raw)
assert receipt["maxCallsPerResponse"] == 4 and len(receipt["overlappingCalls"]) == 3
sources = {row["toolCallId"]: row["source"] for row in receipt["views"]}
pairs = []
for index, first in enumerate(receipt["timings"]):
    for second in receipt["timings"][index + 1:]:
        start = max(datetime.fromisoformat(first["start"]), datetime.fromisoformat(second["start"]))
        end = min(datetime.fromisoformat(first["end"]), datetime.fromisoformat(second["end"]))
        if start < end:
            pairs.append({
                "first": first["id"], "second": second["id"],
                "firstSource": sources.get(first["id"], first["tool"]),
                "secondSource": sources.get(second["id"], second["tool"]),
                "overlapStart": start.isoformat(), "overlapEnd": end.isoformat(),
            })
record = {
    "snapshot": receipt["snapshot"], "sessionId": receipt["sessionId"],
    "receipt": receipt_path.relative_to(F).as_posix(), "receiptSha256": sha(raw),
    "supplement": supplement_path.relative_to(F).as_posix(),
    "supplementSha256": sha(supplement_path.read_bytes()),
    "observedResponseModels": receipt["observedResponseModels"],
    "observedUsageModels": supplement["usageModels"],
    "maxCallsPerResponse": receipt["maxCallsPerResponse"],
    "overlappingCallCount": len(receipt["overlappingCalls"]), "overlappingPairs": pairs,
    "claim": "The confirmation report says every call in that round was serial.",
    "disposition": "Contradicted by recorded starts/completions. This is a second, separately retained exception; neither original report is overwritten. A bounded correction and completion is pending.",
    "requiredCommonGaps": {key: len(value) for key, value in receipt["commonMissing"].items()},
    "confirmationViewGaps": {key: len(value) for key, value in receipt["confirmationMissing"].items()},
    "coverageNote": "The report explicitly carried the old kanji and retained sample. Its blanket assertion about previously checked comparison claims must be reconciled with the initial UNVERIFIED comparison scope.",
    "limits": "Process and observable-delivery evidence only. No linguistic verdict or cross-reviewer overlap is inferred.",
}
target = F / "b204-correctness-confirmation-process-exception.json"
assert not target.exists()
target.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps(record, ensure_ascii=False, indent=2))
