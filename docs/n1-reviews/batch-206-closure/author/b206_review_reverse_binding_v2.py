"""Include the observed retained 春 body change in the carried-input binding."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b206-review-reverse-words-effective.py").read_text("utf-8")
for before, after in (
    ('OUT = F / "b206-carried-reverse-word-review"',
     'OUT = F / "b206-carried-reverse-word-review-v2"'),
    ('assert set(changed) == {f"kanji/{c}.md" for c in "奎嬉孟宏宥"} | {"words/宏壮.md"}',
     'assert set(changed) == {f"kanji/{c}.md" for c in "奎嬉孟宏宥春"} | {"words/宏壮.md"}'),
    ('"changedProseSinceOriginalInput": changed', '"changedArticleBytesSinceOriginalInput": changed'),
    ("Five new kanji differ from the original draft, and 宏壮 now has one extra Meaning exclusion.",
     "Five new kanji and retained 春 differ from the original draft, and 宏壮 now has one extra Meaning exclusion. The prior failed helper omitted 春 from its raw-file changed-set assertion; all7862 consumed fields had already matched."),
):
    assert source.count(before) == 1, before
    source = source.replace(before, after)
target = F / "b206-review-reverse-words-effective-v2.py"
assert not target.exists()
target.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(target), "exec"))
