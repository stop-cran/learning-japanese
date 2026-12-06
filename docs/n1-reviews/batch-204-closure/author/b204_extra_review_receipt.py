"""Preserve separate usage and delivery evidence for a sealed B204 review."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b203_extra_review_receipt.py").read_text("utf-8").replace("B203", "B204").replace("b203", "b204")
exec(compile(source, str(F / "b204-extra-review-receipt-adapter.py"), "exec"))
