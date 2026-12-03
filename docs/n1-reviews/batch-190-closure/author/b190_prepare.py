"""Adapt the bounded source/stroke preparation without touching runtime paths."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b189_prepare.py").read_text("utf-8")
source = source.replace("b189", "b190").replace("B189", "B190").replace('"189"', '"190"')
source = source.replace('"completeFamiliesRead": 170', '"completeFamiliesRead": 151')
source = source.replace("The 170 complete initial families", "The 151 complete initial families")
before = '''new_no_match = {
    "芳しくない": "An inflection of the inspected adjective 芳しい, not asserted as a separate dictionary headword.",
}'''
assert source.count(before) == 1
source = source.replace(before, "new_no_match = {}")
assert "189" not in source and "170 complete" not in source
(files / "b190-prepare-effective.py").write_text(source, "utf-8", newline="\n")
exec(compile(source, str(files / "b190-prepare-effective.py"), "exec"))
