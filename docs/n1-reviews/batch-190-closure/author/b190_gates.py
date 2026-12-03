"""Use retained gates with B190's verified supplementary reading inventory."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b183_gates.py").read_text("utf-8")
source = source.replace("b183", "b190").replace("B183", "B190").replace("batch-183", "batch-190")
source = source.replace('"183"', '"190"')
before = (
    "B190 uses the ten actual Kanjipedia inventories plus explicit source-backed okurigana boundaries, "
    "including 盟う/ちかう and 矯/いつわる. Additional dictionary readings are safety inventory, "
    "not changes to frozen metadata."
)
assert source.count(before) == 1
source = source.replace(before, (
    "B190 uses ten actual Kanjipedia inventories plus complete pinned families, including "
    "虐める/いじめる and the distinct dark-indigo褐 readings. Supplemental readings protect "
    "choices without changing frozen metadata, declaring frequency or fabricating虞-written verbs."
))
exec(compile(source, str(files / "b190-gates-adapter.py"), "exec"))
