"""Verify the six revised reading tables using the existing wheel test."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b191_scroll_evidence.py").read_text("utf-8")
source = source.replace("b191-preview", "b197-review-prose-preview")
source = source.replace("b191-scroll-review-correction", "b197-review-prose-scroll")
source = source.replace("== 25", "== 6").replace('": 25', '": 6')
source = source.replace('"contentVersion"', '"baseContentVersion"')
exec(compile(source, str(files / "b197-review-prose-scroll-effective.py"), "exec"))
