"""Include every additional common B185 confirmation source in return verification."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b182_trace.py").read_text("utf-8")
source = source.replace("B182", "B185").replace("b182", "b185")
old = '("confirm-articles-", "confirm-diff-", "confirm-families-", "confirm-comparison-")'
assert source.count(old) == 1
source = source.replace(
    old,
    '("confirm-articles-", "confirm-diff-", "confirm-families-", "confirm-comparison-", '
    '"confirm-external", "confirm-frozen", "confirm-reuse-families")')
exec(compile(source, str(files / "b185-followup-trace-effective.py"), "exec"))
