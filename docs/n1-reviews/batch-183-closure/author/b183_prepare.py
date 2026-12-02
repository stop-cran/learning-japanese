"""Verify B183 references and freeze added complete families and pinned strokes."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b174_prepare.py").read_text("utf-8")
source = source.replace("b174", "b183").replace("B174", "B183").replace('"174"', '"183"')


def replace(old, new):
    global source
    assert source.count(old) == 1, old
    source = source.replace(old, new)


replace("from b183_content import ADDITIONAL_FORMS, ADDITIONAL_IDS, BASE, MEMBERS, cards, words",
        "from b183_content import ADDITIONAL_FORMS, ADDITIONAL_IDS, BASE, MEMBERS, REUSES, cards, words")
replace(
    'forms = set(previous["requestedForms"])',
    'forms = {form for form in previous["requestedForms"] if not form.startswith("rejected-reuse:")}')
replace(
    'forms.update({"なぐる", "鈍感", "升"})',
    '''forms.update(REUSES)
forms.update(row["spelling"] for row in REUSES.values())
for value in cards.values():
    for text, _ in value[7].values():
        forms.update(re.findall(r"&([ぁ-ヿ一-鿿]+)", text))''')
replace(
    'assert {"敢う", "敢えず"} <= no_match <= {"敢う", "敢えず", "模擬面接"}, no_match',
    'allowed_no_match = {form for form, ids in previous["requestedForms"].items() if not ids}\n'
    'assert no_match <= allowed_no_match, no_match - allowed_no_match')
replace(
    'ids = sorted({eid for values in by_form.values() for eid in values}',
    'ids = sorted(set(previous["entryIds"]) | {eid for values in by_form.values() for eid in values}')
replace(
    '"limits": "Candidate and comparison families. No-match forms are not asserted as dictionary headwords; "',
    '"previousInspection": {"completeFamiliesRead": 189, "boundedParts": 8},\n'
    '    "limits": "All 189 focused initial families were inspected; added families still require full reads. "\n'
    '              "Candidate and comparison families. No-match forms are not asserted as dictionary headwords; "')
source = source.replace('ensure_ascii=False, indent=2) + "\\n", "utf-8")',
                        'ensure_ascii=False, indent=2) + "\\n", "utf-8", newline="\\n")')
exec(compile(source, str(files / "b183-prepare-effective.py"), "exec"))
