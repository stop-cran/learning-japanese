"""Adapt the inspected bounded gates, reverse diagnostic and GFM capture to B209."""
from pathlib import Path
import re
import sys

F = Path(__file__).parent
kind, label = sys.argv[1:3]
assert kind in ("gates", "reverse", "preview", "capture")
assert re.fullmatch("[a-z0-9-]+", label)
source = (F / "b206_checks.py").read_text("utf-8")
source = source.replace("b206", "b209").replace("B206", "B209")
source = source.replace("batch-206", "batch-209").replace('"206"', '"209"')
exec(compile(source, str(F / "b209-checks-effective.py"), "exec"))
