"""Verify every committed B191 runtime payload against its manifest."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b171_manifest_evidence.py").read_text("utf-8")
source = source.replace("B171", "B191").replace("batch-171-progress.json", "batch-191-progress.json")
source = source.replace("b171-manifest-", "b191-manifest-")
source = source.replace('["git",', '["git", "-c", "core.longpaths=true",')
exec(compile(source, str(files / "b191-manifest-effective.py"), "exec"))
