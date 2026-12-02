"""Verify B180 model identities, serial execution and exact returned ranges."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b179_trace.py").read_text("utf-8").replace("B179", "B180").replace("b179", "b180")
exec(compile(source, str(files / "b180-trace-effective.py"), "exec"))
