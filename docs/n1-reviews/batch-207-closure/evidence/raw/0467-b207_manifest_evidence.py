from pathlib import Path

F = Path(__file__).parent
source = (F / "b206_manifest_evidence.py").read_text("utf-8")
source = source.replace("b206", "b207").replace("B206", "B207").replace("batch-206", "batch-207")
exec(compile(source, str(F / "b207-manifest-effective.py"), "exec"))
