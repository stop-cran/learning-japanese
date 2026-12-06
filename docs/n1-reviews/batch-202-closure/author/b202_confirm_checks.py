"""Keep confirmation evidence separate from initial and intermediate B202 runs."""
from pathlib import Path
import sys

F = Path(__file__).parent
if sys.argv[1] == "scroll":
    sys.argv.pop(1)
    source = (F / "b202_scroll.py").read_text("utf-8")
    before = 'effective = files / "b202-scroll-effective.py"'
    assert source.count(before) == 1
    source = source.replace(
        before,
        'source = source.replace("b202-", "b202-confirm-")\n'
        'effective = files / "b202-confirm-scroll-effective.py"',
    )
else:
    source = (F / "b202_review_checks.py").read_text("utf-8")
    source = source.replace("b202-review-", "b202-confirm-")
    source = source.replace('"b202-review"', '"b202-confirm"')
exec(compile(source, str(F / "b202-confirm-checks-effective.py"), "exec"))
