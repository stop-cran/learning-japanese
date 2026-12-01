from pathlib import Path

files = Path(__file__).parent
source = (files / "b176_reverse_kanji.py").read_text("utf-8").replace("b176", "b177").replace("B176", "B177")
source = source.replace("batch-176", "batch-177")
exec(compile(source, str(files / "b177-reverse-kanji-adapter.py"), "exec"))
