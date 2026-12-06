"""Reuse the actual parser/selector with a separate literal B204 case inventory."""
from pathlib import Path
import json

F = Path(__file__).parent
cases = json.loads((F / "b204-kanji-cases.json").read_bytes())
pairs = sorted({tuple(sorted((target, other)))
                for target, others in cases["directGuards"].items() for other in others})
assert len(pairs) == 66
harness = (F / "b203_native_meaning.kt").read_text("utf-8")
start, end = harness.index("    val pairs = "), harness.index("    val neutral = ")
literal = ",\n        ".join(json.dumps(a, ensure_ascii=False) + " to " +
                             json.dumps(b, ensure_ascii=False) for a, b in pairs)
harness = harness[:start] + "    val pairs = listOf(" + literal + ")\n" + harness[end:]
harness = harness.replace("B203", "B204")
harness_path = F / "b204_native_meaning.kt"
assert not harness_path.exists()
harness_path.write_text(harness, "utf-8", newline="\n")
source = (F / "b203_native_meaning.py").read_text("utf-8")
source = source.replace('OUT = F / "b203-native-meaning"', 'OUT = F / "b204-native-meaning"')
source = source.replace('harness_path = F / "b203_native_meaning.kt"',
                        'harness_path = F / "b204_native_meaning.kt"')
source = source.replace("Literal nine-pair expectations", "Literal66-pair expectations")
effective = F / "b204-native-meaning-effective.py"
assert not effective.exists()
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
