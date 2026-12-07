"""Freeze checks of the signed five-member candidate, preserving earlier runs."""
from pathlib import Path

F = Path(__file__).parent
snapshot = "b844f9b66ce9a01855f5dd07a466ca3d22f22e1e"
manifest_source = (F / "b171_manifest_evidence.py").read_text("utf-8")
manifest_source = manifest_source.replace("B171", "B209").replace("batch-171", "batch-209")
manifest_source = manifest_source.replace("b171-manifest-", "b209-manifest-")
manifest_source = manifest_source.replace('["git",', '["git", "-c", "core.longpaths=true",')
manifest_source = manifest_source.replace("out.write_text(", "assert not out.exists(), out\nout.write_text(")
manifest_script = F / "b209_manifest_evidence.py"
assert not manifest_script.exists()
manifest_script.write_text(manifest_source, "utf-8", newline="\n")
source = (F / "b207_freeze_checks.py").read_text("utf-8")
source = source.replace("b207", "b209").replace("B207", "B209").replace('"207"', '"209"')
source = source.replace("832e38bf973109d7bbac23b803214bafc272ffe8", snapshot)
source = source.replace("b9228b49c381aa1ddbd9478e49e4d9996cbe5420",
                        "48921d4f1b586fd53e14c2e9c91a31f3487a2a3f")
effective = F / "b209-freeze-effective.py"
assert not effective.exists()
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
