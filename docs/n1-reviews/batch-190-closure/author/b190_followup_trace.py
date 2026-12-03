"""Verify B190 serial confirmations and every required complete common payload."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b185_followup_trace.py").read_text("utf-8")
source = source.replace("B185", "B190").replace("b185", "b190")
before = '"confirm-external", "confirm-frozen", "confirm-reuse-families"'
assert source.count(before) == 1
source = source.replace(before, before + ', "confirm-contract"')
exec(compile(source, str(files / "b190-followup-trace-adapter.py"), "exec"))
