"""Preserve B200's current uncommitted draft without overwriting earlier captures."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b196_capture_draft.py").read_text("utf-8")
source = source.replace("b196", "b200")
assert "== 60" in source
source = source.replace("== 60", "== 55")
exec(compile(source, str(F / "b200-capture-effective.py"), "exec"))
