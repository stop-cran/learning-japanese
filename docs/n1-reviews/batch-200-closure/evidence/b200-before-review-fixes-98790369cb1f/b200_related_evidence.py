"""Extend only the exact lexical counterparts exposed by the first follow-up."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b200_overlap_evidence.py").read_text("utf-8")
source = source.replace('"b200-overlap-evidence"', '"b200-overlap-evidence-related"')
start, end = source.index("hypotheses = {"), source.index("forms = sorted(")
source = source[:start] + '''hypotheses = {
    "顧みる": ["論じる", "酌む", "かまう"],
}
''' + source[end:]
source = source.replace(
    "assert len(known) == 232",
    '''assert len(known) == 232
known.update(json.loads((files / "b200-overlap-evidence" / "inventory.json").read_bytes())["entryIds"])
assert len(known) == 266''',
)
effective = files / "b200-related-evidence-effective.py"
effective.write_text(source, encoding="utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
