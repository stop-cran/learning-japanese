"""Use the retained gates with B189's exact supplemental reading inventories."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b183_gates.py").read_text("utf-8")
source = source.replace("b183", "b189").replace("B183", "B189").replace("batch-183", "batch-189")
source = source.replace('"183"', '"189"')
before = (
    "B189 uses the ten actual Kanjipedia inventories plus explicit source-backed okurigana boundaries, "
    "including 盟う/ちかう and 矯/いつわる. Additional dictionary readings are safety inventory, "
    "not changes to frozen metadata."
)
assert source.count(before) == 1
source = source.replace(before, (
    "B189 uses ten actual Kanjipedia inventories and complete pinned families, including "
    "archaic舶/つむ and explicit芳ばしい/こうばしい and薫く/たく boundaries. "
    "These protect reading options without altering frozen metadata or claiming frequency."
))
exec(compile(source, str(files / "b189-gates-adapter.py"), "exec"))
