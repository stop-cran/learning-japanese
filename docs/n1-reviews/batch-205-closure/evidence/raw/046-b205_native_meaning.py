"""Use the current source binding and literal B205 pairs with the retained replay."""
from pathlib import Path
import hashlib
import json

F = Path(__file__).parent
binding_path = F / "b205-native-source-preselection-v1" / "receipt.json"
binding = json.loads(binding_path.read_bytes())
cases = json.loads((F / "b205-kanji-cases.json").read_bytes())
pairs = sorted({tuple(sorted((target, other)))
                for target, others in cases["directGuards"].items() for other in others})
assert len(pairs) == 29
retained = {
    "FrontMatter.kt": F / "issue73-supported-integrity-1a6dd734e8ab" / "native-source" /
                     "android/core/src/main/kotlin/io/github/stopcran/kanji/core/content/FrontMatter.kt",
    "QuizBuilder.kt": F / "b203-native-QuizBuilder.kt",
}
for name, path in retained.items():
    current = (binding_path.parent / name).read_bytes()
    assert current == path.read_bytes()
    assert hashlib.sha256(current).hexdigest() == binding["bindings"][name]["sha256"]
harness = (F / "b203_native_meaning.kt").read_text("utf-8")
start, end = harness.index("    val pairs = "), harness.index("    val neutral = ")
literal = ",\n        ".join(json.dumps(a, ensure_ascii=False) + " to " +
                             json.dumps(b, ensure_ascii=False) for a, b in pairs)
harness = harness[:start] + "    val pairs = listOf(" + literal + ")\n" + harness[end:]
harness = harness.replace("B203", "B205")
harness_path = F / "b205_native_meaning.kt"
if harness_path.exists():
    assert harness_path.read_text("utf-8") == harness
else:
    harness_path.write_text(harness, "utf-8", newline="\n")
source = (F / "b203_native_meaning.py").read_text("utf-8")
changes = {
    'OUT = F / "b203-native-meaning"': 'OUT = F / "b205-native-meaning"',
    'harness_path = F / "b203_native_meaning.kt"': 'harness_path = F / "b205_native_meaning.kt"',
    '"androidRevision": "c253e650ab5bdab2ceb1d20d2f5183dd7f40aa07",':
        '"androidRevision": "fb79ecd86659cbb8f6e458aee1acbe6e85cc4f20",\n'
        '    "sourceBindingSha256": "' + hashlib.sha256(binding_path.read_bytes()).hexdigest() + '",',
    "Actual retained c253e650 FrontMatter and exact c253e650 QuizBuilder; only package/import relocation.":
        "Actual FrontMatter and QuizBuilder, freshly byte-bound to fb79ecd86659; only package/import relocation.",
    "Literal nine-pair expectations": "Literal29-pair author expectations",
}
for old, new in changes.items():
    assert source.count(old) == 1, old
    source = source.replace(old, new)
effective = F / "b205-native-meaning-effective.py"
if effective.exists():
    assert effective.read_text("utf-8") == source
else:
    effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
