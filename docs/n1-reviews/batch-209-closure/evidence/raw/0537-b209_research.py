"""Capture the next bounded name-use window without selecting learner content."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b208-research-effective.py").read_text("utf-8")
changes = [
    ("b92566a40be1f223926e4826bd22bdc2ac0b3c2a", "48921d4f1b586fd53e14c2e9c91a31f3487a2a3f", 1),
    ('MEMBERS = list("巴巽庄弘彦彪彬")', 'MEMBERS = list("怜恕悌惇惟惣慧")', 1),
    ("b208", "b209", 2),
    ('base["absent"] == 163', 'base["absent"] == 157', 1),
    ('F / "b207-issue-receipt.json"', 'F / "b208-issue-receipt.json"', 1),
    ('F / "b207-verified-b92566a40be1.json"', 'F / "b208-verified-48921d4f1b58.json"', 1),
    ("word_count == 5818", "word_count == 5824", 1),
    ('"delivered": 1065, "remaining": 163', '"delivered": 1071, "remaining": 157', 1),
    (
        '''"earlierUnresolvedRows": {
        "侃": "Prior lexical/constituent constraint; no new final disposition.",
        "侑": "Prior lexical/constituent constraint; no new final disposition.",
        "勺": "Later shipped-stack priority candidate remains unaccepted; no global impossibility claim.",
        "只": "Later reverse-reading priority candidates remain unaccepted; sparse-pool limitations remain.",
    },''',
        '''"earlierUnresolvedRows": [
        row for row in base["remainingRows"]
        if row["sourceRow"] < source[MEMBERS[0]]["sourceRow"]
    ],
    "earlierRowsScope": "Earlier rows remain undelivered; this capture does not revisit their historical dispositions.",''',
        1,
    ),
]
for before, after, count in changes:
    assert source.count(before) == count, (before, source.count(before))
    source = source.replace(before, after)
effective = F / "b209-research-effective.py"
assert not effective.exists()
compile(source, str(effective), "exec")
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
