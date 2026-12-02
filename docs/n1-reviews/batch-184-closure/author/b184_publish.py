"""Use the byte-exact, package-aware signed publisher for accepted B184."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b181_publish.py").read_text("utf-8")
source = source.replace("b181", "b184").replace("B181", "B184").replace("181", "184")
exec(compile(source, str(files / "b184-publication-adapter.py"), "exec"))
