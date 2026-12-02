"""Use the accepted byte-exact package-aware publisher for B186."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b181_publish.py").read_text("utf-8")
source = source.replace("b181", "b186").replace("B181", "B186").replace("181", "186")
exec(compile(source, str(files / "b186-publication-adapter.py"), "exec"))
