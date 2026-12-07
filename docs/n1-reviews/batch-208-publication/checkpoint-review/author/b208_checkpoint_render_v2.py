"""Freshly render the revised checkpoint without replacing the original captures."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b208_checkpoint_render.py").read_text("utf-8")
before = 'out = F / "b208-checkpoint-render"'
assert source.count(before) == 1
source = source.replace(before, 'out = F / "b208-checkpoint-render-v2"')
target = F / "b208-checkpoint-render-v2-effective.py"
assert not target.exists()
target.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(target), "exec"))
