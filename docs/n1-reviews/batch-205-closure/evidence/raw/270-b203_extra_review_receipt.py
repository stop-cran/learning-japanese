"""Supplement a sealed B203 review segment with observed usage and deliveries."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b200_extra_review_receipt.py").read_text("utf-8").replace("b200", "b203")
before = 'raw = (F.parent.parent / receipt["sessionId"] / "events.jsonl").read_bytes()[:receipt["eventBytes"]]'
assert source.count(before) == 1
source = source.replace(before, '''all_events=(F.parent.parent/receipt["sessionId"]/"events.jsonl").read_bytes()
offset=receipt.get("initialEventPrefixBytes",0)
if offset:
    assert sha(all_events[:offset])==receipt["initialEventPrefixSha256"]
raw=all_events[offset:offset+receipt["eventBytes"]]''')
before = '"eventPrefixBytes": len(raw), "eventPrefixSha256": sha(raw),'
assert source.count(before) == 1
source = source.replace(before, '''"eventSegmentBytes":len(raw),"eventSegmentSha256":sha(raw),
    "precedingEventBytes":offset,
    "precedingEventSha256":receipt.get("initialEventPrefixSha256"),''')
before = 'target = F / "b203-review-runs" / ('
assert source.count(before) == 1
source = source.replace(before, 'target = receipt_path.parent / (')
exec(compile(source, str(F / "b203-extra-review-receipt-effective.py"), "exec"))
