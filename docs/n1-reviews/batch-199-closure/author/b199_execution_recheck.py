"""Preserve the initial call overlap and verify its bounded serial recheck."""
import hashlib
import json
from pathlib import Path

F = Path(__file__).parent
digest = lambda data: hashlib.sha256(data).hexdigest()
load = lambda path: json.loads(path.read_bytes())
original_path = F / "b199-review-runs" / "correctness-ba6deb3ee31a-receipt.json"
original = load(original_path)
assert original["snapshot"] == "a889f372d60b56792c7d8e768c6448e7d799aaf5"
assert original["maxCallsPerResponse"] == 2 and len(original["overlappingCalls"]) == 1
raw = (F.parent.parent / original["sessionId"] / "events.jsonl").read_bytes()
offset = original["eventBytes"]
assert digest(raw[:offset]) == original["eventSha256"]
initial = [json.loads(line) for line in raw[:offset].splitlines() if line.strip()]
events = [json.loads(line) for line in raw[offset:].splitlines() if line.strip()]
starts = {e["data"]["toolCallId"]: e for e in events if e["type"] == "tool.execution_start"}
ends = {e["data"]["toolCallId"]: e for e in events if e["type"] == "tool.execution_complete"}
assert set(starts) == set(ends) and all(e["data"]["success"] for e in ends.values())
messages = [e for e in events if e["type"] == "assistant.message"]
models = {e["data"].get("model") for e in messages}
assert models == {"claude-opus-5.5"}
assert max(len(e["data"].get("toolRequests", [])) for e in messages) == 1
intervals = sorted((e["timestamp"], ends[k]["timestamp"]) for k, e in starts.items())
assert all(a <= b for a, b in intervals)
assert all(intervals[i][1] <= intervals[i + 1][0] for i in range(len(intervals) - 1))
packet = F / "b199-packet-a889f372d60b"
inventory = load(packet / "inventory.json")
readings = []
for key, event in starts.items():
    data = event["data"]
    if data["toolName"] != "view":
        continue
    path = Path(data["arguments"]["path"])
    assert path.parent == packet
    assert path.name in {"quiz-readingDispositions-01.txt", "common-04.txt"}
    content = path.read_bytes()
    assert digest(content) == inventory[path.name]["sha256"]
    expected = content.decode("utf-8-sig").splitlines()
    actual = ends[key]["data"]["result"]["content"].splitlines()
    assert len(actual) >= len(expected)
    assert all(value in (wanted, f"L{i}:{wanted}")
               for i, (value, wanted) in enumerate(zip(actual, expected), 1))
    readings.append({"file": path.name, "toolCallId": key,
                     "sha256": digest(content), "deliveredLines": len(expected)})
assert {row["file"] for row in readings} == {"quiz-readingDispositions-01.txt", "common-04.txt"}
assert len(readings) == 2
overlapped_calls = {
    call["toolCallId"]
    for event in initial if event["type"] == "assistant.message"
    and len(event["data"].get("toolRequests", [])) > 1
    for call in event["data"]["toolRequests"]
}
assert len(overlapped_calls) == 2
coverage = {}
for view in original["views"]:
    if view["toolCallId"] not in overlapped_calls and not view.get("image"):
        coverage.setdefault(view["source"], set()).update(
            range(view["first"], view["first"] + view["matched"]))
missing = {}
for name, record in inventory.items():
    if name != "snapshot.txt" and not name.startswith(("common-", "reused-", "changed-")):
        continue
    absent = set(range(1, record["lines"] + 1)) - coverage.get("sources/" + name, set())
    if absent:
        missing[name] = sorted(absent)
assert not missing
receipt = {
    "snapshot": original["snapshot"], "sessionId": original["sessionId"],
    "initialReceipt": original_path.name, "initialReceiptSha256": digest(original_path.read_bytes()),
    "initialEventPrefixBytes": offset, "initialEventPrefixSha256": original["eventSha256"],
    "eventEndBytes": len(raw), "eventEndSha256": digest(raw),
    "recheckSuffixSha256": digest(raw[offset:]), "responseModels": sorted(models),
    "recheckResponses": len(messages), "maxCallsPerRecheckResponse": 1,
    "recheckOverlappingCalls": [], "serialRecheckedFiles": readings,
    "originalOverlapCallIds": sorted(overlapped_calls),
    "sharedSampleMissingAfterExcludingOverlappedCalls": missing,
    "limits": "The original one-response/two-view overlap remains a protocol deviation. "
              "The overlapping common-04 view was a repeat; all shared article/diff reads "
              "were also delivered serially. This bounded same-reviewer recheck is not a "
              "fresh blind review and does not erase the original deviation or prove comprehension.",
}
out = F / "b199-correctness-execution-recheck.json"
encoded = (json.dumps(receipt, ensure_ascii=False, indent=2) + "\n").encode()
if out.exists():
    assert out.read_bytes() == encoded
else:
    out.write_bytes(encoded)
print(json.dumps({"receipt": out.name, "sha256": digest(encoded),
                  "serialRecheckedFiles": len(readings),
                  "sharedSampleMissingWithoutOverlap": len(missing),
                  "originalOverlapPreserved": True}))
