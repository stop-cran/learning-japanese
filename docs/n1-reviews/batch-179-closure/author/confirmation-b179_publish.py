"""Publish B179 only after review closure and exact integrated delivery checks."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b178_publish.py").read_text("utf-8").replace("b178", "b179").replace("B178", "B179")
source = source.replace("batch-178", "batch-179").replace("batch 178", "batch 179").replace('"178"', '"179"')
exec(compile(source, str(files / "b179-publication-adapter.py"), "exec"))
