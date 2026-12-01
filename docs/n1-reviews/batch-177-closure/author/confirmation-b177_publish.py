"""Retain signed exact-commit delivery and public-package verification for B177."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b174_publish.py").read_text("utf-8")
source = source.replace("b174", "b177").replace("B174", "B177")
source = source.replace("batch-174", "batch-177").replace("batch 174", "batch 177")
source = source.replace('"174"', '"177"')
assert "174" not in source
exec(compile(source, str(files / "b177-publication-adapter.py"), "exec"))
