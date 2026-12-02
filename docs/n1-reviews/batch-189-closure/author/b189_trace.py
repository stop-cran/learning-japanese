"""Verify B189 actual models, returned evidence ranges and serial tool calls."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b183_trace.py").read_text("utf-8")
source = source.replace("B183", "B189").replace("b183", "b189")
exec(compile(source, str(files / "b189-trace-adapter.py"), "exec"))
