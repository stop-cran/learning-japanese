"""Publish B180 only after review closure and exact integrated delivery checks."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b179_publish.py").read_text("utf-8").replace("b179", "b180").replace("B179", "B180")
source = source.replace("batch-179", "batch-180").replace("batch 179", "batch 180").replace('"179"', '"180"')
exec(compile(source, str(files / "b180-publication-adapter.py"), "exec"))
