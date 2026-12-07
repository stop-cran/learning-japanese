"""Capture complete families for a bounded next window, without selecting cards."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b206_research.py").read_text("utf-8")
changes = [
    ("20e595c19eafc868c33585278e17019ec2756234", "b92566a40be1f223926e4826bd22bdc2ac0b3c2a"),
    ('MEMBERS = list("奎嬉孟宏宥尭")', 'MEMBERS = list("巴巽庄弘彦彪彬")'),
    ("b206", "b208"),
    ('base["absent"] == 173', 'base["absent"] == 163'),
    ('F / "b205-issue-receipt.json"', 'F / "b207-issue-receipt.json"'),
    ('assert json.loads((F / "n1-inventory-publication.json").read_bytes())["publicDeliveryVerified"]',
     'assert json.loads((F / "b207-verified-b92566a40be1.json").read_bytes())["commit"] == BASE'),
    ("assert all(by_char.values())", "# Empty complete-family results remain explicit; do not manufacture support."),
    ("word_count == 5808", "word_count == 5818"),
    ('"delivered": 1055, "remaining": 173', '"delivered": 1065, "remaining": 163'),
]
for before, after in changes:
    expected = 2 if before == "b206" else 1
    assert source.count(before) == expected, (before, source.count(before))
    source = source.replace(before, after)
effective = F / "b208-research-effective.py"
assert not effective.exists()
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
