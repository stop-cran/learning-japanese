"""Check B181's direct word-meaning pairs in full and bounded partial pools."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b176_meaning_regressions.py").read_text("utf-8")
source = source.replace("b176", "b181").replace("B176", "B181").replace("batch-176", "batch-181")
source = source.replace("eleven new words", "fifteen new words")
exec(compile(source, str(files / "b181-meaning-regressions-adapter.py"), "exec"))
