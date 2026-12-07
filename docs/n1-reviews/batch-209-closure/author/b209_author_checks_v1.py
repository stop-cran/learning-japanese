"""Record first-draft readability scores and canonical checks without changing text."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b208_author_checks.py").read_text("utf-8")
for old, new in [
    ("32b499a12825a89c", "b1c0d0d1e058aff6"),
    ("b208-author-final-checks-v1", "b209-author-checks-v1"),
    ("b208-draft-v3", "b209-draft-v1"),
]:
    assert source.count(old) == 1
    source = source.replace(old, new)
exec(compile(source, str(F / "b209-author-checks-v1-effective.py"), "exec"))
