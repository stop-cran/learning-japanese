"""Verify all common B187 confirmation evidence and GPT's full bounded packet."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b185_followup_trace.py").read_text("utf-8")
source = source.replace("B185", "B187").replace("b185", "b187")
exec(compile(source, str(files / "b187-followup-trace-adapter.py"), "exec"))
