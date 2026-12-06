"""Use the unchanged pinned converter with B203's bounded source window."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b202_prepare_strokes.py").read_text("utf-8")
assert source.count("b202-research") == 1
assert source.count("之也亘亦亨") == 1
effective = source.replace("b202", "b203").replace("之也亘亦亨", "亮伊伍伶伽")
target = F / "b203-strokes-effective.py"
assert not target.exists()
target.write_text(effective, encoding="utf-8", newline="\n")
exec(compile(effective, str(target), "exec"), {"__name__": "__main__", "__file__": str(target)})
