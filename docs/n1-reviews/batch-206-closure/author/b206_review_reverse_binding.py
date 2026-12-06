"""Rebind the carried reverse-reading execution after the narrow review fixes."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b206-final-reverse-words-effective.py").read_text("utf-8")
for before, after in (
    ('OUT = F / "b206-carried-reverse-word-v2"',
     'OUT = F / "b206-carried-reverse-word-review"'),
    ('assert set(changed) == {f"kanji/{c}.md" for c in "奎嬉孟宏宥"}',
     'assert set(changed) == {f"kanji/{c}.md" for c in "奎嬉孟宏宥"} | {"words/宏壮.md"}'),
    ("The five reading-table qualifications and 奎's sound-element prose differ from the original draft. All four word articles are byte-identical; consumed fields match, not all whole-article bytes.",
     "Five new kanji differ from the original draft, and 宏壮 now has one extra Meaning exclusion. All four word bodies are unchanged. Every reading-consumed field across all7862 records matches; neither full-article equality nor a fresh JVM execution is claimed."),
):
    assert source.count(before) == 1, before
    source = source.replace(before, after)
target = F / "b206-review-reverse-words-effective.py"
assert not target.exists()
target.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(target), "exec"))
