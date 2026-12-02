"""Expand the B188 evidence packet and generate pinned strokes off runtime."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b187_prepare.py").read_text("utf-8")
source = source.replace("b187", "b188").replace("B187", "B188").replace('"187"', '"188"')


def replace(before, after):
    global source
    assert source.count(before) == 1, before
    source = source.replace(before, after, 1)


replace('allowed_no_match.add("耐震工事")',
        'allowed_no_match.update({"胎む", "舗く"})')
replace('"completeFamiliesRead": 226', '"completeFamiliesRead": 225')
replace('"newNoMatch": {"耐震工事": "No exact headword in the pin. The author-written example combines 耐震 and 工事; both complete constituent families are included. No standalone JMdict entry or source quotation is claimed."}',
        '"newNoMatch": {form: "No exact spelling in this pin; the independently inspected Kanjipedia lexical entry supplies recognition evidence. Not selected support and not proof of nonexistence." for form in sorted(no_match - allowed_no_match.intersection(previous["requestedForms"]))}')
replace('"The226 complete initial families were inspected; added families still require full reads. "',
        '"The225 complete initial families were inspected; added families still require full reads. "')
effective = files / "b188-prepare-effective.py"
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
