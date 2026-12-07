"""Bound the original clarity reviewer's single-parenthetical confirmation."""
from pathlib import Path
import sys

F = Path(__file__).parent
assert sys.argv[1:] in (["boundary", "comprehensibility"], ["seal", "comprehensibility"])
source = (F / "b206_checkpoint_review_receipt.py").read_text("utf-8")
source = source.replace("B206", "B208").replace("b206", "b208")
before = '''if facet == "comprehensibility":
    packet = packet.with_name(packet.name + "-v2")
'''
assert source.count(before) == 1
source = source.replace(before, "")
for before, after in (
    ('packet = F / ("b208-checkpoint-review-" + snapshot[:12])',
     'packet = F / ("b208-checkpoint-clarity-correction-" + snapshot[:12])'),
    ('"b208-checkpoint-launch-"', '"b208-checkpoint-clarity-launch-"'),
    ('out=files/"b208-checkpoint-reviews"', 'out=files/"b208-checkpoint-clarity-reviews"'),
):
    assert source.count(before) == 1, before
    source = source.replace(before, after)
exec(compile(source, str(F / "b208-checkpoint-clarity-receipt-adapter.py"), "exec"))
