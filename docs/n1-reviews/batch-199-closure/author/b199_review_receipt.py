"""Audit one initial B199 App review with its actual delivered evidence."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b198_review_receipt.py").read_text("utf-8")
source = source.replace("B198", "B199").replace("b198", "b199")
source = source.replace(
    "181eda62b441b4be3b8df5c191a7a81acfed2cc5",
    "a889f372d60b56792c7d8e768c6448e7d799aaf5",
)
source = source.replace("b199-render-author-round-1", "b199-render-author-final")
source = source.replace("b199-scroll-author-round-1", "b199-scroll-author-final")
exec(compile(source, str(files / "b199-review-receipt-adapter.py"), "exec"))
