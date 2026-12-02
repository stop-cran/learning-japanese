"""Re-derive B182 membership and reviewed runtime against fresh main."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b175_integration.py").read_text("utf-8")
source = source.replace("b175", "b182").replace("B175", "B182").replace("batch-175", "batch-182")
assert source.count("len(paths) == 45") == 1
source = source.replace("len(paths) == 45", "len(paths) == 57")
assert source.count("counts[upstream] == 768 and counts[head] == 778") == 1
source = source.replace("counts[upstream] == 768 and counts[head] == 778",
                        "counts[upstream] == 838 and counts[head] == 848")
source = source.replace('["git", "-c", "core.quotepath=false", *args]',
                        '["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false", *args]')
exec(compile(source, str(files / "b182-integration-effective.py"), "exec"))
