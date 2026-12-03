"""Verify the committed B190 manifest and every runtime payload hash."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b171_manifest_evidence.py").read_text("utf-8")
source = source.replace("B171", "B190").replace("batch-171-progress.json", "batch-190-progress.json").replace("b171-manifest-", "b190-manifest-")
source = source.replace('["git", "-c", "core.longpaths=true",', '["git", "-c", "core.longpaths=true", "-c", "core.longpaths=true",')
exec(compile(source, str(files / "b190-manifest-effective.py"), "exec"))
