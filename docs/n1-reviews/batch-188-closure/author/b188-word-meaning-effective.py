"""Check B188's direct word-meaning pairs in full and bounded partial pools."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b176_meaning_regressions.py").read_text("utf-8")
source = source.replace("b176", "b188").replace("B176", "B188").replace("batch-176", "batch-188")
source = source.replace("eleven new words", "twenty new words")
exec(compile(source, str(files / "b188-meaning-regressions-adapter.py"), "exec"))
