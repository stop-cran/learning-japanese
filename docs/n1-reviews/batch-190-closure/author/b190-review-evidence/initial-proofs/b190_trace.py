"""Verify B190's actual models, serial calls and returned evidence ranges."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b183_trace.py").read_text("utf-8")
source = source.replace("B183", "B190").replace("b183", "b190")
exec(compile(source, str(files / "b190-trace-adapter.py"), "exec"))
