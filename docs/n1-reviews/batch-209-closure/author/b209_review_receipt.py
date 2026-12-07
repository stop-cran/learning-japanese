"""Collect only delivered B209 reviews and exposed operational/model evidence."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b207_review_receipt.py").read_text("utf-8")
source = source.replace("b207", "b209").replace("B207", "B209")
source = source.replace("832e38bf973109d7bbac23b803214bafc272ffe8",
                        "b844f9b66ce9a01855f5dd07a466ca3d22f22e1e")
source = source.replace("b209-packet-832e38bf9731", "b209-packet-b844f9b66ce9")
source = source.replace("b209-mechanical-832e38bf9731", "b209-mechanical-b844f9b66ce9")
source = source.replace("b209-author-v3-render", "b209-author-v2-render")
source = source.replace(
    'expected = ["snapshot.txt", "common-01.txt", "common-02.txt", "reused-01.txt"]',
    'expected = ["snapshot.txt", *sorted(n for n in inventory if n.startswith(("common-", "reused-")))]')
exec(compile(source, str(F / "b209-review-receipt-effective.py"), "exec"))
