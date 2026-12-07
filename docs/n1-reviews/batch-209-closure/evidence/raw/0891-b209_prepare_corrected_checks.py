"""Create immutable adapters for the corrected 49-pair, five-member snapshot."""
from pathlib import Path

F = Path(__file__).parent


def write(name, text):
    path = F / name
    assert not path.exists(), name
    path.write_text(text, "utf-8", newline="\n")


kotlin = (F / "b209_native_kanji_v3.kt").read_text("utf-8")
for old, new in (
    ('"信", "真", "恕")', '"信", "真", "恕", "衷", "允")'),
    ('"悟", "眼", "恵")', '"悟", "眼", "恵", "弁", "鋭")'),
    ("pairs.size == 45", "pairs.size == 49"),
):
    assert kotlin.count(old) == 1
    kotlin = kotlin.replace(old, new)
write("b209_native_kanji_v4.kt", kotlin)
runner = (F / "b209_native_kanji_v3.py").read_text("utf-8")
for old, new in (
    ("b209-native-kanji-v3", "b209-native-kanji-v4"),
    ("b209_native_kanji_v3.kt", "b209_native_kanji_v4.kt"),
):
    assert runner.count(old) == 1
    runner = runner.replace(old, new)
write("b209_native_kanji_v4.py", runner)
checks = (F / "b209_author_checks_v3.py").read_text("utf-8")
for old, new in (
    ("a2108c4cfdb10a72", "dd8ea675258e6a6f"),
    ("b209-author-checks-v3", "b209-author-checks-v4"),
    ("b209-draft-v3", "b209-draft-v4"),
    ("current B208 draft", "corrected B209 draft"),
):
    assert checks.count(old) == 1
    checks = checks.replace(old, new)
write("b209_author_checks_v4.py", checks)
print("Prepared corrected Kanji and readability/canonical adapters; prior witnesses unchanged.")
