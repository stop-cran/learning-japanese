"""Capture the next five-row source window without declaring teaching selected."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b209-research-effective.py").read_text("utf-8")
changes = [
    ("48921d4f1b586fd53e14c2e9c91a31f3487a2a3f", "5bb77c76a45629d2f11dc3ac1ba9dcf2b7f90873", 1),
    ('MEMBERS = list("怜恕悌惇惟惣慧")', 'MEMBERS = list("捷捺敦斐於")', 1),
    ("b209", "b210", 2),
    ('base["absent"] == 157', 'base["absent"] == 152', 1),
    ('F / "b208-issue-receipt.json"', 'F / "b209-issue-receipt.json"', 1),
    ('F / "b208-verified-48921d4f1b58.json"', 'F / "b209-verified-5bb77c76a456.json"', 1),
    ("word_count == 5824", "word_count == 5829", 1),
    ('"delivered": 1071, "remaining": 157', '"delivered": 1076, "remaining": 152', 1),
]
for before, after, count in changes:
    assert source.count(before) == count, (before, source.count(before))
    source = source.replace(before, after)
effective = F / "b210-research-effective.py"
assert not effective.exists()
compile(source, str(effective), "exec")
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
