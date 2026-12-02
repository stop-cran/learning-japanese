"""Verify all B189 common confirmation sources, including external and frozen records."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b185_followup_trace.py").read_text("utf-8")
source = source.replace("B185", "B189").replace("b185", "b189")
exec(compile(source, str(files / "b189-followup-trace-adapter.py"), "exec"))
