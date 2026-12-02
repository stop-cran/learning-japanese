"""Use the retained bounded gates with B184's actual source inventory."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b183_gates.py").read_text("utf-8")
source = source.replace("b183", "b184").replace("B183", "B184").replace("batch-183", "batch-184")
source = source.replace('"183"', '"184"')
source = source.replace(
    "B184 uses the ten actual Kanjipedia inventories plus explicit source-backed okurigana boundaries, including 盟う/ちかう and 矯/いつわる. Additional dictionary readings are safety inventory, not changes to frozen metadata.",
    "B184 uses the ten actual Kanjipedia inventories and verified spelling boundaries. 祉/チ is a conservative safety inventory inferred from pinned 福祉/ふくち and 福/フク, not a fresh character-dictionary claim. Extra inventory does not change frozen metadata.")
exec(compile(source, str(files / "b184-gates-adapter.py"), "exec"))
