"""Use the accepted byte-exact package-aware publisher for B187."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b181_publish.py").read_text("utf-8")
source = source.replace("b181", "b187").replace("B181", "B187").replace("181", "187")
exec(compile(source, str(files / "b187-publication-adapter.py"), "exec"))
