"""Reuse the exact GFM/link-check renderer, leaving its shared stylesheet intact."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b209-checkpoint-render-effective.py").read_text("utf-8")
source = source.replace("B209", "B210").replace("b209", "b210")
target = F / "b210-checkpoint-render-effective.py"
assert not target.exists()
compile(source, str(target), "exec")
target.write_bytes(source.encode())
exec(compile(source, str(target), "exec"))
