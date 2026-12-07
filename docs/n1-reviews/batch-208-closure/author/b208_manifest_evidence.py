from pathlib import Path

F = Path(__file__).parent
source = (F / "b206_manifest_evidence.py").read_text("utf-8")
source = source.replace("b206", "b208").replace("B206", "B208").replace("batch-206", "batch-208")
exec(compile(source, str(F / "b208-manifest-effective.py"), "exec"))
