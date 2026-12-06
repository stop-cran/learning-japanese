"""Correct the private probe's disproved assumption about existing typing fields."""
from pathlib import Path

F = Path(__file__).parent
original = F / "b205_probe_word_reading-v1.py"
source = original.read_text("utf-8")
changes = {
    'OUT = F / "b205-native-preselection-word-reading-v1"':
        'OUT = F / "b205-native-preselection-word-reading-v2"',
    'harness = (F / "b205_probe_word_reading.kt").read_bytes()':
        'harness = (F / "b205_probe_word_reading-v2.kt").read_bytes()',
    '    assert not any("typing" in key.lower() for key in meta), name':
        '    assert {key for key in meta if "typing" in key.lower()} <= {"typing_hint", "typing_alternatives"}, name',
    '        field(card.get("image") or "")':
        '        field(card.get("image") or "")\n        fields(card.get("typing_alternatives", []))',
    '    "sourceBinding": binding, "sourceBindingSha256": sha((BIND / "receipt.json").read_bytes()),':
        '    "sourceBinding": binding, "sourceBindingSha256": sha((BIND / "receipt.json").read_bytes()),\n'
        '    "priorFailedAttempt": {"scriptSha256": sha((F / "b205_probe_word_reading-v1.py").read_bytes()), "directory": "b205-native-preselection-word-reading-v1", "phase": "metadata input assertion, after successful compilation", "reason": "The assumption that existing words contain no typing-prefixed fields was false. There are two typing_alternatives and fifteen typing_hint records. No native choices ran in V1."},\n'
        '    "typingMetadata": {card["word"]: {key: value for key, value in card.items() if "typing" in key.lower()} for card in cards if any("typing" in key.lower() for key in card)},',
    '        "5801 published metadata records have no typing-prefixed fields; the current constructor\'s default-empty typingAlternatives is retained.",':
        '        "Both existing typing_alternatives lists are passed to current WordCard. Fifteen existing typing_hint values are retained in source bindings but are not consumed by ReadingOptions; this is not a typed-answer replay.",',
}
for old, new in changes.items():
    assert source.count(old) == 1, old
    source = source.replace(old, new)
harness = (F / "b205_probe_word_reading.kt").read_text("utf-8")
old = '                fields(), fields(), field().ifEmpty { null })'
assert harness.count(old) == 1
harness = harness.replace(old, '                fields(), fields(), field().ifEmpty { null }, fields())')
generated = F / "b205_probe_word_reading-v2.kt"
assert not generated.exists()
generated.write_text(harness, "utf-8", newline="\n")
effective = F / "b205-probe-word-reading-v2-effective.py"
assert not effective.exists()
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
