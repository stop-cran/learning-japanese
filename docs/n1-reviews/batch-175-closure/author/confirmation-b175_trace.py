from pathlib import Path

files = Path(__file__).parent
source = (files / "b173_trace.py").read_text("utf-8")
source = source.replace('"b173-panel-state.json"', '"b175-panel-state.json"').replace('"b173-review-runs"', '"b175-review-runs"')
exec(compile(source, str(files / "b175-trace-adapter.py"), "exec"))
