"""Run the existing readability checks on all twenty corrected article scopes."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b208_author_checks_v2.py").read_text("utf-8")
for old, new in (
    ('VERSION = "8d4d521d814c8152"', 'VERSION = "8e254a4d5713b13a"'),
    ('"b208-author-final-checks-v2"', '"b208-review-checks-v5"'),
    ('"b208-draft-v4"', '"b208-draft-v5"'),
    ("assert len(articles) == 19", "assert len(articles) == 20"),
    ('F / "b208-canonical-v4.json"', 'F / "b208-draft-v5" / "canonical.json"'),
):
    assert source.count(old) == 1
    source = source.replace(old, new)
exec(compile(source, str(F / "b208-review-readability-effective.py"), "exec"))
