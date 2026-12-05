"""Run the unchanged readability checker on every B200 preview article."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b197_readability.py").read_text("utf-8").replace("b197", "b200").replace("B197", "B200")
exec(compile(source, str(F / "b200-readability-effective.py"), "exec"))
