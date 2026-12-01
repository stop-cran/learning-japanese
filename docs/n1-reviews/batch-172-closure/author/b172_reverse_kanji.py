"""Run the retained bounded reverse-choice proof with B172 identities."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b171_reverse_kanji.py").read_text("utf-8")
assert source.count("batch-171-progress.json") == 1
assert source.count("b171-reverse-kanji.json") == 1
source = source.replace("B171", "B172").replace("batch-171-progress.json", "batch-172-progress.json")
source = source.replace("b171-reverse-kanji.json", "b172-reverse-kanji.json")
exec(compile(source, str(files / "b171_reverse_kanji.py"), "exec"))
