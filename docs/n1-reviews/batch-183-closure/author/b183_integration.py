"""Re-derive B183's exact reviewed runtime and source accounting against main."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b175_integration.py").read_text("utf-8")
source = source.replace("b175", "b183").replace("B175", "B183").replace("batch-175", "batch-183")
assert source.count("len(paths) == 45") == 1
source = source.replace("len(paths) == 45", "len(paths) == 62")
assert source.count("counts[upstream] == 768 and counts[head] == 778") == 1
source = source.replace("counts[upstream] == 768 and counts[head] == 778",
                        "counts[upstream] == 848 and counts[head] == 858")
source = source.replace('["git", "-c", "core.quotepath=false", *args]',
                        '["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false", *args]')
exec(compile(source, str(files / "b183-integration-effective.py"), "exec"))
