"""Re-derive B186's reviewed runtime and exact source accounting against main."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b175_integration.py").read_text("utf-8")
source = source.replace("b175", "b186").replace("B175", "B186").replace("batch-175", "batch-186")
assert source.count("len(paths) == 45") == 1
source = source.replace("len(paths) == 45", "len(paths) == 61")
assert source.count("counts[upstream] == 768 and counts[head] == 778") == 1
source = source.replace("counts[upstream] == 768 and counts[head] == 778",
                        "counts[upstream] == 878 and counts[head] == 888")
source = source.replace('["git", "-c", "core.quotepath=false", *args]',
                        '["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false", *args]')
exec(compile(source, str(files / "b186-integration-effective.py"), "exec"))
