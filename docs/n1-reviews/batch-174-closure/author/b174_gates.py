from pathlib import Path

files = Path(__file__).parent
source = (files / "b173_gates.py").read_text("utf-8")
source = source.replace('"b173"', '"b174"').replace('"batch-173"', '"batch-174"').replace('\'"173"\'', '\'"174"\'')
source = source.replace("b173-gates-effective.py", "b174-gates-effective.py")
exec(compile(source, str(files / "b174-gates-adapter.py"), "exec"))
