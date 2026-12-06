"""Prepare byte-exact B206 input custody without acceptance or publication."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b205_initial_custody.py").read_text("utf-8")
for before, after in (
    ("B205", "B206"), ("b205", "b206"), ("batch-205", "batch-206"),
    ("1319c8e35ea327d6c9742c0a6ca7d9d3b1a875b1", "27f0c05ca057d1db4e4dd7b48db6dc40bda6da3e"),
    ("1319c8e35ea3", "27f0c05ca057"),
):
    source = source.replace(before, after)
assert "1319c8" not in source
exec(compile(source, str(F / "b206-initial-custody-adapter.py"), "exec"))
