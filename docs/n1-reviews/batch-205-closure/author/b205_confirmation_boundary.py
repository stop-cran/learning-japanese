"""Freeze an original reviewer's prefix before sending its B205 follow-up."""
import argparse
import hashlib
import json
import subprocess
from datetime import datetime, timezone
from pathlib import Path

F = Path(__file__).parent
parser = argparse.ArgumentParser()
parser.add_argument("facet", choices=["correctness", "consistency", "comprehensibility"])
args = parser.parse_args()
snapshot = "87919d6d087083f727bf01fd30513ef7aa9c5110"
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == snapshot
assert not subprocess.check_output(["git", "status", "--porcelain"]).strip()
reconciliation = json.loads(subprocess.check_output([
    "git", "show", snapshot + ":docs/n1-sources/batch-205-review-reconciliation.json",
]))
review, = [row for row in reconciliation["initialReviews"] if row["facet"].startswith(args.facet)]
raw = (F.parent.parent / review["session"] / "events.jsonl").read_bytes()
events = [json.loads(line) for line in raw.splitlines() if line.strip()]
assert raw.endswith(b"\n")
record = {
    "snapshot": snapshot, "facet": args.facet, "sessionId": review["session"],
    "requestedModel": review["actualModel"],
    "modelScope": "Expected inherited model from the original review, not proof of this follow-up's response model.",
    "capturedAt": datetime.now(timezone.utc).isoformat(),
    "eventPrefixBytes": len(raw), "eventPrefixSha256": hashlib.sha256(raw).hexdigest(),
    "lastPrefixEventId": events[-1]["id"], "lastPrefixEventTimestamp": events[-1]["timestamp"],
    "limits": "Captured before sending the confirmation. Not evidence of receipt, execution or review acceptance.",
}
out = F / ("b205-confirmation-launch-" + args.facet + ".json")
assert not out.exists(), out
out.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps(record))
