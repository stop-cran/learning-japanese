"""Verify exact shell-delivered confirmation ranges; preserve earlier receipts."""
from pathlib import Path
import hashlib
import json
import re
import sys

F = Path(__file__).parent
sha = lambda raw: hashlib.sha256(raw).hexdigest()
receipt_path = F / sys.argv[1]
assert receipt_path.resolve().is_relative_to(F.resolve())
receipt = json.loads(receipt_path.read_bytes())
assert receipt["snapshot"] == "fa83f731a870bb959707f7cd64e4b54c7b8a69bf"
offset = receipt["initialEventPrefixBytes"]
all_events = (F.parent.parent / receipt["sessionId"] / "events.jsonl").read_bytes()
assert sha(all_events[:offset]) == receipt["initialEventPrefixSha256"]
raw = all_events[offset:offset + receipt["eventBytes"]]
assert sha(raw) == receipt["eventSha256"]
events = [json.loads(line) for line in raw.splitlines()]
finishes = {e["data"]["toolCallId"]: e["data"]
            for e in events if e["type"] == "tool.execution_complete"}
deliveries, remaining = [], {}
for label, directory, gaps in (
    ("sources", "b203-packet-fa83f731a870", receipt["commonMissing"]),
    ("supplement", "b203-confirmation-fa83f731a870", receipt["confirmationMissing"]),
):
    folder = F / directory
    inventory = json.loads((folder / "inventory.json").read_bytes())
    for name, missing in gaps.items():
        payload = (folder / name).read_bytes()
        assert sha(payload) == inventory[name]["sha256"]
        wanted = payload.decode("utf-8").splitlines()
        unverified = set(missing)
        for event in events:
            if event["type"] != "tool.execution_start":
                continue
            data = event["data"]
            if data["toolName"] != "powershell":
                continue
            command = data["arguments"]["command"]
            identified = (str(folder) in command
                          or str(F) in command and directory in command and "Join-Path" in command)
            if not identified or name not in command:
                continue
            finish = finishes[data["toolCallId"]]
            if not finish["success"]:
                continue
            output = finish["result"]["content"]
            lines = output.splitlines()
            ranges = {(1, len(wanted))}
            ranges.update((int(first) + 1, int(last) + 1)
                          for first, last in re.findall(r"\[\s*(\d+)\.\.(\d+)\s*\]", command))
            for first, last in sorted(ranges):
                if not 1 <= first <= last <= len(wanted):
                    continue
                block = wanted[first - 1:last]
                positions = [i for i in range(len(lines) - len(block) + 1)
                             if lines[i:i + len(block)] == block]
                if len(positions) != 1:
                    continue
                covered = set(range(first, last + 1))
                if not covered.intersection(unverified):
                    continue
                unverified.difference_update(covered)
                exits = re.findall(r"completed with exit code (-?\d+)", output)
                deliveries.append({
                    "source": label + "/" + name, "sourceSha256": sha(payload),
                    "toolCallId": data["toolCallId"], "tool": data["toolName"],
                    "sourceFirstLine": first, "sourceLastLine": last,
                    "outputFirstLine": positions[0] + 1, "matchedLines": len(block),
                    "outputSha256": sha(output.encode("utf-8")),
                    "shellExitCode": int(exits[-1]) if exits else None,
                    "method": "The source range occurs exactly once, line-for-line, in the returned output. The command identifies the packet/file and, for partial delivery, an explicit zero-based inclusive PowerShell slice.",
                })
        if unverified:
            remaining[label + "/" + name] = sorted(unverified)

record = {
    "schemaVersion": 1, "snapshot": receipt["snapshot"], "facet": receipt["facet"],
    "originalReceipt": receipt_path.relative_to(F).as_posix(),
    "originalReceiptSha256": sha(receipt_path.read_bytes()),
    "precedingEventBytes": offset, "precedingEventSha256": receipt["initialEventPrefixSha256"],
    "eventSegmentBytes": len(raw), "eventSegmentSha256": sha(raw),
    "deliveries": deliveries, "remainingRequiredDeliveryGaps": remaining,
    "limits": [
        "Earlier view-only and whole-file-only receipts remain unchanged.",
        "Only literal returned text is credited; successful hashing or opening a file is not a read.",
        "A returned block does not prove comprehension or that every command in its shell invocation succeeded.",
        "No image-pixel exposure, linguistic acceptance or unobserved backend identity is inferred.",
    ],
}
encoded = (json.dumps(record, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
target = receipt_path.parent / (
    receipt["facet"] + "-shell-ranges-" + sha(raw)[:12] + "-" + sha(encoded)[:12] + ".json")
if target.exists():
    assert target.read_bytes() == encoded
else:
    target.write_bytes(encoded)
print(json.dumps({
    "deliveries": len(deliveries),
    "remainingRequiredDeliveryGaps": {key: len(value) for key, value in remaining.items()},
    "receipt": target.name, "sha256": sha(encoded),
}))
