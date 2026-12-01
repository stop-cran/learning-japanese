from pathlib import Path

files = Path(__file__).parent
source = (files / "b176_meaning_regressions.py").read_text("utf-8").replace("b176", "b178").replace("B176", "B178").replace("batch-176", "batch-178")
exec(compile(source, str(files / "b178-meaning-regressions-adapter.py"), "exec"))
