"""Preserve separate usage and complete-delivery evidence for a B205 review."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b204_extra_review_receipt.py").read_text("utf-8")
source = source.replace("B204", "B205").replace("b204", "b205")
exec(compile(source, str(F / "b205-extra-review-receipt-adapter.py"), "exec"))
