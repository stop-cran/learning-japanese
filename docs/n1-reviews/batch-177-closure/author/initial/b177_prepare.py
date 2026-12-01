"""Prepare B177 off shipped paths, distinguishing inspected and discovery families."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b174_prepare.py").read_text("utf-8")
source = source.replace("b174", "b177").replace("B174", "B177").replace('"174"', '"177"')


def replace(old, new):
    global source
    assert source.count(old) == 1, old
    source = source.replace(old, new)


replace("BASE, MEMBERS, cards, words", "BASE, MEMBERS, REUSED, cards, words")
replace(
    'forms = set(previous["requestedForms"])',
    '''inspected = json.loads((files / "b177-evidence/applicable/selection.json").read_bytes())
generic = {"いる", "こう", "そう", "ない"}
forms = set(previous["requestedForms"]) - generic''')
replace('forms.update({"なぐる", "鈍感", "升"})',
        'forms.update(REUSED)\nforms.update(value[0] for value in REUSED.values())')
replace(
    'no_match = {k for k, v in by_form.items() if not v}',
    '''for form in generic & set(by_form):
    by_form[form] = [eid for eid in by_form[form] if eid in inspected["entryIds"]]
no_match = {k for k, v in by_form.items() if not v}''')
replace(
    'assert {"敢う", "敢えず"} <= no_match <= {"敢う", "敢えず", "模擬面接"}, no_match',
    'allowed_no_match = {form for form, ids in previous["requestedForms"].items() if not ids}\n'
    'assert no_match <= allowed_no_match, no_match - allowed_no_match')
replace(
    'ids = sorted({eid for values in by_form.values() for eid in values}',
    'ids = sorted(set(inspected["entryIds"]) | {eid for values in by_form.values() for eid in values}')
replace(
    '"limits": "Candidate and comparison families. No-match forms are not asserted as dictionary headwords; "',
    '"previousInspection": inspected,\n'
    '    "limits": "106 scoped families previously inspected. Newly added families require complete reads. "\n'
    '              "The 199-family discovery packet is not claimed fully read. "\n'
    '              "Candidate and comparison families. No-match forms are not asserted as dictionary headwords; "')
replace('not in previous["entryIds"]', 'not in inspected["entryIds"]')
exec(compile(source, str(files / "b177-prepare-effective.py"), "exec"))
