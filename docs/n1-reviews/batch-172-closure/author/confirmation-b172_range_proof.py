"""Verify exact paginated returns without rerunning the completed reviewer."""
import hashlib
import json
from pathlib import Path

files = Path(__file__).parent
state = json.loads((files / "b172-panel-state.json").read_bytes())
runs = files / "b172-review-runs"
trace = json.loads((runs / "gpt-followup-trace.json").read_bytes())
assert trace["confirmationFilesWithoutExactFullReturn"] == ["confirm-manifest.json"]
packet = Path(state["packet"])
path = packet / "confirm-manifest.json"
data = path.read_bytes()
inventory = json.loads((packet / "confirmation-inventory.json").read_bytes())
assert hashlib.sha256(data).hexdigest() == inventory["files"][path.name]["sha256"]
lines = data.decode("utf-8").splitlines()
raw = (runs / "gpt-followup.jsonl").read_bytes()
assert hashlib.sha256(raw).hexdigest() == trace["logSha256"]
events = [json.loads(line) for line in raw.splitlines() if line.strip()]
assert events[-1]["type"] == "result" and events[-1].get("exitCode") == 0
calls, covered, rows = {}, set(), []
for event in events:
    item = event.get("data", {})
    if event["type"] == "tool.execution_start":
        calls[item["toolCallId"]] = item
    elif event["type"] == "tool.execution_complete":
        call = calls[item["toolCallId"]]
        args = call.get("arguments", {})
        if call["toolName"] != "view" or Path(args.get("path", "")).name != path.name:
            continue
        start, end = args["view_range"]
        end = len(lines) if end == -1 else min(end, len(lines))
        returned = item["result"]["content"].replace("\r\n", "\n").strip()
        assert item["success"] and returned == "\n".join(lines[start - 1:end]).strip()
        covered.update(range(start, end + 1))
        rows.append({"startLine": start, "endLine": end, "exactSliceMatch": True,
                     "returnedSha256": hashlib.sha256(returned.encode()).hexdigest()})
expected = set(range(1, len(lines) + 1))
assert covered == expected
assert covered - {151} != expected
result = {
    "snapshot": trace["snapshot"], "reviewLogSha256": trace["logSha256"],
    "file": path.name, "fileSha256": hashlib.sha256(data).hexdigest(),
    "totalLines": len(lines), "reads": rows, "unreturnedLines": [],
    "completeExactPaginatedReturn": True,
    "limits": "The original single-full-return trace and its failed assertion are preserved. Both actual successful page returns exactly match the immutable packet and together cover every line. This establishes returned text, not comprehension. No reviewer was rerun."
}
out = files / "b172-confirmation-range-proof.json"
assert not out.exists()
out.write_text(json.dumps(result, indent=2) + "\n", "utf-8")
print(json.dumps(result))
