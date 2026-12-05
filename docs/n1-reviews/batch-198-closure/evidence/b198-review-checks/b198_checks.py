"""Run the retained bounded checks against B198, preserving their raw results."""
from pathlib import Path

F = Path(__file__).parent
s = (F / "b193_checks.py").read_text("utf-8")
s = s.replace("b193", "b198").replace("B193", "B198").replace("batch-193", "batch-198")
s = s.replace('"193"', '"198"').replace('"batch": 193', '"batch": 198')
s = s.replace("twelve new words", "thirteen new words")
s = s.replace("貫き通す", "鎮める").replace("貞節", "閑散")
exec(compile(s, str(F / "b198-checks-effective.py"), "exec"))
