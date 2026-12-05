"""Preserve original view receipts and separately bind B201 model/shell evidence."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b200_extra_review_receipt.py").read_text("utf-8")
assert "b200" in source
source = source.replace("B200", "B201").replace("b200", "b201")
exec(compile(source, str(F / "b201-extra-review-receipt-effective.py"), "exec"))
