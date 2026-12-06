"""Preserve usage and complete deliveries for the bounded B205 confirmation."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b203_extra_review_receipt.py").read_text("utf-8")
source = source.replace("B203", "B205").replace("b203", "b205")
before = 'exec(compile(source, str(F / "b205-extra-review-receipt-effective.py"), "exec"))'
assert source.count(before) == 1
source = source.replace(
    before,
    """source = source.replace('"b205-packet-"', '"b205-confirmation-"')
""" + before,
)
exec(compile(source, str(F / "b205-confirmation-extra-adapter.py"), "exec"))
