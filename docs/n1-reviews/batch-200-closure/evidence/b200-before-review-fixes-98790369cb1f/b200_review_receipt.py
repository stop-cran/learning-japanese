"""Audit one initial B200 App review against its actual delivered evidence."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b198_review_receipt.py").read_text("utf-8")
for before, after in (
    ("B198", "B200"),
    ("b198", "b200"),
    ("181eda62b441b4be3b8df5c191a7a81acfed2cc5",
     "98790369cb1f6a32d6b6d3f6b303dcd237744721"),
    ("b200-render-author-round-1", "b200-render-author-checked"),
    ("b200-scroll-author-round-1", "b200-scroll-author-checked"),
):
    assert before in source, before
    source = source.replace(before, after)
anchor = 'exec(compile(source, str(files / "b200-review-receipt-effective.py"), "exec"))'
assert source.count(anchor) == 1
source = source.replace(anchor, '''source = source.replace(
    '("semantic",semantic),("scroll",scroll)',
    '("semantic",semantic),("scroll",scroll),("dossier",files/"b200-render-dossier")')
''' + anchor)
exec(compile(source, str(F / "b200-review-receipt-adapter.py"), "exec"))
