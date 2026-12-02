"""Verify B183 identities, exact returned evidence and serial reviewer tools."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b182_trace.py").read_text("utf-8")
source = source.replace("B182", "B183").replace("b182", "b183")
exec(compile(source, str(files / "b183-trace-adapter.py"), "exec"))
