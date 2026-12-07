"""Use the established checkpoint receipt for the two serial B208 editorial facets."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b206_checkpoint_review_receipt.py").read_text("utf-8")
source = source.replace("B206", "B208").replace("b206", "b208")
before = '''if facet == "comprehensibility":
    packet = packet.with_name(packet.name + "-v2")
'''
assert source.count(before) == 1
source = source.replace(before, "")
exec(compile(source, str(F / "b208-checkpoint-receipt-adapter.py"), "exec"))
