"""Bind accepted B187 to unchanged main; stop for explicit integration if main moved."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b175_integration.py").read_text("utf-8")
source = source.replace("b175", "b187").replace("B175", "B187").replace("batch-175", "batch-187")
before = 'review = (files / "b187-review-runs" / "followup-snapshot").read_text("ascii").strip()'
assert source.count(before) == 1
source = source.replace(before, 'acceptance = json.loads((files / "b187-acceptance.json").read_bytes())\n'
                       'assert acceptance["actionableUnresolved"] == []\n'
                       'review = acceptance["snapshot"]')
assert source.count("len(paths) == 45") == 1
source = source.replace("len(paths) == 45", "len(paths) == 61")
before = "counts[upstream] == 768 and counts[head] == 778"
assert source.count(before) == 1
source = source.replace(before, "counts[upstream] == 888 and counts[head] == 898")
source = source.replace('["git", "-c", "core.quotepath=false", *args]',
                        '["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false", *args]')
exec(compile(source, str(files / "b187-integration-effective.py"), "exec"))
