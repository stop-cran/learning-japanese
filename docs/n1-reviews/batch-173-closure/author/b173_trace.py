"""Audit actual B173 model identities, serial execution and returned shared samples."""
from pathlib import Path
files = Path(__file__).parent
source = (files / "b171_trace.py").read_text("utf-8")
assert source.count("b171-panel-state.json") == 1 and source.count("b171-review-runs") == 1
source = source.replace("b171-panel-state.json", "b173-panel-state.json").replace("b171-review-runs", "b173-review-runs")
exec(compile(source, str(files / "b171_trace.py"), "exec"))
