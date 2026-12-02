"""Use the byte-exact, package-aware signed publisher after B185 acceptance."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b181_publish.py").read_text("utf-8")
source = source.replace("b181", "b185").replace("B181", "B185").replace("181", "185")
exec(compile(source, str(files / "b185-publication-adapter.py"), "exec"))
