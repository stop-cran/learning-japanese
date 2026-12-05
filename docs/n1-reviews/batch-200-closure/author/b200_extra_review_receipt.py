"""Bind usage-model metadata and complete shell deliveries without rewriting a view receipt."""
from collections import Counter
from pathlib import Path
import hashlib
import json
import sys

F = Path(__file__).parent
sha = lambda raw: hashlib.sha256(raw).hexdigest()
receipt_path = F / sys.argv[1]
assert receipt_path.resolve().is_relative_to(F.resolve())
receipt = json.loads(receipt_path.read_bytes())
raw = (F.parent.parent / receipt["sessionId"] / "events.jsonl").read_bytes()[:receipt["eventBytes"]]
assert sha(raw) == receipt["eventSha256"]
events = [json.loads(line) for line in raw.splitlines() if line.strip()]
finishes = {e["data"]["toolCallId"]: e for e in events if e["type"] == "tool.execution_complete"}
packet = F / ("b200-packet-" + receipt["snapshot"][:12])
supplemental_reads = []
remaining = dict(receipt["commonMissing"])
for name in receipt["commonMissing"]:
    payload = (packet / name).read_bytes()
    wanted = payload.decode("utf-8").splitlines()
    for event in events:
        if event["type"] != "tool.execution_start":
            continue
        data = event["data"]
        if data["toolName"] != "powershell":
            continue
        command = data["arguments"]["command"]
        direct_path = str(packet) in command
        joined_path = str(F) in command and packet.name in command and "Join-Path" in command
        if not (direct_path or joined_path) or name not in command:
            continue
        finish = finishes[data["toolCallId"]]["data"]
        if not finish["success"]:
            continue
        output = finish["result"]["content"]
        lines = output.splitlines()
        positions = [i for i in range(len(lines) - len(wanted) + 1)
                     if lines[i:i + len(wanted)] == wanted]
        if len(positions) != 1:
            continue
        supplemental_reads.append({
            "source": "sources/" + name, "sourceSha256": sha(payload),
            "tool": data["toolName"], "toolCallId": data["toolCallId"],
            "outputStartLine": positions[0] + 1, "matchedSourceLines": len(wanted),
            "sourceFirstLine": 1, "sourceLastLine": len(wanted),
            "outputSha256": sha(output.encode("utf-8")),
            "pathReference": "literal packet path" if direct_path else "Join-Path with literal root and packet name",
            "method": "The exact complete source line sequence occurs once in the successful shell result, whose command identifies this packet and filename."
        })
        del remaining[name]
        break

usage = [e["data"]["usage"] for e in events if e["type"] == "session.usage_record"]
usage_models = Counter(row.get("model") for row in usage)
billing_models = Counter(
    detail.get("model") for row in usage
    for detail in row.get("copilotUsage", {}).get("tokenDetails", [])
)
response_models = Counter(
    e["data"].get("model") for e in events if e["type"] == "assistant.message"
)
assert dict(response_models) == receipt["observedResponseModels"]
intervals, active = [], {}
for event in events:
    if event["type"] == "assistant.turn_start":
        turn = event["data"]["turnId"]
        assert turn not in active
        active[turn] = event["timestamp"]
    elif event["type"] == "assistant.turn_end":
        turn = event["data"]["turnId"]
        assert turn in active
        intervals.append({"turnId": turn, "start": active.pop(turn), "end": event["timestamp"]})
assert not active
record = {
    "schemaVersion": 2,
    "snapshot": receipt["snapshot"], "facet": receipt["facet"],
    "sessionId": receipt["sessionId"], "originalReceipt": receipt_path.relative_to(F).as_posix(),
    "originalReceiptSha256": sha(receipt_path.read_bytes()),
    "eventPrefixBytes": len(raw), "eventPrefixSha256": sha(raw),
    "selectedModel": receipt["selectedModel"], "responseModels": dict(response_models),
    "usageModels": dict(usage_models), "billingTokenDetailModels": dict(billing_models),
    "explicitDispatchModel": None,
    "dispatchLimit": "No separately named dispatch-model field is available in these event types. Response and usage fields are observed; launch labels alone are not used as family evidence.",
    "supplementalShellReads": supplemental_reads,
    "remainingRequiredCommonGaps": remaining,
    "activeTurnIntervals": intervals,
    "limits": [
        "Original view-only receipt and its missing-range report remain unchanged.",
        "This supplement credits only exact complete source text returned in the identified successful shell calls.",
        "Delivered text and model metadata establish receipt/provenance, not comprehension or independent linguistic correctness.",
        "No private prompts, reasoning blocks, provider request identifiers or permission settings are exported."
    ]
}
encoded = (json.dumps(record, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
target = F / "b200-review-runs" / (
    receipt["facet"] + "-supplement-" + sha(raw)[:12] + "-" + sha(encoded)[:12] + ".json")
if target.exists():
    assert target.read_bytes() == encoded
else:
    target.write_bytes(encoded)
print(json.dumps({
    "facet": receipt["facet"], "responseModels": dict(response_models),
    "usageModels": dict(usage_models), "completeShellReads": len(supplemental_reads),
    "remainingRequiredCommonGaps": remaining, "activeTurns": len(intervals),
    "supplement": target.name, "sha256": sha(encoded)
}, ensure_ascii=False))
