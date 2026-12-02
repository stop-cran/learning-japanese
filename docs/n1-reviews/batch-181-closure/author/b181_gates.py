"""Run B181 gates using the inspected character-reading inventories."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b172_gates.py").read_text("utf-8")
source = source.replace("b172", "b181").replace("batch-172", "batch-181").replace('"172"', '"181"')
old = 'verified_additions = {"挑": ["トウ", "たわ.める", "かか.げる"]}\nprobes = {"拒": ["ク"], "拙": ["セチ"], "挑": ["ジョウ"], "据": ["コ"]}'
assert source.count(old) == 1
source = source.replace(old, 'verified_additions = ledger["sources"]["readingSafetyAdditions"]\nprobes = {}')
source = source.replace(
    "Additional probes reflect secondary KANJIDIC/Wiktionary panels seen within Weblio, not the primary Daijisen or Kanjipedia inventory. They are conservative quiz sensitivity checks, not promoted metadata or learner claims.",
    "B181 uses the ten inspected Kanjipedia inventories and explicit source-backed okurigana additions: 獲る/とる, JMdict 2854609. The automatic JMdict inventory handles single-character headwords, so it cannot replace this extra list. These are safety-inventory readings, not additions to frozen metadata.")
source = source.replace('"verifiedJitsuAdditions": verified_additions', '"verifiedOkuriganaAdditions": verified_additions')
source = source.replace('members = ledger["membership"]', 'assert ledger["batch"] == "181"\nmembers = ledger["membership"]')
assert "batch-180" not in source and '"180"' not in source
exec(compile(source, str(files / "b181-gates-effective.py"), "exec"))
