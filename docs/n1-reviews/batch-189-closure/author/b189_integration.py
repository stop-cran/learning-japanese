"""Recheck live main against B189's exact accepted runtime snapshot."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b188_integration.py").read_text("utf-8")
source = source.replace("b188", "b189").replace("B188", "B189").replace("batch-188", "batch-189")
exec(compile(source, str(files / "b189-integration-adapter.py"), "exec"))
