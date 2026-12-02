"""Verify B185's actual model identities, serial tools and returned evidence."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b183_trace.py").read_text("utf-8").replace("b183", "b185").replace("B183", "B185")
exec(compile(source, str(files / "b185-trace-adapter.py"), "exec"))
