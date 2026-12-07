"""Verify bounded code delivery from actual successful returns, without rereads."""
from pathlib import Path
import hashlib
import json
import re

F = Path(__file__).parent
sha = lambda raw: hashlib.sha256(raw).hexdigest()
load = lambda path: json.loads(path.read_bytes())
receipt_path = F / "b209-review-runs" / "consistency" / "confirmation-final" / "receipt.json"
receipt = load(receipt_path)
log = (F.parent.parent / receipt["sessionId"] / "events.jsonl").read_bytes()
start = receipt["priorEventPrefixBytes"]
segment = log[start:start + receipt["eventBytes"]]
assert sha(segment) == receipt["eventSha256"]
events = [json.loads(line) for line in segment.splitlines() if line.strip()]
starts = {event["data"]["toolCallId"]: event["data"] for event in events
          if event["type"] == "tool.execution_start"}
outputs, failed = {}, []
for event in events:
    if event["type"] != "tool.execution_complete":
        continue
    data = event["data"]
    call = starts[data["toolCallId"]]
    if call["toolName"].rsplit(".", 1)[-1] not in {"powershell", "view"}:
        continue
    content = data.get("result", {}).get("content", "")
    assert isinstance(content, str)
    if not data["success"] or "completed with exit code 1>" in content:
        failed.append({"toolCallId": data["toolCallId"],
                       "outputSha256": sha(content.encode()),
                       "observation": "Failed extraction attempt; no delivery credit."})
        continue
    outputs[data["toolCallId"]] = content.replace("\r\n", "\n")
packet = F / "b209-code-confirmation-a1aa440db479"
inventory = load(packet / "inventory.json")
texts, complete = {}, {}
for name, row in inventory.items():
    raw = (packet / name).read_bytes()
    assert sha(raw) == row["sha256"]
    text = raw.decode().replace("\r\n", "\n").rstrip("\n")
    texts[name] = text
    ids = [key for key, output in outputs.items() if text in output]
    if ids:
        complete[name] = {"sha256": sha(raw), "lines": row["lines"], "toolCallIds": ids}
required_files = (
    "snapshot.txt", "changes-01.txt", "validator-01.txt", "audit-02.txt",
    "audit-tests-02.txt", "native-reference-01.txt", "contract-01.txt",
    "red-01.txt", "green-01.txt", "bindings-01.txt",
)
required_blocks = {}
for label, name, first, last in (
    ("complete reused_changes and required_fields", "audit-01.txt", 84, 166),
    ("unchanged safe_identifier", "audit-01.txt", 179, 181),
    ("manifest alternative target check", "audit-02.txt", 798, 801),
):
    rows = []
    for line in texts[name].splitlines():
        match = re.match(r"L(\d+):", line)
        if match and first <= int(match.group(1)) <= last:
            rows.append(line)
    assert len(rows) == last - first + 1
    numbered = "\n".join(rows).rstrip("\n")
    plain = re.sub(r"(?m)^L\d+:", "", numbered).rstrip("\n")
    ids = [key for key, output in outputs.items() if numbered in output or plain in output]
    required_blocks[label] = {
        "packetFile": name, "sourceLines": [first, last],
        "numberedBlockSha256": sha(numbered.encode()), "plainBlockSha256": sha(plain.encode()),
        "toolCallIds": ids, "normalization": "Exact text, with packet L-number metadata optionally removed.",
    }
missing = [name for name in required_files if name not in complete]
missing += [label for label, row in required_blocks.items() if not row["toolCallIds"]]
report = {
    "snapshot": receipt["snapshot"], "facet": receipt["facet"], "stage": receipt["stage"],
    "receiptSha256": sha(receipt_path.read_bytes()), "sessionId": receipt["sessionId"],
    "completePacketFilesByExactReturnedText": complete,
    "notCompletelyReturned": sorted(set(inventory) - set(complete)),
    "requiredCompleteFiles": required_files, "requiredSourceBlocks": required_blocks,
    "requiredCodeSectionsMissing": missing, "failedCommandAttempts": failed,
    "limits": "Audit of existing successful tool returns, not new reviewer reads or comprehension proof. "
              "The complete actual diff covers every changed test. Other fixture/context and native-report "
              "sections were partial or computationally accessed, not credited as full model-visible reads. "
              "This code-only scope is not a new17-article delivery; the original view-only missing fields remain.",
}
target = receipt_path.parent / "code-delivery.json"
assert not target.exists()
assert not missing, missing
target.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"completeFiles": len(complete), "requiredCodeSectionsMissing": missing,
                  "partialOrNotReturned": report["notCompletelyReturned"],
                  "failedAttempts": len(failed)}))
