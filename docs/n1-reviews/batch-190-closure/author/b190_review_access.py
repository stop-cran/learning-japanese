"""Audit completed B190 review stages without retrying any denied resource."""
from pathlib import Path
import sys

files = Path(__file__).parent
source = (files / "b189_review_access.py").read_text("utf-8").replace("b189", "b190")
before = 'for stage in ("initial", "followup", "coverage"):'
assert source.count(before) == 1
stages = tuple(sys.argv[1:]) or ("initial",)
assert all(stage in ("initial", "followup", "final", "authorized", "coverage") for stage in stages)
source = source.replace(before, f"for stage in {stages!r}:")
before = '        receipt = json.loads((runs / f"{reviewer}-{stage}-receipt.json").read_bytes())'
assert source.count(before) == 1
source = source.replace(before, (
    '        receipt_path = runs / f"{reviewer}-{stage}-receipt.json"\n'
    '        if not path.exists() and not receipt_path.exists():\n'
    '            continue\n'
    + before
))
exec(compile(source, str(files / "b190-review-access-effective.py"), "exec"))
