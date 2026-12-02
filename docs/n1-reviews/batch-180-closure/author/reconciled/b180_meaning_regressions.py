"""Check B180's direct meaning pairs and bounded fallback effects."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b176_meaning_regressions.py").read_text("utf-8").replace("b176", "b180").replace("B176", "B180").replace("batch-176", "batch-180")
source = source.replace("eleven new words", "twenty new words")
exec(compile(source, str(files / "b180-meaning-regressions-adapter.py"), "exec"))
