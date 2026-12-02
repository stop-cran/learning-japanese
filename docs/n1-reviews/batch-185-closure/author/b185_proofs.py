"""Bind the retained proof helpers to B185's exact candidate and source bytes."""
import hashlib
from pathlib import Path

files = Path(__file__).parent
expected = {
    "Words.kt": "bc809b348125c56d88ee454965ac316c76d2091e35cd25631d082569fb36c311",
    "QuizBuilder.kt": "c3208d21958b053becfbb90fef78877f2ad67caf87b97924ee4f633c0e4c91ee",
    "KanjiReadings.kt": "0632fcbb014d8644fcf1ab8fe0bd7b22d89df70a4b6e3c4d0838b129f76e4d74",
}
for name, digest in expected.items():
    payload = (files / ("b183-native-" + name)).read_bytes()
    assert hashlib.sha256(payload).hexdigest() == digest, name
    target = files / ("b185-native-" + name)
    if target.exists():
        assert target.read_bytes() == payload, name
    else:
        target.write_bytes(payload)
receipt = files / "b185-native-source.json"
if not receipt.exists():
    receipt.write_bytes((files / "b183-native-source.json").read_bytes())
source = (files / "b183_proofs.py").read_text("utf-8")
source = source.replace("b183", "b185").replace("B183", "B185").replace("batch-183", "batch-185")
source = source.replace('"batch": 183', '"batch": 185')
assert source.count('("眼", "開眼", "皇子")') == 1
source = source.replace('("眼", "開眼", "皇子")', '("竜", "粘土", "名簿")')
source = source.replace('"== 69"', '"== 68"').replace('"all 69"', '"all 68"')
needle = 'exec(compile(source, str(files / f"b185-{kind}-adapter.py"), "exec"))'
assert source.count(needle) == 1
source = source.replace(needle, '''
if kind == "local":
    old = "assert not report.errors and not report.warnings, (report.errors, report.warnings)"
    assert source.count(old) == 1
    source = source.replace(old, """
expected_warning = "kanji/箇.md: カ example 個所 does not declare 箇 in kanji:"
assert not report.errors and report.warnings == [expected_warning], (report.errors, report.warnings)
import sys
import xml.etree.ElementTree as ET
sys.path.insert(0, str(root / "tools"))
from audit_n1_batch import support_spelling, teachable_lexical_pair
alias = next(row for row in ledger["supportMappings"]
             if row["kanji"] == "箇" and row["article"] == "words/個所.md")
assert alias["spelling"] == "箇所" and alias["senseNumbers"] == [1, 2]
assert alias["entryIds"] == ["1590250"] and not alias["recognitionOnly"]
meta, body = wc["個所"]
assert meta["word"] == "個所" and meta["reading"] == "かしょ" and meta["jlpt"] == "2"
assert meta["kanji"] == ["個", "所"]
entry = next(e for e in ET.parse(root / "docs/n1-sources/batch-185-jmdict.xml").getroot()
             if e.findtext("ent_seq") == "1590250")
assert support_spelling(alias, meta, body, "箇", [entry]) == "箇所"
assert all(teachable_lexical_pair(entry, form, "かしょ", sense)
           for form in ("個所", "箇所") for sense in (1, 2))
assert "[箇所](../words/個所.md) かしょ" in kc["箇"][1]
""")
    source = source.replace(
        '"newArticleLintWarnings": report.warnings,',
        '"newArticleLintWarnings": report.warnings, "explainedLegacyPrimarySpellingWarnings": '
        '[{"warning": expected_warning, "evidence": "Exact alternate/shared-sense mapping validated independently; primary N2 identity and kanji array preserved."}],')
(files / f"b185-{kind}-effective.py").write_text(source, "utf-8", newline="\\n")
exec(compile(source, str(files / f"b185-{kind}-adapter.py"), "exec"))
''')
exec(compile(source, str(files / "b185-proofs-adapter.py"), "exec"))
