"""Verify B186 actual model families, serial calls and complete returned evidence."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b183_trace.py").read_text("utf-8").replace("b183", "b186").replace("B183", "B186")
exec(compile(source, str(files / "b186-trace-adapter.py"), "exec"))
