"""Run the retained reverse-choice proof with B173 identities."""
from pathlib import Path
files = Path(__file__).parent
source = (files / "b171_reverse_kanji.py").read_text("utf-8")
assert source.count("batch-171-progress.json") == 1
assert source.count("b171-reverse-kanji.json") == 1
source = source.replace("B171", "B173").replace("batch-171-progress.json", "batch-173-progress.json")
source = source.replace("b171-reverse-kanji.json", "b173-reverse-kanji.json")
exec(compile(source, str(files / "b171_reverse_kanji.py"), "exec"))
