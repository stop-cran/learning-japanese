"""Run B183 gates with the actual Kanjipedia and spelling-boundary inventories."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b172_gates.py").read_text("utf-8")
source = source.replace("b172", "b183").replace("batch-172", "batch-183").replace('"172"', '"183"')
old = 'verified_additions = {"挑": ["トウ", "たわ.める", "かか.げる"]}\nprobes = {"拒": ["ク"], "拙": ["セチ"], "挑": ["ジョウ"], "据": ["コ"]}'
assert source.count(old) == 1
source = source.replace(old, 'verified_additions = ledger["sources"]["readingSafetyAdditions"]\nprobes = {}')
source = source.replace('row["on"] + row["kun"]',
                        'row["readings"] + row.get("additionalOutsideTable", [])')
source = source.replace(
    "Additional probes reflect secondary KANJIDIC/Wiktionary panels seen within Weblio, not the primary Daijisen or Kanjipedia inventory. They are conservative quiz sensitivity checks, not promoted metadata or learner claims.",
    "B183 uses the ten actual Kanjipedia inventories plus explicit source-backed okurigana boundaries, including 盟う/ちかう and 矯/いつわる. Additional dictionary readings are safety inventory, not changes to frozen metadata.")
source = source.replace('"verifiedJitsuAdditions": verified_additions',
                        '"verifiedOkuriganaAdditions": verified_additions')
source = source.replace('members = ledger["membership"]',
                        'assert ledger["batch"] == "183"\nmembers = ledger["membership"]')
exec(compile(source, str(files / "b183-gates-effective.py"), "exec"))
