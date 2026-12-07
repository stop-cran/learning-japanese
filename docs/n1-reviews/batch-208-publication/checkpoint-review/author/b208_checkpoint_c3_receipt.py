"""Keep the original helper's v2 packet route for the final clarity review."""
from pathlib import Path
import sys

F = Path(__file__).parent
assert sys.argv[1:] in (["boundary", "comprehensibility"], ["seal", "comprehensibility"])
source = (F / "b206_checkpoint_review_receipt.py").read_text("utf-8")
source = source.replace("B206", "B208").replace("b206", "b208")
exec(compile(source, str(F / "b208-checkpoint-c3-receipt-adapter.py"), "exec"))
