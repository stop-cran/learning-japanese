"""Bind retained B189 proofs to current selectors and the exact 薫る mapping."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b187_proofs.py").read_text("utf-8")
source = source.replace("b187", "b189").replace("B187", "B189").replace("batch-187", "batch-189")
source = source.replace('"batch": 187', '"batch": 189')
before = '("翁", "肝", "選択肢")'
assert source.count(before) == 1
source = source.replace(before, '("船舶", "芳しい", "薫風")')
source = source.replace('"== 68"', '"== 54"').replace('"all 68"', '"all 54"')
source = source.replace('"twenty new words"', '"sixteen new words"')
before = '''    "耐": ("たえる", "耐える", "た.える"),
    "聴": ("聞く", "聴く", "き.く"),'''
assert source.count(before) == 1
source = source.replace(before, '''    "薫": ("香る", "薫る", "かお.る"),''')
before = "assert not report.errors and set(report.warnings) == expected_warnings, (report.errors, report.warnings)"
assert source.count(before) == 1
source = source.replace(before, '''
expected_components = {
    "舶": "白", "艇": "廷", "艦": "監", "芳": "方", "茎": None,
    "菌": "囷", "薪": "新", "薫": None, "藍": "監", "藤": "滕",
}
assert set(expected_components) == set(ledger["membership"])
expected_errors = set()
verified_structures = []
for ch, component in expected_components.items():
    fm, text = kc[ch]
    structure = ["compound", "phonetic-compound"] if ch == "薪" else ["phonetic-compound"]
    expected_tags = ["jlpt-n1", "grade-8", *structure]
    assert fm["tags"] == expected_tags and fm.get("phonetic") == component
    entry = ledger["sources"]["characterEntries"][ch]
    assert entry["url"] in text and entry["strokes"] == int(fm["strokes"])
    expected_errors.add(f"kanji/{ch}.md: tags {expected_tags}, expected prefix ['jlpt-n1', 'grade-8', 'structure-unclassified']")
    if component is not None:
        expected_errors.add(f"kanji/{ch}.md: unknown keys ['phonetic']")
    verified_structures.append({
        "kanji": ch, "tags": expected_tags, "phonetic": component,
        "source": entry["url"], "inspectedAccount": entry["note"],
        "disposition": "Retained lint's fixed structure-unclassified prefix and missing optional phonetic key conflict with the current format contract. Current validation passes. Independent linguistic review remains required.",
    })
assert len(report.errors) == len(expected_errors) == 18
assert set(report.errors) == expected_errors, (report.errors, expected_errors)
assert set(report.warnings) == expected_warnings, report.warnings
''')
before = '"verifiedLegacyAliasWarnings": verified_aliases,'
assert source.count(before) == 1
source = source.replace(before, before + ' "verifiedLegacyStructureErrors": verified_structures,')
exec(compile(source, str(files / "b189-proofs-adapter.py"), "exec"))
