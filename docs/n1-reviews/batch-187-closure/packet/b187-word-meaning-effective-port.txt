"""Check B187's direct word-meaning pairs in full and bounded partial pools."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b176_meaning_regressions.py").read_text("utf-8")
source = source.replace("b176", "b187").replace("B176", "B187").replace("batch-176", "batch-187")
source = source.replace("eleven new words", "twenty new words")
exec(compile(source, str(files / "b187-meaning-regressions-adapter.py"), "exec"))
