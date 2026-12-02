"""Verify B182 model identities, serial tools and exact returned packet text."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b179_trace.py").read_text("utf-8")
source = source.replace("B179", "B182").replace("b179", "b182")
marker = 'exec(compile(source, str(files / "b182-trace-effective.py"), "exec"))'
assert source.count(marker) == 1
source = source.replace(marker, '''
old = '("confirm-articles-", "confirm-diff-")'
assert source.count(old) == 1
source = source.replace(old, '("confirm-articles-", "confirm-diff-", "confirm-families-", "confirm-comparison-")')
''' + marker)
exec(compile(source, str(files / "b182-trace-adapter.py"), "exec"))
