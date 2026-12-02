"""Check B181's new reading holders against exact accepted-base pools."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b180_reverse_kanji.py").read_text("utf-8")
source = source.replace("b180", "b181").replace("B180", "B181").replace("batch-180", "batch-181")
exec(compile(source, str(files / "b181-reverse-kanji-adapter.py"), "exec"))
