"""Supplement a sealed B202 initial, confirmation or corrective-addendum segment."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b200_extra_review_receipt.py").read_text("utf-8").replace("b200", "b202")
before = 'raw = (F.parent.parent / receipt["sessionId"] / "events.jsonl").read_bytes()[:receipt["eventBytes"]]'
assert source.count(before) == 1
source = source.replace(before, '''all_events = (F.parent.parent / receipt["sessionId"] / "events.jsonl").read_bytes()
offset = receipt.get("initialEventPrefixBytes", 0)
if offset:
    assert sha(all_events[:offset]) == receipt["initialEventPrefixSha256"]
raw = all_events[offset:offset + receipt["eventBytes"]]''')
before = 'packet = F / ("b202-packet-" + receipt["snapshot"][:12])'
assert source.count(before) == 1
source = source.replace(before, 'packet = F / (("b202-confirm-" if offset else "b202-packet-") + receipt["snapshot"][:12])')
before = '"eventPrefixBytes": len(raw), "eventPrefixSha256": sha(raw),'
assert source.count(before) == 1
source = source.replace(before, '''"eventSegmentBytes": len(raw), "eventSegmentSha256": sha(raw),
    "precedingEventBytes": offset,
    "precedingEventSha256": receipt.get("initialEventPrefixSha256"),''')
before = 'target = F / "b202-review-runs" / ('
assert source.count(before) == 1
source = source.replace(before, 'target = receipt_path.parent / (')
exec(compile(source, str(F / "b202-extra-review-receipt-effective.py"), "exec"))
