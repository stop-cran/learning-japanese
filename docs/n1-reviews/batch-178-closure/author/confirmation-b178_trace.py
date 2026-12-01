from pathlib import Path

files = Path(__file__).parent
source = (files / "b177_trace.py").read_text("utf-8").replace("b177", "b178").replace("B177", "B178")
exec(compile(source, str(files / "b178-trace-adapter.py"), "exec"))
