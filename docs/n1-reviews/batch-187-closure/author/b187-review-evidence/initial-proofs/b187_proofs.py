"""Bind the retained proof machinery to B187 without prior batch exceptions."""
import hashlib
from pathlib import Path

files = Path(__file__).parent
expected = {
    "Words.kt": "bc809b348125c56d88ee454965ac316c76d2091e35cd25631d082569fb36c311",
    "QuizBuilder.kt": "c3208d21958b053becfbb90fef78877f2ad67caf87b97924ee4f633c0e4c91ee",
    "KanjiReadings.kt": "0632fcbb014d8644fcf1ab8fe0bd7b22d89df70a4b6e3c4d0838b129f76e4d74",
}
for name, digest in expected.items():
    assert hashlib.sha256((files / ("b187-native-" + name)).read_bytes()).hexdigest() == digest
assert (files / "b187-native-source.json").exists()
source = (files / "b183_proofs.py").read_text("utf-8")
source = source.replace("b183", "b187").replace("B183", "B187").replace("batch-183", "batch-187")
source = source.replace('"batch": 183', '"batch": 187')
assert source.count('("眼", "開眼", "皇子")') == 1
source = source.replace('("眼", "開眼", "皇子")', '("翁", "肝", "選択肢")')
source = source.replace('"== 69"', '"== 68"').replace('"all 69"', '"all 68"')
source = source.replace('"eighteen new words"', '"twenty new words"')
needle = 'exec(compile(source, str(files / f"b187-{kind}-adapter.py"), "exec"))'
assert source.count(needle) == 1
alias_check = '''
if kind == "local":
    assertion = "assert not report.errors and not report.warnings, (report.errors, report.warnings)"
    assert source.count(assertion) == 1
    verified = """
import sys
import xml.etree.ElementTree as ET
sys.path.insert(0, str(root / "tools"))
from audit_n1_batch import support_spelling, teachable_lexical_pair
expected_aliases = {
    "耐": ("たえる", "耐える", "た.える"),
    "聴": ("聞く", "聴く", "き.く"),
}
expected_warnings = {
    f"kanji/{ch}.md: {raw} example {word} does not declare {ch} in kanji:"
    for ch, (word, spelling, raw) in expected_aliases.items()
}
assert not report.errors and set(report.warnings) == expected_warnings, (report.errors, report.warnings)
families = {entry.findtext("ent_seq"): entry for entry in
            ET.parse(root / "docs/n1-sources/batch-187-jmdict.xml").getroot()}
verified_aliases = []
for ch, (word, spelling, raw) in expected_aliases.items():
    matches = [row for row in ledger["supportMappings"]
               if row["kanji"] == ch and row["article"] == f"words/{word}.md"]
    assert len(matches) == 1
    row = matches[0]
    fm, text = wc[word]
    assert ch not in fm["kanji"] and row["spelling"] == spelling
    entries = [families[eid] for eid in row["entryIds"]]
    assert support_spelling(row, fm, text, ch, entries) == spelling
    assert all(any(teachable_lexical_pair(entry, spelling, fm["reading"], sense)
                   for entry in entries) for sense in row["senseNumbers"])
    assert any(decision["kanji"] == ch and decision["reading"] == raw
               and decision["selected"] and decision["article"] == row["article"]
               for decision in ledger["readingDispositions"])
    assert f"(../kanji/{ch}.md)" in text
    assert f"(../words/{word}.md)" in kc[ch][1]
    verified_aliases.append({
        "kanji": ch, "word": word, "spelling": spelling,
        "entryIds": row["entryIds"], "senseNumbers": row["senseNumbers"],
        "primaryKanjiArrayPreserved": fm["kanji"],
        "reason": "The legacy lint only checks the primary array; the current auditor accepts explicit source-verified alternate mappings."
    })
"""
    source = source.replace(assertion, verified)
    source = source.replace('"newArticleLintWarnings": report.warnings,',
                            '"newArticleLintWarnings": report.warnings, "verifiedLegacyAliasWarnings": verified_aliases,')
    source = source.replace('"newWarnings": len(report.warnings),',
                            '"newWarnings": len(report.warnings), "verifiedLegacyAliasWarnings": len(verified_aliases),')
'''
source = source.replace(needle, alias_check + "\n" + needle)
assert source.count(needle) == 1
source = source.replace(needle,
    '(files / f"b187-{kind}-effective.py").write_text(source, "utf-8", newline="\\n")\n' + needle)
exec(compile(source, str(files / "b187-proofs-adapter.py"), "exec"))
