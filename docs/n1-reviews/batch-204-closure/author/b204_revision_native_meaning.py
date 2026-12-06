"""Run revised literal cases without altering the original B204 native evidence."""
import json
from pathlib import Path

F = Path(__file__).parent
cases = json.loads((F / "b204-kanji-cases-review-v1.json").read_bytes())
pairs = sorted({tuple(sorted((target, other))) for target, others in cases["directGuards"].items() for other in others})
assert len(pairs) == 70
harness = (F / "b203_native_meaning.kt").read_text("utf-8")
start, end = harness.index("    val pairs = "), harness.index("    val neutral = ")
literal = ",\n        ".join(json.dumps(a, ensure_ascii=False) + " to " + json.dumps(b, ensure_ascii=False) for a, b in pairs)
harness = harness[:start] + "    val pairs = listOf(" + literal + ")\n" + harness[end:]
harness = harness.replace("B203", "B204")
harness_path = F / "b204_revision_native_meaning.kt"
assert not harness_path.exists()
harness_path.write_text(harness, "utf-8", newline="\n")
source = (F / "b203_native_meaning.py").read_text("utf-8")
for before, after in (
    ('OUT = F / "b203-native-meaning"', 'OUT = F / "b204-review-native-meaning-broad-v1"'),
    ('harness_path = F / "b203_native_meaning.kt"', 'harness_path = F / "b204_revision_native_meaning.kt"'),
    ("Literal nine-pair expectations", "Literal70-pair expectations"),
):
    assert source.count(before) == 1, before
    source = source.replace(before, after)
effective = F / "b204-revision-native-meaning-effective.py"
assert not effective.exists()
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
