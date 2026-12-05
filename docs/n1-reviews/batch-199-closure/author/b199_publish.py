"""Prepare the inspected B199 publisher; review closure still gates publication."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b196_publish.py").read_text("utf-8")
source = source.replace("b196", "b199").replace("B196", "B199")
source = source.replace("batch-196", "batch-199").replace("batch 196", "batch 199")
source = source.replace('"196"', '"199"')
exec(compile(source, str(files / "b199-publish-adapter.py"), "exec"))
