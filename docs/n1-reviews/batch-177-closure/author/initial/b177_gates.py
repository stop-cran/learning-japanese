from pathlib import Path

files = Path(__file__).parent
source = (files / "b176_gates.py").read_text("utf-8").replace("b176", "b177").replace("B176", "B177")
source = source.replace("batch-176", "batch-177").replace('"176"', '"177"')
exec(compile(source, str(files / "b177-gates-adapter.py"), "exec"))
