"""Reproduce the four review-discovered fallback collisions with actual native code."""
import json
import sys
from pathlib import Path

F = Path(__file__).parent
pairs = [("匡", "整"), ("叡", "眼"), ("叡", "弁"), ("叡", "帝")]
harness = (F / "b204_native_meaning.kt").read_text("utf-8")
start, end = harness.index("    val pairs = "), harness.index("    val neutral = ")
literal = ", ".join(json.dumps(a, ensure_ascii=False) + " to " + json.dumps(b, ensure_ascii=False)
                    for a, b in pairs)
harness = harness[:start] + "    val pairs = listOf(" + literal + ")\n" + harness[end:]
harness = harness.replace('"土"', '"田"').replace('"犬"', '"水"')
target = F / "b204_review_meaning_probe.kt"
if target.exists():
    assert target.read_text("utf-8") == harness
else:
    target.write_text(harness, "utf-8", newline="\n")
source = (F / "b204-native-meaning-effective.py").read_text("utf-8")
for before, after in (
    ('OUT = F / "b204-native-meaning"', 'OUT = F / "b204-review-native-meaning-v1"'),
    ('F / "b204_native_meaning.kt"', 'F / "b204_review_meaning_probe.kt"'),
    ("Literal66-pair expectations", "Literal four-pair regression expectations"),
    ("inspected 土 and 犬", "inspected 田 and 水"),
):
    assert source.count(before) == 1, before
    source = source.replace(before, after)
effective = F / "b204-review-meaning-probe-effective.py"
if effective.exists():
    assert effective.read_text("utf-8") == source
else:
    effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"), {"__name__": "__main__", "__file__": str(effective)})
