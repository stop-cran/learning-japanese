"""Publish accepted B189 with exact-SHA CI and public-package receipts."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b188_publish.py").read_text("utf-8")
source = source.replace("b188", "b189").replace("B188", "B189")
before = 'replace("181", "188")'
assert source.count(before) == 1
source = source.replace(before, 'replace("181", "189")')
source = source.replace("from b189_ci_run import discover_ci", "from b188_ci_run import discover_ci")
exec(compile(source, str(files / "b189-publication-wrapper.py"), "exec"))
