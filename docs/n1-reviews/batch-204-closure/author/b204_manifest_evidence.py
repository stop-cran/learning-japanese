"""Run the established exact-commit manifest audit for the B204 candidate."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b171_manifest_evidence.py").read_text("utf-8")
source = source.replace("B171", "B204").replace("batch-171-progress.json", "batch-204-progress.json")
source = source.replace("b171-manifest-", "b204-manifest-")
source = source.replace('["git",', '["git", "-c", "core.longpaths=true",')
source = source.replace('out.write_text(', 'assert not out.exists(), out\nout.write_text(')
exec(compile(source, str(F / "b204-manifest-effective.py"), "exec"))
