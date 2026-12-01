from pathlib import Path

files = Path(__file__).parent
source = (files / "b176_meaning_regressions.py").read_text("utf-8")
source = source.replace("b176", "b177").replace("B176", "B177").replace("eleven", "eight")
source = source.replace("batch-176", "batch-177")
exec(compile(source, str(files / "b177-meaning-regressions-adapter.py"), "exec"))
