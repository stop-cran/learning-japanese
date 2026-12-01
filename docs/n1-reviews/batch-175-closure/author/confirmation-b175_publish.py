"""Use the exact signed publication and indexed-package checks for B175."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b174_publish.py").read_text("utf-8")
source = source.replace("b174", "b175").replace("B174", "B175")
source = source.replace("batch-174", "batch-175").replace("batch 174", "batch 175")
source = source.replace('"174"', '"175"')
assert "174" not in source
exec(compile(source, str(files / "b175-publication-adapter.py"), "exec"))
