"""Use the retained bounded gates with B185's attributed source inventories."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b183_gates.py").read_text("utf-8")
source = source.replace("b183", "b185").replace("B183", "B185").replace("batch-183", "batch-185")
source = source.replace('"183"', '"185"')
before = (
    "B185 uses the ten actual Kanjipedia inventories plus explicit source-backed okurigana boundaries, "
    "including 盟う/ちかう and 矯/いつわる. Additional dictionary readings are safety inventory, "
    "not changes to frozen metadata."
)
assert source.count(before) == 1
source = source.replace(before, (
    "B185 uses the ten actual Kanjipedia inventories, pinned rare 箇/つ counter evidence, "
    "and explicitly attributed conservative 窮 probes from Weblio's Wiktionary panel, not Daijisen. "
    "Inventory repetitions do not prove modern lexical use. Extra readings do not change frozen "
    "metadata or establish independent character allocations from irregular whole-word readings."
))
source = source.replace('"verifiedOkuriganaAdditions": verified_additions',
                        '"attributedAdditionalSafetyInventory": verified_additions')
exec(compile(source, str(files / "b185-gates-adapter.py"), "exec"))
