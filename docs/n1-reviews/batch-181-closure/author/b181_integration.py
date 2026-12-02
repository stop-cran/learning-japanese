"""Recheck the reviewed B181 tree against unchanged live main."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b175_integration.py").read_text("utf-8")
source = source.replace("b175", "b181").replace("B175", "B181").replace("batch-175", "batch-181")
assert source.count("followup-snapshot") == 1
source = source.replace("followup-snapshot", "final2-snapshot")
assert source.count("len(paths) == 45") == 1
source = source.replace("len(paths) == 45", "len(paths) == 57")
assert source.count("counts[upstream] == 768 and counts[head] == 778") == 1
source = source.replace("counts[upstream] == 768 and counts[head] == 778",
                        "counts[upstream] == 828 and counts[head] == 838")
source = source.replace('["git", "-c", "core.quotepath=false", *args]',
                        '["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false", *args]')
exec(compile(source, str(files / "b181-integration-effective.py"), "exec"))
