"""Measure the actual policy text returned in the reviewer's serial shell calls."""
from pathlib import Path
import hashlib
import json

F = Path(__file__).parent
sha = lambda raw: hashlib.sha256(raw).hexdigest()
receipt_file = F / "b210-review-runs" / "correctness" / "policy" / "receipt.json"
receipt = json.loads(receipt_file.read_bytes())
raw = (F.parent.parent / receipt["sessionId"] / "events.jsonl").read_bytes()
assert sha(raw[:receipt["cumulativeEventPrefixBytes"]]) == receipt["cumulativeEventPrefixSha256"]
segment = raw[receipt["priorEventPrefixBytes"]:receipt["cumulativeEventPrefixBytes"]]
events = [json.loads(line) for line in segment.splitlines()]
finished = {e["data"]["toolCallId"]: e for e in events if e["type"] == "tool.execution_complete"}
packet = F / "b210-policy-reconciliation-bb68643ca658"
coverage, calls = {}, []
for event in events:
    if event["type"] != "tool.execution_start":
        continue
    data = event["data"]
    if data["toolName"].rsplit(".", 1)[-1] != "powershell":
        continue
    command = data["arguments"].get("command", "")
    if packet.name not in command:
        continue
    result = finished[data["toolCallId"]]["data"]
    assert result["success"]
    output = result["result"]["content"].replace("\r\n", "\n")
    assert not any(text in output.lower() for text in
                   ("output truncated", "content excluded", "access denied"))
    calls.append({"id": data["toolCallId"], "command": command,
                  "returnedNormalizedSha256": sha(output.encode()), "returnedChars": len(output)})
    for path in packet.iterdir():
        if not path.is_file():
            continue
        text = path.read_text("utf-8-sig").strip()
        if text in output:
            coverage[path.name] = {"call": data["toolCallId"], "extent": "complete file",
                                   "fileSha256": sha(path.read_bytes()), "lines": len(text.splitlines())}
        elif path.name == "policy-comment-7058679348.json":
            body = json.loads(path.read_bytes())["body"].replace("\r\n", "\n").strip()
            if body in output:
                coverage[path.name] = {
                    "call": data["toolCallId"], "extent": "complete decoded body only",
                    "fileSha256": sha(path.read_bytes()), "bodyNormalizedSha256": sha(body.encode()),
                    "lines": len(body.splitlines()),
                    "notCredited": "This shell call did not return the surrounding capture metadata.",
                }
assert len(coverage) == 12 and len(calls) == 5
out = F / "b210-policy-shell-read-receipt.json"
assert not out.exists()
out.write_text(json.dumps({
    "reviewReceiptSha256": sha(receipt_file.read_bytes()),
    "sessionId": receipt["sessionId"], "coverage": coverage, "calls": calls,
    "limits": [
        "Eleven complete files plus one complete decoded policy body, not twelve complete raw files.",
        "Five serial shell calls; some contain sequential file reads. No parallel file-read claim.",
        "A returned-text match establishes exposure extent, not comprehension or independent correctness.",
        "The separate view-only receipt correctly does not credit these shell reads as view calls.",
    ],
}, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"completeFiles": 11, "completeBodiesOnly": 1, "serialShellCalls": 5}))
