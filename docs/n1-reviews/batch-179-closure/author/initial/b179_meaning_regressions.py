"""Check the direct pairs and bounded fallback effects for B179."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b176_meaning_regressions.py").read_text("utf-8").replace("b176", "b179").replace("B176", "B179").replace("batch-176", "batch-179")
source = source.replace("eleven new words", "sixteen new words")
exec(compile(source, str(files / "b179-meaning-regressions-adapter.py"), "exec"))
