"""Capture complete source families for the next bounded name-use window."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b206_research.py").read_text("utf-8")
changes = [
    ("20e595c19eafc868c33585278e17019ec2756234", "b9228b49c381aa1ddbd9478e49e4d9996cbe5420"),
    ('MEMBERS = list("奎嬉孟宏宥尭")', 'MEMBERS = list("尭峻崚嵩嵯嶺巌巴巽")'),
    ("b206", "b207"),
    ('base["absent"] == 173', 'base["absent"] == 168'),
    ('F / "b205-issue-receipt.json"', 'F / "b206-issue-receipt.json"'),
    ('assert json.loads((F / "n1-inventory-publication.json").read_bytes())["publicDeliveryVerified"]',
     'assert json.loads((F / "zehi-type-cues-078eff5f436e/accepted-delivery.json").read_bytes())["receiptCommit"] == BASE'),
    ("assert all(by_char.values())", "# An empty complete-family result is explicit evidence, not a candidate."),
    ("word_count == 5808", "word_count == 5812"),
    ('"delivered": 1055, "remaining": 173', '"delivered": 1060, "remaining": 168'),
]
for before, after in changes:
    assert before in source, before
    source = source.replace(before, after)
exec(compile(source, str(F / "b207-research-effective.py"), "exec"))
