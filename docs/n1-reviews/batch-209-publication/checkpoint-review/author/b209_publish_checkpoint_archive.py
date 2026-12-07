"""Publish the accepted checkpoint archive with unchanged signed-release gates."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b208_publish_checkpoint_archive.py").read_text("utf-8")
source = source.replace("B208", "B209").replace("b208", "b209").replace("batch-208", "batch-209")
exec(compile(source, str(F / "b209-checkpoint-archive-publisher-effective.py"), "exec"))
