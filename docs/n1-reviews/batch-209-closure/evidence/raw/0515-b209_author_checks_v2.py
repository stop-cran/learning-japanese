"""Bind fresh readability and canonical checks to the corrected author snapshot."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b208_author_checks.py").read_text("utf-8")
for old, new in [
    ("32b499a12825a89c", "e9f820e791a54c52"),
    ("b208-author-final-checks-v1", "b209-author-checks-v2"),
    ("b208-draft-v3", "b209-draft-v2"),
]:
    assert source.count(old) == 1
    source = source.replace(old, new)
exec(compile(source, str(F / "b209-author-checks-v2-effective.py"), "exec"))
