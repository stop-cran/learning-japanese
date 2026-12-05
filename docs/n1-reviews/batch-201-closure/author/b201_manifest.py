"""Verify the exact committed B201 Git archive with the retained manifest checker."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b171_manifest_evidence.py").read_text("utf-8")
source = source.replace("B171", "B201").replace("batch-171-progress.json", "batch-201-progress.json")
source = source.replace("b171-manifest-", "b201-manifest-")
source = source.replace('["git",', '["git", "-c", "core.longpaths=true",')
exec(compile(source, str(F / "b201-manifest-effective.py"), "exec"))
