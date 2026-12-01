"""Verify exact committed B173 manifest bytes using the retained archive check."""
from pathlib import Path
files = Path(__file__).parent
source = (files / "b171_manifest_evidence.py").read_text("utf-8")
assert source.count("batch-171-progress.json") == 1 and source.count("b171-manifest-") == 1
source = source.replace("B171", "B173").replace("batch-171-progress.json", "batch-173-progress.json")
source = source.replace("b171-manifest-", "b173-manifest-")
exec(compile(source, str(files / "b171_manifest_evidence.py"), "exec"))
