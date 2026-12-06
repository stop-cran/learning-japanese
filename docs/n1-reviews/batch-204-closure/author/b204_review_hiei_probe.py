"""Recheck the tagged alternative against the exact six-card review candidate."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b204_probe_hiei.py").read_text("utf-8")
for before, after in (
    ('BASE = "46ef1be9ba5f64e828dbd90c276537193a7894f1"',
     'BASE = "33545cd8713e21c077d80b8c9db8cc82700bb4ff"'),
    ('OUT = F / "b204-native-hiei-probe"', 'OUT = F / "b204-review-hiei-alternative-v1"'),
    ("All+seven-private-fixtures", "All+candidate-Hiei-alternative"),
    ('if name.startswith("words/") and name.endswith(".md"))',
     'if name.startswith("words/") and name.endswith(".md") and name != "words/叡知.md")'),
    ("assert len(names) == 5795", "assert len(names) == 5800"),
    ('fixtures = sorted((F / "b204-draft-v1" / "words").glob("*.md"))',
     'fixtures = [F / "b204-draft-v1" / "words" / "比叡山.md"]'),
    ("assert len(fixtures) == 7", "assert len(fixtures) == 1"),
    ('"contentBase": BASE, "sourceRecord": source_record,',
     '"contentSnapshot": BASE, "acceptedBase": "46ef1be9ba5f64e828dbd90c276537193a7894f1", '
     '"excludedCandidate": "words/叡知.md", "sourceRecord": source_record,'),
    ('"publishedWordHashes": inputs', '"candidateWordHashes": inputs'),
    ("All5795 published word inputs plus seven private candidate words; none of those candidates is published.",
     "All5800 word inputs from the exact review candidate except 叡知, plus the retained private 比叡山 fixture; a hypothetical priority alternative, not a published collection."),
):
    assert source.count(before) == 1, before
    source = source.replace(before, after)
effective = F / "b204-review-hiei-probe-effective.py"
assert not effective.exists()
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"), {"__name__": "__main__", "__file__": str(effective)})
