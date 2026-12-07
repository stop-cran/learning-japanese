"""Retain the two-facet checkpoint review, model, serial and exact-draft gates."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b209_accept_checkpoint.py").read_text("utf-8")
source = source.replace("B209", "B210").replace("b209", "b210")
exec(compile(source, str(F / "b210-checkpoint-acceptance-effective.py"), "exec"))
