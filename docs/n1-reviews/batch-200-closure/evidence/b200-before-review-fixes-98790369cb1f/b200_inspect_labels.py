"""Retain the complete unfiltered option-label inventory for this B200 stage."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b199_inspect_labels.py").read_text("utf-8")
assert "b199" in source and "batch-199" in source
source = source.replace("b199", "b200").replace("batch-199", "batch-200")
exec(compile(source, str(files / "b200-inspect-labels-effective.py"), "exec"))
