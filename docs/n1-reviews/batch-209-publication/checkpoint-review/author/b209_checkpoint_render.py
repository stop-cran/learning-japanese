"""Reuse the GFM checkpoint renderer and its prior responsive stylesheet."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b208_checkpoint_render.py").read_text("utf-8")
source = source.replace("B208", "B209").replace("b208", "b209")
source = source.replace("b209-author-v4-preview-effective.py",
                        "b208-author-v4-preview-effective.py")
target = F / "b209-checkpoint-render-effective.py"
assert not target.exists()
compile(source, str(target), "exec")
target.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(target), "exec"))
