"""Verify B187 identities, exact returned evidence and serial reviewer tools."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b183_trace.py").read_text("utf-8")
source = source.replace("B183", "B187").replace("b183", "b187")
exec(compile(source, str(files / "b187-trace-adapter.py"), "exec"))
