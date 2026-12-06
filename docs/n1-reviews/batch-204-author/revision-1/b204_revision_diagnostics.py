"""Reconcile the revised raw diagnostics without changing the initial record."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b204_author_diagnostics.py").read_text("utf-8")
changes = [
    (
        'assert actual == "The dictionary 字通 classifies 匡 as a phonetic formation."',
        'assert actual == "The kanji dictionary 字通 classifies 匡 as a phonetic formation. '
        'No modern phonetic component is assigned here; the mnemonic does not make '
        'the visible 王 shape a reading rule."',
    ),
    (
        '"notes-location-advisory-not-an-exclusion-validity-or-semantic-verdict": 48',
        '"notes-location-advisory-not-an-exclusion-validity-or-semantic-verdict": 52',
    ),
    ('"notesLocationWarnings": 48', '"notesLocationWarnings": 52'),
]
for old, new in changes:
    assert source.count(old) == 1, old
    source = source.replace(old, new)
exec(compile(source, str(F / "b204-revision-diagnostics-effective.py"), "exec"))

original_path = F / "b204-six-author-v2-diagnostics.json"
original_raw = original_path.read_bytes()
original = json.loads(original_raw)
assert original["contentVersion"] == "5026189a7eeb2065"
assert record["contentVersion"] == "53ee7b2312be6034"
assert record["baselineReproduction"] == original["baselineReproduction"]
normalize_signal = lambda row: re.sub(r"(?<=\.md):\d+:", ":", row["raw"]).strip()
assert Counter(map(normalize_signal, record["metadataSignals"])) == Counter(
    map(normalize_signal, original["metadataSignals"])
)
old_notes = Counter(row["raw"] for row in original["quizSafetyWarnings"])
new_notes = Counter(row["raw"] for row in record["quizSafetyWarnings"])
added = new_notes - old_notes
assert not old_notes - new_notes
assert added == Counter({
    "WARN  匡 (correct; assist): exclusion 整 is not mentioned in Notes": 1,
    "WARN  叡 (wise; discerning): exclusion 眼 is not mentioned in Notes": 1,
    "WARN  叡 (wise; discerning): exclusion 弁 is not mentioned in Notes": 1,
    "WARN  叡 (wise; discerning): exclusion 帝 is not mentioned in Notes": 1,
})
record["revisionComparison"] = {
    "originalRecord": original_path.name,
    "originalSha256": sha(original_raw),
    "unchangedLintDiagnosticLists": True,
    "metadataSignalsUnchangedExceptLineNumbers": True,
    "addedNotesLocationAdvisories": list(added),
    "disposition": (
        "The four guards address independently reproduced answer-label collisions. "
        "The advisory checks the Notes section only; it is not evidence that these "
        "direct guards are invalid. No inherited diagnostic is hidden."
    ),
}
out.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n",
               "utf-8", newline="\n")
print("Revision: same49 metadata signals and raw lint; four new Notes-location advisories.")
