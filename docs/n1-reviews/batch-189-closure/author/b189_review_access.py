"""Audit actual denied targets without retrying any resource."""
import hashlib
import json
from collections import defaultdict
from pathlib import Path

files = Path(__file__).parent
runs = files / "b189-review-runs"
reports, repeated, succeeded_after_denial = [], [], []
for stage in ("initial", "followup", "coverage"):
    for reviewer in (("grok",) if stage == "coverage" else ("claude", "gpt", "grok")):
        path = runs / f"{reviewer}-{stage}.jsonl"
        receipt = json.loads((runs / f"{reviewer}-{stage}-receipt.json").read_bytes())
        payload = path.read_bytes()
        assert hashlib.sha256(payload).hexdigest() == receipt["logSha256"]
        events = [json.loads(line) for line in payload.splitlines()]
        assert events[-1]["type"] == "result"
        requests, denied, failed_other = {}, defaultdict(list), []
        for event in events:
            data = event.get("data", {})
            if event["type"] == "tool.execution_start":
                requests[data["toolCallId"]] = data["arguments"]
            if event["type"] != "tool.execution_complete":
                continue
            args = requests[data["toolCallId"]]
            target = args.get("path", args.get("url"))
            error = data.get("error", {})
            if data.get("success") is False and error.get("code") == "denied":
                denied[target].append({
                    "toolCallId": data["toolCallId"],
                    "timestamp": event.get("timestamp"),
                    "requestedRange": args.get("view_range"),
                })
            elif data.get("success") is False:
                failed_other.append({
                    "toolCallId": data["toolCallId"], "target": target,
                    "requestedRange": args.get("view_range"),
                    "errorCode": error.get("code"), "message": error.get("message"),
                })
            elif target in denied:
                succeeded_after_denial.append({
                    "reviewer": reviewer, "stage": stage, "target": target,
                    "toolCallId": data["toolCallId"],
                })
        for target, attempts in denied.items():
            if len(attempts) > 1:
                repeated.append({
                    "reviewer": reviewer, "stage": stage, "target": target,
                    "attempts": attempts,
                })
        reports.append({
            "reviewer": reviewer, "stage": stage, "logSha256": receipt["logSha256"],
            "deniedRequests": dict(denied), "otherUnsuccessfulCalls": failed_other,
        })
result = {
    "reports": reports,
    "repeatedDeniedTargets": repeated,
    "successfulCallsAfterSameTargetDenial": succeeded_after_denial,
    "disposition": (
        "Original reports are preserved. A broad no-denied-path-retried claim is not supported "
        "when repeatedDeniedTargets is nonempty. Failed attempts returned no resource content. "
        "This audit performs no reads or fetches of those targets and grants no permissions."
    ),
}
(files / "b189-review-access-audit.json").write_text(
    json.dumps(result, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({
    "reports": len(reports), "repeatedDeniedTargets": repeated,
    "successfulCallsAfterSameTargetDenial": succeeded_after_denial,
}, ensure_ascii=False))
