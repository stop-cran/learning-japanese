from pathlib import Path

files = Path(__file__).parent
source = (files / "b171_manifest_evidence.py").read_text("utf-8")
source = source.replace("B171", "B179").replace("batch-171-progress.json", "batch-179-progress.json").replace("b171-manifest-", "b179-manifest-")
exec(compile(source, str(files / "b179-manifest-effective.py"), "exec"))
