"""Correct the undersized-pool assertion and add explicit alternate holders."""
from pathlib import Path

F = Path(__file__).parent


def replace(text, old, new):
    assert text.count(old) == 1, old
    return text.replace(old, new)


harness = (F / "b207_native_words.kt").read_text("utf-8")
harness = replace(harness, "check(options.size in 2..4)", "check(options.size in 1..4)")
harness = replace(harness, '            for ((name, pool) in listOf(',
                  '''            val holders = all.filter {
                it.word != word && it.reading in pair.second - target.reading
            }
            val pools = listOf(''')
harness = replace(harness, '''            )) {
                var hits = 0''', '''            ) + holders.map { holder ->
                "Small+holder+" + holder.word to listOf(
                    target, holder, byWord.getValue("猫"), byWord.getValue("犬"))
            }
            for ((name, pool) in pools) {
                var hits = 0''')
runner = (F / "b207_native_words.py").read_text("utf-8")
runner = replace(runner, 'OUT = F / "b207-native-words"', 'OUT = F / "b207-native-words-v2"')
runner = replace(runner, '"b207_native_words.kt"', '"b207_native_words_v2.kt"')
runner = replace(runner,
    "Reading includes two full-pool orders, a stocked small pool, and an explicitly undersized diagnostic pool; the latter does not require four choices.",
    "Reading includes two full-pool orders, a stocked small pool, an explicitly undersized diagnostic pool (one through four options), and each actual alternate-reading holder with 猫 and 犬. The v1 harness wrongly required at least two undersized options for 岩, whose reading has no generated mutations; that author-harness assertion is corrected, not an app/content change.")
for name, content in (("b207_native_words_v2.kt", harness),
                      ("b207_native_words_v2.py", runner)):
    target = F / name
    assert not target.exists()
    target.write_text(content, "utf-8", newline="\n")
print("Prepared v2 with explicit alternate-holder pools; v1 evidence preserved.")
