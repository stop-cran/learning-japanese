"""Apply the inspected existing gate, reverse-port and GFM capture adapters to B208."""
from pathlib import Path
import re
import sys

F = Path(__file__).parent
kind, label = sys.argv[1:3]
assert kind in ("gates", "reverse", "preview", "capture")
assert re.fullmatch("[a-z0-9-]+", label)
source = (F / "b206_checks.py").read_text("utf-8")
source = source.replace("b206", "b208").replace("B206", "B208")
source = source.replace("batch-206", "batch-208").replace('"206"', '"208"')
exec(compile(source, str(F / "b208-checks-effective.py"), "exec"))
