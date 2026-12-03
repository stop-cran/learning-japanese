"""Extract the complete families for the two review-established meaning pairs."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b189_review_sources.py").read_text("utf-8").replace("b189", "b190").replace("batch-189", "batch-190")
before = 'forms = ["ボートレース"]'
assert source.count(before) == 1
source = source.replace(before, 'forms = ["諸侯", "しぼむ"]')
exec(compile(source, str(files / "b190-review-sources-effective.py"), "exec"))
