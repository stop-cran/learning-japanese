"""Stage only the byte-verified B191 review candidate."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b190-freeze-effective.py").read_text("utf-8")
source = source.replace("b190", "b191").replace("B190", "B191").replace("batch-190", "batch-191")
source = source.replace("59", "62")
exec(compile(source, str(files / "b191-freeze-effective.py"), "exec"))
