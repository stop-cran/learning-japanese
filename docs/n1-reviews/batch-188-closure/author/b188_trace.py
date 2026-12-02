"""Verify B188 model provenance, exact returned evidence and serial tools."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b183_trace.py").read_text("utf-8")
source = source.replace("B183", "B188").replace("b183", "b188")
exec(compile(source, str(files / "b188-trace-adapter.py"), "exec"))
