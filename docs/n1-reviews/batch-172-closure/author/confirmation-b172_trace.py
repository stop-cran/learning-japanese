"""Use the retained provenance audit against the independent B172 sessions."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b171_trace.py").read_text("utf-8")
assert source.count("b171-panel-state.json") == 1 and source.count("b171-review-runs") == 1
source = source.replace("b171-panel-state.json", "b172-panel-state.json").replace("b171-review-runs", "b172-review-runs")
exec(compile(source, str(files / "b171_trace.py"), "exec"))
