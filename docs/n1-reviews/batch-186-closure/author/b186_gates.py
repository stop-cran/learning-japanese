"""Bind the retained B186 gates to the inspected full reading inventories."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b183_gates.py").read_text("utf-8")
source = source.replace("b183", "b186").replace("B183", "B186").replace("batch-183", "batch-186")
source = source.replace('"183"', '"186"')
before = (
    "B186 uses the ten actual Kanjipedia inventories plus explicit source-backed okurigana boundaries, "
    "including 盟う/ちかう and 矯/いつわる. Additional dictionary readings are safety inventory, "
    "not changes to frozen metadata."
)
assert source.count(before) == 1
source = source.replace(before, (
    "B186 uses ten actual Kanjipedia inventories and complete pinned families, including "
    "rare 罷む/やむ, 糾う/あざなう and the distinct 紛れ/まぐれ family. "
    "Extra readings protect quiz sensitivity; they do not change frozen metadata, "
    "imply modern frequency or infer arbitrary character allocations."
))
exec(compile(source, str(files / "b186-gates-adapter.py"), "exec"))
