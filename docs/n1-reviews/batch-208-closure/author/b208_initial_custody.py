"""Allow the inspected plain-text unified diffs; preserve the failed first program."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b208_initial_custody_attempt1.py").read_text("utf-8")
before = '".log", ".html", ".png", ".svg"}'
assert source.count(before) == 1
source = source.replace(before, '".diff", ".log", ".html", ".png", ".svg"}')
exec(compile(source, str(F / "b208-initial-custody-effective.py"), "exec"))
