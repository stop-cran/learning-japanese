"""Credit three exact shell deliveries missed by the conservative whole-file reader."""
import hashlib
import json
from pathlib import Path

F = Path(__file__).parent
sha = lambda raw: hashlib.sha256(raw).hexdigest()
folder = F / "b203-code-followup-runs"
receipt_path, = folder.glob("*-receipt.json")
supplement_path, = folder.glob("*-supplement-*.json")
receipt = json.loads(receipt_path.read_bytes())
supplement = json.loads(supplement_path.read_bytes())
assert supplement["originalReceiptSha256"] == sha(receipt_path.read_bytes())
packet = F / receipt["packet"]
all_events = (F.parent.parent / receipt["sessionId"] / "events.jsonl").read_bytes()
offset = receipt["initialEventPrefixBytes"]
assert sha(all_events[:offset]) == receipt["initialEventPrefixSha256"]
segment = all_events[offset:offset + receipt["eventBytes"]]
assert sha(segment) == receipt["eventSha256"]
events = [json.loads(line) for line in segment.splitlines()]
starts = {e["data"]["toolCallId"]: e for e in events if e["type"] == "tool.execution_start"}
finishes = {e["data"]["toolCallId"]: e for e in events if e["type"] == "tool.execution_complete"}
cases = {
    "delimiter-tests-01.txt": ("call_uYMxwfDVeCiWoVxNU22HPuz6", 1),
    "original-findings-01.txt": ("call_1vdlvTmZC5P7PmuW7Lzlf9Os", 1),
    "checks/results.json": ("call_OysOmklvpx7vKdduZmEbxSxD", 0),
}
assert set(cases) == set(supplement["remainingRequiredCommonGaps"])
deliveries = []
for name, (call_id, trailing_blanks) in cases.items():
    raw = (packet / name).read_bytes()
    wanted = raw.decode("utf-8").splitlines()
    command = starts[call_id]["data"]["arguments"]["command"]
    assert str(packet) in command and name.replace("/", "\\") in command
    result = finishes[call_id]["data"]
    assert result["success"]
    output = result["result"]["content"]
    lines = output.splitlines()
    if trailing_blanks:
        assert wanted[-trailing_blanks:] == [""] * trailing_blanks
        wanted = wanted[:-trailing_blanks]
    positions = [i for i in range(len(lines) - len(wanted) + 1)
                 if lines[i:i + len(wanted)] == wanted]
    assert len(positions) == 1, name
    first = positions[0]
    if trailing_blanks:
        assert lines[first + len(wanted)].startswith("<shellId:")
    deliveries.append({
        "source": name, "sourceSha256": sha(raw), "toolCallId": call_id,
        "outputSha256": sha(output.encode("utf-8")),
        "outputFirstLine": first + 1, "matchedSourceFirstLine": 1,
        "matchedSourceLastLine": len(wanted), "unobservableTerminalBlankLines": trailing_blanks,
        "fullSourceLineCoverage": trailing_blanks == 0,
    })
record = {
    "snapshot": receipt["snapshot"], "sessionId": receipt["sessionId"],
    "receiptSha256": sha(receipt_path.read_bytes()),
    "supplementSha256": sha(supplement_path.read_bytes()),
    "eventSegmentSha256": sha(segment), "deliveries": deliveries,
    "remainingSubstantiveDeliveryGaps": {},
    "method": "Each literal returned sequence matches once in an explicitly named successful shell read. Windows separators identify checks/results.json. The two other files have all substantive lines returned, but their final blank line is trimmed before the shell footer; it is not claimed delivered.",
    "limits": "Additive receipt only. Original view and whole-file receipts retain their reported gaps. No fresh reads, comprehension, test execution or backend dispatch identity is inferred.",
}
encoded = (json.dumps(record, ensure_ascii=False, indent=2) + "\n").encode()
target = folder / ("consistency-delivery-" + sha(encoded)[:12] + ".json")
assert not target.exists()
target.write_bytes(encoded)
print(json.dumps({"receipt": str(target), "sha256": sha(encoded),
                  "creditedFiles": len(deliveries), "remainingSubstantiveDeliveryGaps": 0}))
