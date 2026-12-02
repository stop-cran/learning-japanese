"""Use the retained gates with B187's inspected supplemental inventories."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b183_gates.py").read_text("utf-8")
source = source.replace("b183", "b187").replace("B183", "B187").replace("batch-183", "batch-187")
source = source.replace('"183"', '"187"')
before = (
    "B187 uses the ten actual Kanjipedia inventories plus explicit source-backed okurigana boundaries, "
    "including 盟う/ちかう and 矯/いつわる. Additional dictionary readings are safety inventory, "
    "not changes to frozen metadata."
)
assert source.count(before) == 1
source = source.replace(before, (
    "B187 uses ten actual Kanjipedia reading inventories and complete pinned families, "
    "including 肢/あし and the separate 肥 native words. Additional readings are "
    "quiz-safety inventory, not altered frozen metadata or frequency claims."
))
exec(compile(source, str(files / "b187-gates-adapter.py"), "exec"))
