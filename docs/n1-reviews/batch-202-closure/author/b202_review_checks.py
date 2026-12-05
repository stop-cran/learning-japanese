"""Refresh B202 checks without overwriting the immutable initial review inputs."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b202_checks.py").read_text("utf-8")
before = 'effective = files / f"b202-{kind}-effective.py"'
after = '''s = s.replace("b202-", "b202-review-")
if kind == "word-meaning":
    s = s.replace('"b202"', '"b202-review"')
effective = files / f"b202-review-{kind}-effective.py"'''
assert source.count(before) == 1
source = source.replace(before, after)
exec(compile(source, str(F / "b202-review-checks-effective.py"), "exec"))
