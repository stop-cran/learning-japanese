"""Use the established byte-exact, package-aware signed publisher for B182."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b181_publish.py").read_text("utf-8")
source = source.replace("b181", "b182").replace("B181", "B182").replace("181", "182")
exec(compile(source, str(files / "b182-publication-adapter.py"), "exec"))
