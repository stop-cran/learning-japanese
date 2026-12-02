"""Extend the off-runtime packet with the actual linked homophone family."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b189_review_sources.py").read_text("utf-8")
before = 'forms = ["ボートレース"]'
assert source.count(before) == 1
source = source.replace(before, 'forms = ["ボートレース", "最近"]')
before = '"b189-review-evidence" / "dictionary-expansion"'
assert source.count(before) == 1
source = source.replace(before, '"b189-review-evidence" / "dictionary-expansion-final"')
exec(compile(source, str(files / "b189-navigation-sources-effective.py"), "exec"))
