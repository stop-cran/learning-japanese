"""Verify actual B184 model families, serial calls and full returned evidence."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b183_trace.py").read_text("utf-8").replace("b183", "b184").replace("B183", "B184")
exec(compile(source, str(files / "b184-trace-adapter.py"), "exec"))
