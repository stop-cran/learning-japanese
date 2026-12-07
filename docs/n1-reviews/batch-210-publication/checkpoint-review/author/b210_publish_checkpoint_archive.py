"""Sign and verify the checkpoint-only archive without changing runtime content."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b208_publish_checkpoint_archive.py").read_text("utf-8")
source = source.replace("B208", "B210").replace("b208", "b210").replace("batch-208", "batch-210")
exec(compile(source, str(F / "b210-checkpoint-archive-publisher-effective.py"), "exec"))
