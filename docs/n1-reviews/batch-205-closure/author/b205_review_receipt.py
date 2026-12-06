"""Rebind the existing review-receipt auditor to B205's frozen evidence."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b204_review_receipt.py").read_text("utf-8")
for before, after in (
    ("B204", "B205"), ("b204", "b205"),
    ("33545cd8713e21c077d80b8c9db8cc82700bb4ff", "1319c8e35ea327d6c9742c0a6ca7d9d3b1a875b1"),
    ("b205-six-author-v2-render", "b205-author-v3-render"),
    ("b205-six-author-v2-table-edges", "b205-author-v3-table-edges"),
):
    assert before in source, before
    source = source.replace(before, after)


def support_detail_images(inner):
    before = '("scroll",scroll)]'
    assert inner.count(before) == 1
    inner = inner.replace(before, '("scroll",scroll),("detail",files/"b205-author-v3-render-detail")]')
    return inner


before = r"source = support_final_reports(source)\n"
assert source.count(before) == 1
source = source.replace(before, before + r"source = support_detail_images(source)\n")
exec(compile(source, str(F / "b205-review-receipt-adapter.py"), "exec"))
