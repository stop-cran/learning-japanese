from pathlib import Path

files = Path(__file__).parent
source = (files / "b173_manifest_evidence.py").read_text("utf-8")
source = source.replace('"B173"', '"B174"').replace('"batch-173-progress.json"', '"batch-174-progress.json"').replace('"b173-manifest-"', '"b174-manifest-"')
exec(compile(source, str(files / "b174-manifest-adapter.py"), "exec"))
