"""Verify B188 confirmation's exact common returns and complete consistency packet."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b185_followup_trace.py").read_text("utf-8")
source = source.replace("B185", "B188").replace("b185", "b188")
exec(compile(source, str(files / "b188-followup-trace-adapter.py"), "exec"))
