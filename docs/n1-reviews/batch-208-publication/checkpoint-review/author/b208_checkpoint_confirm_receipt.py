"""Bound only the original consistency reviewer's narrow checkpoint confirmation."""
from pathlib import Path
import sys

F = Path(__file__).parent
assert sys.argv[1:] in (["boundary", "consistency"], ["seal", "consistency"])
source = (F / "b206_checkpoint_review_receipt.py").read_text("utf-8")
source = source.replace("B206", "B208").replace("b206", "b208")
for before, after in (
    ('packet = F / ("b208-checkpoint-review-" + snapshot[:12])',
     'packet = F / ("b208-checkpoint-correction-" + snapshot[:12])'),
    ('"b208-checkpoint-launch-"', '"b208-checkpoint-confirm-launch-"'),
    ('out=files/"b208-checkpoint-reviews"', 'out=files/"b208-checkpoint-confirm-reviews"'),
):
    assert source.count(before) == 1, before
    source = source.replace(before, after)
exec(compile(source, str(F / "b208-checkpoint-confirm-receipt-adapter.py"), "exec"))
