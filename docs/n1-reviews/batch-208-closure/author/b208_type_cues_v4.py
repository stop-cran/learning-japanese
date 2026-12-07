"""Run the unchanged five-cue native probe against the final author manifest."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b208_type_cues_v3.py").read_text("utf-8")
assert source.count('"b208-native-type-v3"') == 1
source = source.replace('"b208-native-type-v3"', '"b208-native-type-v4"')
exec(compile(source, str(F / "b208-type-v4-effective.py"), "exec"))
