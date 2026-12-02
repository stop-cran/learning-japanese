"""Use the retained gates with B188's inspected supplemental inventories."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b183_gates.py").read_text("utf-8")
source = source.replace("b183", "b188").replace("B183", "B188").replace("batch-183", "batch-188")
source = source.replace('"183"', '"188"')
before = (
    "B188 uses the ten actual Kanjipedia inventories plus explicit source-backed okurigana boundaries, "
    "including 盟う/ちかう and 矯/いつわる. Additional dictionary readings are safety inventory, "
    "not changes to frozen metadata."
)
assert source.count(before) == 1
source = source.replace(before, (
    "B188 uses ten actual Kanjipedia reading inventories and complete pinned families, "
    "including rare-spelling 胎む and source-only 腸 native words. Supplemental readings "
    "are quiz-safety inventory, not altered frozen metadata or frequency claims."
))
exec(compile(source, str(files / "b188-gates-adapter.py"), "exec"))
