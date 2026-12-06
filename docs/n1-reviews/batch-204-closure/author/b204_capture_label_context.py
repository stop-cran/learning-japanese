"""Capture the two ordinary-word references identified by the metadata scan."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b204_capture_context.py").read_text("utf-8")
start, end = source.index("PRIMARY = {"), source.index("\n}\n", source.index("PRIMARY = {")) + 3
source = source[:start] + 'PRIMARY = {"日本": "1582710", "明らか": "1532310"}\n' + source[end:]
before = 'OUT = F / "b204-research-v2" / "additional-context"'
assert source.count(before) == 1
source = source.replace(before, 'OUT = F / "b204-research-v3" / "label-context"')
effective = F / "b204-capture-label-context-effective.py"
assert not effective.exists()
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"), {"__file__": str(effective)})
