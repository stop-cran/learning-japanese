"""Preserve the complete first B188 draft before quiz-safety corrections."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b187_capture.py").read_text("utf-8").replace("b187", "b188")
exec(compile(source, str(files / "b188-capture-effective.py"), "exec"))
