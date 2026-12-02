"""Require complete returns for every common B186 confirmation source."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b185_followup_trace.py").read_text("utf-8")
source = source.replace("b185", "b186").replace("B185", "B186")
exec(compile(source, str(files / "b186-followup-trace-adapter.py"), "exec"))
