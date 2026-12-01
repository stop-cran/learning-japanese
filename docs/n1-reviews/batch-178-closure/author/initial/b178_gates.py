"""Run B178's bounded gates with precisely inspected extra character readings."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b172_gates.py").read_text("utf-8").replace("b172", "b178").replace("batch-172", "batch-178").replace('"172"', '"178"')
old = 'verified_additions = {"挑": ["トウ", "たわ.める", "かか.げる"]}\nprobes = {"拒": ["ク"], "拙": ["セチ"], "挑": ["ジョウ"], "据": ["コ"]}'
assert source.count(old) == 1
source = source.replace(old, 'verified_additions = {"泌": ["し.みる"], "洞": ["うつお", "うつほ"], "浸": ["か.す", "つ.ける", "し.みる", "つ.く"]}\nprobes = {}')
source = source.replace(
    "Additional probes reflect secondary KANJIDIC/Wiktionary panels seen within Weblio, not the primary Daijisen or Kanjipedia inventory. They are conservative quiz sensitivity checks, not promoted metadata or learner claims.",
    "B178 uses inspected Kanjipedia inventories plus rare pinned 泌みる/浸みる spellings, historical 洞 forms, and actual classical Daijisen 浸す/かす. No speculative probes or changed frozen metadata.")
exec(compile(source, str(files / "b178-gates-effective.py"), "exec"))
