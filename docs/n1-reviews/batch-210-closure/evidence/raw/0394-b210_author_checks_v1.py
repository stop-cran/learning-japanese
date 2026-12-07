"""Run the established readability and canonical checks on B210's first draft."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b209_author_checks_v4.py").read_text("utf-8")
for old, new in [
    ("dd8ea675258e6a6f", "3a0e90dc16ea15ec"),
    ("b209-author-checks-v4", "b210-author-checks-v1"),
    ("b209-draft-v4", "b210-draft-v1"),
    ("len(articles) == 17", "len(articles) == 18"),
]:
    assert source.count(old) == 1, old
    source = source.replace(old, new)
effective = F / "b210-author-checks-v1-effective.py"
assert not effective.exists()
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
