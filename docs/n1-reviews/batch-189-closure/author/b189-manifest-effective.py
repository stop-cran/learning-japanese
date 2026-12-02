"""Verify the committed B189 manifest and every runtime payload hash."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b171_manifest_evidence.py").read_text("utf-8")
source = source.replace("B171", "B189").replace("batch-171-progress.json", "batch-189-progress.json").replace("b171-manifest-", "b189-manifest-")
source = source.replace('["git", "-c", "core.longpaths=true",', '["git", "-c", "core.longpaths=true", "-c", "core.longpaths=true",')
exec(compile(source, str(files / "b189-manifest-effective.py"), "exec"))
