"""Use the retained bounded gates with B173's verified reading inventories."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b172_gates.py").read_text("utf-8")
source = source.replace("b172", "b173").replace("batch-172", "batch-173").replace('"172"', '"173"')
old = 'verified_additions = {"挑": ["トウ", "たわ.める", "かか.げる"]}\nprobes = {"拒": ["ク"], "拙": ["セチ"], "挑": ["ジョウ"], "据": ["コ"]}'
assert source.count(old) == 1
source = source.replace(old, "verified_additions = {}\nprobes = {}")
old = "Additional probes reflect secondary KANJIDIC/Wiktionary panels seen within Weblio, not the primary Daijisen or Kanjipedia inventory. They are conservative quiz sensitivity checks, not promoted metadata or learner claims."
assert source.count(old) == 1
source = source.replace(old, "This batch supplies the inspected Kanjipedia inventories, including outside-table readings. No speculative secondary-source probes or changes to frozen metadata are added.")
exec(compile(source, str(files / "b173-gates-effective.py"), "exec"))
