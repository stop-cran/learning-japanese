"""Run literal B202 word-choice cases through the retained real JVM selector."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b200_native_guards.py").read_text("utf-8")
changes = [
    ('"""Replay B200', '"""Replay B202'),
    ('OUT = F / "b200-native-guards"', 'OUT = F / "b202-native-guards"'),
    ('    compiler = OUT / "compiler"', '''    compiler = F / "b200-native-guards" / "compiler"
    assert (compiler / "command.json").exists(), "Expected the existing pinned compiler record"'''),
    ('b200-followup-decisions.json', 'b202-word-cases.json'),
    ('assert len(pairs) == 30', 'assert len(pairs) == len(set(pairs)) == 29'),
    ('Thirty hand-authored pair cases,', 'Twenty-nine hand-authored pair cases,'),
    ('"Rehashed retained immutable Android sources, not a fresh network retrieval.",',
     '''"Rehashed retained immutable Android sources, not a fresh network retrieval.",
            "The b200-witness string is an unchanged test entity marker; current B202 content and inputs are independently bound.",
            "Expected pairs come from a separate literal author-adjudicated case file, not from the exclusion declarations under test.",'''),
]
for before, after in changes:
    expected = 2 if before == "b200-followup-decisions.json" else 1
    assert source.count(before) == expected, (before, source.count(before))
    source = source.replace(before, after)
effective = F / "b202-native-guards-effective.py"
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
