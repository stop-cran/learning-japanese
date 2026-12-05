"""Audit one initial B201 App review against its actual delivered evidence."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b198_review_receipt.py").read_text("utf-8")
for before, after in (
    ("B198", "B201"),
    ("b198", "b201"),
    ("181eda62b441b4be3b8df5c191a7a81acfed2cc5",
     "39c357fdff8467546d66eb18c2460b8c25e2408a"),
    ("b201-render-author-round-1", "b201-render-labels"),
    ("b201-scroll-author-round-1", "b201-scroll-labels"),
):
    assert before in source, before
    source = source.replace(before, after)
anchor = 'exec(compile(source, str(files / "b201-review-receipt-effective.py"), "exec"))'
assert source.count(anchor) == 1
source = source.replace(anchor, '''source = source.replace(
    '("semantic",semantic),("scroll",scroll)',
    '("semantic",semantic),("scroll",scroll),("dossier",files/"b201-render-dossier-labels")')
''' + anchor)
exec(compile(source, str(F / "b201-review-receipt-adapter.py"), "exec"))
