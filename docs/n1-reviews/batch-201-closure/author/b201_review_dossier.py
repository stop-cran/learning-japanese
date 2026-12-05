"""Compose the five corrected article pairs without resampling the captured pixels."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b200_render_dossier.py").read_text("utf-8")
for before, after in (
    ("b200-render-author-checked", "b201-render-review-final"),
    ("b200-scroll-author-checked", "b201-scroll-review-final"),
    ("b200-render-dossier", "b201-render-dossier-review-final"),
    ("0b9ae15a0c09faaf", "53b2f55f4b9cc825"),
    ("== 38", "== 5"), ("== 20", "== 5"),
    ('"tableEdgeSheets": 5', '"tableEdgeSheets": 2'),
):
    assert source.count(before) == 1, before
    source = source.replace(before, after)
exec(compile(source, str(F / "b201-review-dossier-effective.py"), "exec"))
