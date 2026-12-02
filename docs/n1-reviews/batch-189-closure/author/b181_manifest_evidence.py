"""Verify the committed B181 manifest and every runtime payload hash."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b171_manifest_evidence.py").read_text("utf-8")
source = source.replace("B171", "B181").replace("batch-171-progress.json", "batch-181-progress.json").replace("b171-manifest-", "b181-manifest-")
source = source.replace('["git",', '["git", "-c", "core.longpaths=true",')
exec(compile(source, str(files / "b181-manifest-effective.py"), "exec"))
