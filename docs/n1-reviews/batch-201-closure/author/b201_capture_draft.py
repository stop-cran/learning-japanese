"""Preserve an immutable B201 draft and selector-input binding."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b196_capture_draft.py").read_text("utf-8")
source = source.replace("b196", "b201")
assert "== 60" in source
source = source.replace("== 60", "== 35")
exec(compile(source, str(F / "b201-capture-effective.py"), "exec"))
