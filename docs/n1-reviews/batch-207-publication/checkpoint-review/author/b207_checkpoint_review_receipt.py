"""Use the established checkpoint receipt on the two serial B207 editorial facets."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b206_checkpoint_review_receipt.py").read_text("utf-8")
source = source.replace("B206", "B207").replace("b206", "b207")
source = source.replace("b207-acceptance.json", "b207-acceptance-v2.json")
before = '''if facet == "comprehensibility":
    packet = packet.with_name(packet.name + "-v2")
'''
assert source.count(before) == 1
source = source.replace(before, "")
exec(compile(source, str(F / "b207-checkpoint-receipt-adapter.py"), "exec"))
