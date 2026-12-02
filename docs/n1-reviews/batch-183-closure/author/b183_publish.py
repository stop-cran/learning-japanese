"""Use the byte-exact, package-aware signed publisher for accepted B183."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b181_publish.py").read_text("utf-8")
source = source.replace("b181", "b183").replace("B181", "B183").replace("181", "183")
exec(compile(source, str(files / "b183-publication-adapter.py"), "exec"))
