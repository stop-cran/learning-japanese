"""Prepare the inspected publisher; review closure still gates publication."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b196_publish.py").read_text("utf-8")
source = source.replace("b196", "b198").replace("B196", "B198")
source = source.replace("batch-196", "batch-198").replace("batch 196", "batch 198")
source = source.replace('"196"', '"198"')
exec(compile(source, str(files / "b198-publish-adapter.py"), "exec"))
