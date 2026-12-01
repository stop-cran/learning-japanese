"""Run B179 gates with inspected readings, without changing frozen metadata."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b172_gates.py").read_text("utf-8").replace("b172", "b179").replace("batch-172", "batch-179").replace('"172"', '"179"')
old = 'verified_additions = {"挑": ["トウ", "たわ.める", "かか.げる"]}\nprobes = {"拒": ["ク"], "拙": ["セチ"], "挑": ["ジョウ"], "据": ["コ"]}'
assert source.count(old) == 1
source = source.replace(old, 'verified_additions = {"漆": ["シチ"]}\nprobes = {}')
source = source.replace(
    "Additional probes reflect secondary KANJIDIC/Wiktionary panels seen within Weblio, not the primary Daijisen or Kanjipedia inventory. They are conservative quiz sensitivity checks, not promoted metadata or learner claims.",
    "B179 uses actual inspected Kanjipedia inventories and Daijisen's 漆/シチ character reading. Complete pinned single-character word families are handled separately by the retained inventory functions. No speculative probes or changed frozen metadata.")
exec(compile(source, str(files / "b179-gates-effective.py"), "exec"))
