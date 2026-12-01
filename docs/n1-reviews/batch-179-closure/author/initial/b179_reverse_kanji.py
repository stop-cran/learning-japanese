"""Check B179 holders against the retained baseline's quiz pools."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b171_reverse_kanji.py").read_text("utf-8").replace("B171", "B179")
source = source.replace("batch-171-progress.json", "batch-179-progress.json").replace("b171-reverse-kanji.json", "b179-reverse-kanji.json")
exec(compile(source, str(files / "b179-reverse-kanji-effective.py"), "exec"))
