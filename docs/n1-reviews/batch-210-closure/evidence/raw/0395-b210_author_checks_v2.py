"""Recheck the corrected draft, preserving inherited full-file lint failures."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b209_author_checks_v4.py").read_text("utf-8")
for old, new in [
    ("dd8ea675258e6a6f", "ae1dc7be3dcf87fb"),
    ("b209-author-checks-v4", "b210-author-checks-v2"),
    ("b209-draft-v4", "b210-draft-v2"),
    ("len(articles) == 17", "len(articles) == 18"),
]:
    assert source.count(old) == 1, old
    source = source.replace(old, new)
effective = F / "b210-author-checks-v2-effective.py"
assert not effective.exists()
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
