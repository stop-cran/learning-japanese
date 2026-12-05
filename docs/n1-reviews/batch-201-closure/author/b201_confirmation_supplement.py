"""Bind confirmation-only response, usage and completed-turn evidence."""
import ast
from pathlib import Path

F = Path(__file__).parent
source = (F / "b200_extra_review_receipt.py").read_text("utf-8")
for before, after in (
    ("b200", "b201"),
    ('raw = (F.parent.parent / receipt["sessionId"] / "events.jsonl").read_bytes()[:receipt["eventBytes"]]',
     '''all_events = (F.parent.parent / receipt["sessionId"] / "events.jsonl").read_bytes()
offset = receipt["initialEventPrefixBytes"]
assert sha(all_events[:offset]) == receipt["initialEventPrefixSha256"]
raw = all_events[offset:offset + receipt["eventBytes"]]'''),
    ('("b201-packet-" + receipt["snapshot"][:12])',
     '("b201-confirm-" + receipt["snapshot"][:12])'),
    ('"eventPrefixBytes": len(raw), "eventPrefixSha256": sha(raw),',
     '''"eventSuffixBytes": len(raw), "eventSuffixSha256": sha(raw),
    "initialEventPrefixBytes": offset,
    "initialEventPrefixSha256": receipt["initialEventPrefixSha256"],'''),
    ('F / "b201-review-runs"', 'F / "b201-confirmation-runs"'),
):
    assert before in source, before
    source = source.replace(before, after)
ast.parse(source)
exec(compile(source, str(F / "b201-confirmation-supplement-effective.py"), "exec"))
