"""Keep v1 harness evidence and add three source-grounded meaning pairs."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b207_native_kanji.kt").read_text("utf-8")
for old, new in (
    ('"尭" to listOf("高", "喬", "崇", "嵩", "峻"),',
     '"尭" to listOf("高", "喬", "崇", "嵩", "峻", "尊", "貴"),'),
    ('"峻" to listOf("高", "喬", "尭", "嵩", "険", "厳", "酷", "急", "巌"),',
     '"峻" to listOf("高", "喬", "尭", "嵩", "険", "厳", "酷", "急", "巌", "大"),'),
):
    assert source.count(old) == 1
    source = source.replace(old, new)
runner = (F / "b207_native_kanji.py").read_text("utf-8")
runner = runner.replace('"b207-native-kanji"', '"b207-native-kanji-v2"')
runner = runner.replace('"b207_native_kanji.kt"', '"b207_native_kanji_v2.kt"')
for name, content in (("b207_native_kanji_v2.kt", source), ("b207_native_kanji_v2.py", runner)):
    path = F / name
    assert not path.exists()
    path.write_text(content, "utf-8", newline="\n")
print("Prepared 37 literal meaning pairs; original 34-pair witness preserved.")
