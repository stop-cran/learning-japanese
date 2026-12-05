"""Verify all twenty B200 kanji reading tables at the narrow viewport."""
import sys
from pathlib import Path

F = Path(__file__).parent
source = (F / "b191_scroll_evidence.py").read_text("utf-8").replace("b191", "b200")
source = source.replace("b200-scroll-review-correction", "b200-scroll-" + sys.argv[1])
source = source.replace("== 25", "== 20").replace('": 25', '": 20')
exec(compile(source, str(F / "b200-scroll-effective.py"), "exec"))
