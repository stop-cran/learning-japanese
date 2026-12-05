"""Recheck the three corrected tables using the retained real wheel operation."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b191_scroll_evidence.py").read_text("utf-8")
source = source.replace("b191-preview", "b198-review-preview")
source = source.replace("b191-scroll-review-correction", "b198-scroll-review-fixes")
source = source.replace(
    'if not article["article"].startswith("kanji/"):',
    'if article["article"] not in {"kanji/鍛.md", "kanji/鎌.md", "kanji/鎮.md"}:',
)
source = source.replace("== 25", "== 3").replace('": 25', '": 3')
exec(compile(source, str(F / "b198-review-scroll-effective.py"), "exec"))
