"""Use the established serial checkpoint receipt with the same shared packet."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b206_checkpoint_review_receipt.py").read_text("utf-8")
source = source.replace("B206", "B209").replace("b206", "b209")
before = '''if facet == "comprehensibility":
    packet = packet.with_name(packet.name + "-v2")
'''
assert source.count(before) == 1
source = source.replace(before, "")
exec(compile(source, str(F / "b209-checkpoint-review-receipt-effective.py"), "exec"))
