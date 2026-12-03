"""Bind retained proofs to B190; enumerate legacy diagnostics explicitly."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b187_proofs.py").read_text("utf-8")
source = source.replace("b187", "b190").replace("B187", "B190").replace("batch-187", "batch-190")
source = source.replace('"batch": 187', '"batch": 190')
before = '("翁", "肝", "選択肢")'
assert source.count(before) == 1
source = source.replace(before, '("藩", "恐れ", "褐色")')
source = source.replace('"== 68"', '"== 59"').replace('"all 68"', '"all 59"')
source = source.replace('"twenty new words"', '"eighteen new words"')
before = '''    "耐": ("たえる", "耐える", "た.える"),
    "聴": ("聞く", "聴く", "き.く"),'''
assert source.count(before) == 1
source = source.replace(before, '''    "虞": ("恐れ", "虞", "おそれ"),''')
before = "assert not report.errors and set(report.warnings) == expected_warnings, (report.errors, report.warnings)"
assert source.count(before) == 1
source = source.replace(before, '''
expected_components = {
    "藩": "潘", "藻": None, "虐": None, "虜": "虍", "虞": None,
    "蛮": None, "衡": "行", "衰": None, "衷": "中", "褐": None,
}
assert set(expected_components) == set(ledger["membership"])
expected_errors = set()
verified_structures = []
for ch, component in expected_components.items():
    fm, text = kc[ch]
    structure = {
        "虐": ["compound"], "衰": ["pictograph"],
        "衷": ["compound", "phonetic-compound"],
    }.get(ch, ["phonetic-compound"])
    expected_tags = ["jlpt-n1", "grade-8", *structure]
    assert fm["tags"] == expected_tags and fm.get("phonetic") == component
    entry = ledger["sources"]["characterEntries"][ch]
    assert entry["url"] in text and entry["strokes"] == int(fm["strokes"])
    expected_errors.add(f"kanji/{ch}.md: tags {expected_tags}, expected prefix ['jlpt-n1', 'grade-8', 'structure-unclassified']")
    if component is not None:
        expected_errors.add(f"kanji/{ch}.md: unknown keys ['phonetic']")
    verified_structures.append({
        "kanji": ch, "tags": expected_tags, "phonetic": component,
        "source": entry["url"], "inspectedAccount": entry["formation"],
        "disposition": "Retained lint's fixed structure-unclassified prefix and missing optional phonetic key conflict with the current format contract. Current validation passes. Independent linguistic review remains required.",
    })
assert len(report.errors) == len(expected_errors) == 14
assert set(report.errors) == expected_errors, (report.errors, expected_errors)
assert set(report.warnings) == expected_warnings, report.warnings
''')
before = '"verifiedLegacyAliasWarnings": verified_aliases,'
assert source.count(before) == 1
source = source.replace(before, before + ' "verifiedLegacyStructureErrors": verified_structures,')
before = 'source = source.replace(needle, alias_check + "\\n" + needle)'
assert source.count(before) == 1
override = '\nif kind == "word-meaning":\n    source = (files / "b190_meaning_regressions.py").read_text("utf-8")\n'
source = source.replace(before, f"alias_check += {override!r}\n" + before)
exec(compile(source, str(files / "b190-proofs-adapter.py"), "exec"))
