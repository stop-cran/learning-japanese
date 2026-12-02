"""Verify the exact committed B180 manifest and every runtime hash."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b171_manifest_evidence.py").read_text("utf-8")
source = source.replace("B171", "B180").replace("batch-171-progress.json", "batch-180-progress.json").replace("b171-manifest-", "b180-manifest-")
exec(compile(source, str(files / "b180-manifest-effective.py"), "exec"))
