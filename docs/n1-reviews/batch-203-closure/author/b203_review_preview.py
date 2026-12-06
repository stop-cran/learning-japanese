"""Use the established renderer for the four review-revised articles only."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b203-author-final-preview-effective.py").read_text("utf-8")
assert source.count("paths = sorted(paths)") == 1
source = source.replace(
    "paths = sorted(paths)",
    'paths = sorted({"kanji/亮.md", "kanji/伽.md", "words/亮察.md", "words/五.md"})',
).replace("b203-author-final-preview", "b203-review-v1-preview")
source = source.replace("<strong>B203 draft</strong>", "<strong>B203 review edits</strong>")
effective = F / "b203-review-v1-preview-effective.py"
assert not effective.exists()
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"), {"__name__": "__main__", "__file__": str(effective)})
