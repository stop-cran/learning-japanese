"""Exclude all batched/overlapping reads from cumulative delivery credit."""
import hashlib
import itertools
import json
from datetime import datetime
from pathlib import Path

files = Path(__file__).parent
session = "b5cdcfb0-cf73-4dd4-9f3f-6d80f5e3fee0"
full_log = (files.parent.parent / session / "events.jsonl").read_bytes()
receipts = [json.loads(p.read_bytes()) for p in (files / "b196-review-runs").glob("correctness-*-receipt.json")]
receipt = max(
    (r for r in receipts
     if r["eventSha256"] == hashlib.sha256(full_log[:r["eventBytes"]]).hexdigest()),
    key=lambda r: r["eventBytes"],
)
log = full_log[:receipt["eventBytes"]]
events = [json.loads(line) for line in log.splitlines() if line.strip()]
batched = {
    r["toolCallId"] for e in events if e["type"] == "assistant.message"
    and len(e["data"].get("toolRequests", [])) > 1
    for r in e["data"]["toolRequests"]
}
times = [(t["id"], datetime.fromisoformat(t["start"]), datetime.fromisoformat(t["end"]))
         for t in receipt["timings"]]
intersections = [(a[0], b[0]) for i, a in enumerate(times) for b in times[i + 1:]
                 if a[1] < b[2] and b[1] < a[2]]
overlapping = {v for pair in intersections for v in pair}
excluded = batched | overlapping
all_seen, serial_seen = {}, {}
for view in receipt["views"]:
    if "matched" not in view:
        continue
    lines = set(range(view["first"], view["first"] + view["matched"]))
    all_seen.setdefault(view["source"], set()).update(lines)
    if view["toolCallId"] not in excluded:
        serial_seen.setdefault(view["source"], set()).update(lines)

def spans(values):
    result = []
    for _, group in itertools.groupby(enumerate(sorted(values)), lambda x: x[1] - x[0]):
        seq = [v for _, v in group]
        result.append([seq[0], seq[-1]])
    return result

gaps = {name: spans(seen - serial_seen.get(name, set()))
        for name, seen in all_seen.items() if seen - serial_seen.get(name, set())}
packet = files / "b196-packet-e153f59b6357"
inventory = json.loads((packet / "inventory.json").read_bytes())
required = [
    "snapshot.txt", "rubric-01.txt", "format-01.txt",
    *(name for name in inventory if name.startswith((
        "common-", "reused-", "changed-", "primary-", "families-",
        "quiz-readingDispositions-", "stroke-evidence-",
    ))),
]
missing_required = {
    name: spans(set(range(1, inventory[name]["lines"] + 1)) - serial_seen.get("sources/" + name, set()))
    for name in required
}
missing_required = {name: ranges for name, ranges in missing_required.items() if ranges}
record = {
    "sessionId": session, "snapshot": receipt["snapshot"],
    "eventSha256": receipt["eventSha256"], "eventBytes": receipt["eventBytes"],
    "unreceiptedTailBytes": len(full_log) - len(log),
    "initialStrictSerialGate": False,
    "batchedCalls": sorted(batched), "overlappingCalls": sorted(overlapping),
    "pairwiseIntersections": intersections,
    "excludedFromCredit": sorted(excluded),
    "previouslyDeliveredButNotSerial": gaps,
    "requiredMissingSerialRanges": missing_required,
    "cumulativeSerialDeliveryComplete": not gaps and not missing_required,
    "limits": "Cumulative delivered-line evidence with every batched and overlapping call excluded. It neither rewrites the failed initial gate nor proves comprehension or a fresh blind review. Later teaching changes require separate delta confirmation.",
}
out = files / ("b196-serial-coverage-" + receipt["eventSha256"][:12] + ".json")
encoded = (json.dumps(record, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
if out.exists():
    assert out.read_bytes() == encoded
else:
    out.write_bytes(encoded)
print(json.dumps({
    "batchedCalls": len(batched), "overlapParticipants": len(overlapping),
    "pairwiseIntersections": len(intersections),
    "remainingRanges": gaps, "requiredMissing": missing_required,
    "cumulativeSerialDeliveryComplete": record["cumulativeSerialDeliveryComplete"],
}, ensure_ascii=False))
