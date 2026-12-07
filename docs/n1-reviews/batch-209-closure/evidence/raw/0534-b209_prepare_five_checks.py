"""Make immutable five-member adapters from the inspected six-member witnesses."""
from pathlib import Path
import json

F = Path(__file__).parent


def write(name, source):
    path = F / name
    assert not path.exists(), path
    path.write_text(source, "utf-8", newline="\n")


def replace(source, old, new, count=None):
    if count is not None:
        assert source.count(old) == count, old
    else:
        assert old in source, old
    return source.replace(old, new)


kanji = (F / "b209_native_kanji.kt").read_text("utf-8")
kanji = replace(kanji, '"恕", "悌", "惇"', '"恕", "惇"', 1)
assert sum(line.lstrip().startswith('"悌" to') for line in kanji.splitlines()) == 3
kanji = "".join(line for line in kanji.splitlines(keepends=True) if not line.lstrip().startswith('"悌" to'))
for old, new in (("2067", "2066"), ("pairs.size == 55", "pairs.size == 45"),
                 ("promptCount == 6", "promptCount == 5")):
    kanji = replace(kanji, old, new, 1)
write("b209_native_kanji_v3.kt", kanji)
driver = (F / "b209_native_kanji.py").read_text("utf-8")
for old, new in (
    ('"b209-native-kanji"', '"b209-native-kanji-v3"'),
    ('"b209_native_kanji.kt"', '"b209_native_kanji_v3.kt"'),
    ("2067", "2066"),
    ("Six selected raw readings make six queued keys. All nineteen", "Five selected raw readings make five queued keys. All seventeen"),
    ("Protect all frozen keys plus seven explicitly sourced supplemental keys. 悌's two Jitsu 字訓 are conservative safety keys, not new lexical models or frozen readings.",
     "Protect all active frozen keys plus five explicitly sourced supplemental keys. Withdrawn 悌 is not an active prompt."),
):
    driver = replace(driver, old, new, 1)
write("b209_native_kanji_v3.py", driver)
words = (F / "b209_native_words.kt").read_text("utf-8")
assert sum(line.lstrip().startswith('"悌" to') for line in words.splitlines()) == 1
words = "".join(line for line in words.splitlines(keepends=True) if not line.lstrip().startswith('"悌" to'))
words = replace(words, "5830", "5829", 1)
words = replace(words, "pairs.size == 41", "pairs.size == 33", 1)
write("b209_native_words_v3.kt", words)
driver = (F / "b209_native_words.py").read_text("utf-8")
for old, new in (
    ('"b209-native-words"', '"b209-native-words-v3"'),
    ('"b209-word-cases.json"', '"b209-word-cases-v3.json"'),
    ('"b209_native_words.kt"', '"b209_native_words_v3.kt"'),
    ("5830", "5829"), ('cases["uniquePairCount"] == 41', 'cases["uniquePairCount"] == 33'),
    ("six new words", "five new words"), ("All six new questions", "All five new questions"),
):
    driver = replace(driver, old, new, 1)
write("b209_native_words_v3.py", driver)
driver = (F / "b209_native_type.py").read_text("utf-8")
driver = replace(driver, '"忠恕", "悌", "惇厚"', '"忠恕", "惇厚"', 1)
assert sum(line.lstrip().startswith('("悌",') for line in driver.splitlines()) == 1
driver = "".join(line for line in driver.splitlines(keepends=True) if not line.lstrip().startswith('("悌",'))
driver = replace(driver, "5830", "5829", 2)
driver = replace(driver, "these seven targets", "these six targets", 1)
write("b209_native_type_v3.py", driver)
screen = (F / "b207_reverse_word_screen.py").read_text("utf-8")
screen = screen.replace("b207", "b209-five-v3").replace("B207", "B209")
screen = replace(screen, "b9228b49c381aa1ddbd9478e49e4d9996cbe5420",
                 "48921d4f1b586fd53e14c2e9c91a31f3487a2a3f", 1)
screen = replace(screen, "5818", "5829", 1).replace("5812", "5824")
screen = replace(screen, "len(added) == 6", "len(added) == 5", 1)
screen = screen.replace("six new reading donors", "five new reading donors")
write("b209_reverse_word_screen_v3.py", screen)
checks = (F / "b208_author_checks.py").read_text("utf-8")
for old, new in (("32b499a12825a89c", "a2108c4cfdb10a72"),
                 ("b208-author-final-checks-v1", "b209-author-checks-v3"),
                 ("b208-draft-v3", "b209-draft-v3"), ("len(articles) == 19", "len(articles) == 17")):
    checks = replace(checks, old, new, 1)
write("b209_author_checks_v3.py", checks)
print(json.dumps({"created": ["kanji-v3 Kotlin/Python", "words-v3 Kotlin/Python",
                              "Type-v3 Python", "reverse-word-v3", "author-checks-v3"],
                  "oldWitnessesOverwritten": False}))
