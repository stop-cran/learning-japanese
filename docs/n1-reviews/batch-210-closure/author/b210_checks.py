"""Run the established, explicitly bounded B210 gates and reader previews."""
from pathlib import Path
import sys

F = Path(__file__).parent
assert sys.argv[1] in ("gates", "reverse", "preview", "capture")
source = (F / "b206_checks.py").read_text("utf-8")
source = source.replace("b206", "b210").replace("B206", "B210")
source = source.replace("batch-206", "batch-210").replace('"206"', '"210"')
exec(compile(source, str(F / "b210-checks-effective.py"), "exec"))
