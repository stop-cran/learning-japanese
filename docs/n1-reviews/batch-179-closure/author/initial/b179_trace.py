"""Verify B179's actual model identities, returned text and serial tool calls."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b177_trace.py").read_text("utf-8").replace("B177", "B179").replace("b177", "b179")
exec(compile(source, str(files / "b179-trace-effective.py"), "exec"))
