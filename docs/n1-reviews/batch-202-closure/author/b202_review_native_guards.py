"""Replay the preserved B202 word pairs plus the independent review case."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b200_native_guards.py").read_text("utf-8")
changes = [
    ('"""Replay B200', '"""Replay B202 review'),
    ('OUT = F / "b200-native-guards"', 'OUT = F / "b202-review-native-guards"'),
    ('    compiler = OUT / "compiler"', '''    compiler = F / "b200-native-guards" / "compiler"
    assert (compiler / "command.json").exists(), "Expected the existing pinned compiler record"'''),
    ('b200-followup-decisions.json', 'b202-review-word-cases.json'),
    ('assert len(pairs) == 30', 'assert len(pairs) == len(set(pairs)) == 30'),
    ('"Rehashed retained immutable Android sources, not a fresh network retrieval.",',
     '''"Rehashed retained immutable Android sources, not a fresh network retrieval.",
            "The b200-witness string is an unchanged test entity marker; B202 content and inputs are independently bound.",
            "Twenty-nine original cases and one independent-review case come from a literal expected-pair file, not the exclusion declarations under test.",'''),
]
for before, after in changes:
    expected = 2 if before == "b200-followup-decisions.json" else 1
    assert source.count(before) == expected, (before, source.count(before))
    source = source.replace(before, after)
effective = F / "b202-review-native-guards-effective.py"
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
