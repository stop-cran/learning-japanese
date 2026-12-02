"""Check B189's direct word-meaning pairs in full and bounded partial pools."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b176_meaning_regressions.py").read_text("utf-8")
source = source.replace("b176", "b189").replace("B176", "B189").replace("batch-176", "batch-189")
source = source.replace("eleven new words", "sixteen new words")
exec(compile(source, str(files / "b189-meaning-regressions-adapter.py"), "exec"))
