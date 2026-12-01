"""Retain signed exact-commit delivery and public-package verification for B176."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b174_publish.py").read_text("utf-8")
source = source.replace("b174", "b176").replace("B174", "B176")
source = source.replace("batch-174", "batch-176").replace("batch 174", "batch 176")
source = source.replace('"174"', '"176"')
assert "174" not in source
exec(compile(source, str(files / "b176-publication-adapter.py"), "exec"))
