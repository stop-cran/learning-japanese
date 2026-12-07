"""Preserve the first Type witness and prepare the narrower, explicit shape cue."""
from pathlib import Path

F = Path(__file__).parent
old = (F / "b207_type_cues.py").read_text("utf-8")
assert old.count('"b207-native-type"') == 1
assert old.count('"石 at the bottom"') == 1
new = old.replace('"b207-native-type"', '"b207-native-type-v2"')
new = new.replace('"石 at the bottom"', '"山 above 石"')
path = F / "b207_type_cues_v2.py"
assert not path.exists()
path.write_text(new, "utf-8", newline="\n")
print("Prepared the explicit 山 above 石 cue; the prior 18-case Type witness remains intact.")
