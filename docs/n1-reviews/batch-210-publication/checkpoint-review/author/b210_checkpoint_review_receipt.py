"""Reuse the checkpoint-only serial receipt against its dedicated routing file."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b206_checkpoint_review_receipt.py").read_text("utf-8")
source = source.replace("B206", "B210").replace("b206", "b210")
source = source.replace("b210-review-routing-final.json", "b210-checkpoint-routing.json")
before = '''if facet == "comprehensibility":
    packet = packet.with_name(packet.name + "-v2")
'''
assert source.count(before) == 1
source = source.replace(before, "")
exec(compile(source, str(F / "b210-checkpoint-review-receipt-effective.py"), "exec"))
