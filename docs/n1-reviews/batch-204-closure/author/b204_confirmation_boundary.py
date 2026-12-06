"""Freeze the original reviewer's event prefix before its confirmation turn."""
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
snapshot = "0633ae36089d0a86b6a6ca195966d195c9daff58"
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == snapshot
assert not subprocess.check_output(["git", "status", "--porcelain"]).strip()
launches = json.loads((F / "b204-review-launches.json").read_bytes())["launches"]
launch, = [row for row in launches if row["facet"] == args.facet and row.get("sessionId")]
path = F.parent.parent / launch["sessionId"] / "events.jsonl"
raw = path.read_bytes()
events = [json.loads(line) for line in raw.splitlines() if line.strip()]
assert raw.endswith(b"\n")
record = {
    "snapshot": snapshot,
    "facet": args.facet,
    "sessionId": launch["sessionId"],
    "requestedModel": launch["requestedModel"],
    "capturedAt": datetime.now(timezone.utc).isoformat(),
    "eventPrefixBytes": len(raw),
    "eventPrefixSha256": hashlib.sha256(raw).hexdigest(),
    "lastPrefixEventId": events[-1]["id"],
    "lastPrefixEventTimestamp": events[-1]["timestamp"],
    "limits": "Boundary captured before sending the confirmation. It is not proof of receipt, execution, model identity, review or acceptance.",
}
out = F / ("b204-confirmation-launch-" + args.facet + ".json")
assert not out.exists(), out
out.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps(record))
