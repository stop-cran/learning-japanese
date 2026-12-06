"""Use the preserved harnesses with a separately named final-candidate record."""
from pathlib import Path
import sys

F = Path(__file__).parent
kind = sys.argv[1]
if kind == "kanji-reading":
    source = (F / "b206_installed_kanji_reading.py").read_text("utf-8")
    before = 'OUT = F / "b206-native-installed-reading-v1"'
    assert source.count(before) == 1
    source = source.replace(before, 'OUT = F / "b206-native-installed-reading-v2"')
elif kind == "reverse-words":
    source = (F / "b206_bind_reverse_words.py").read_text("utf-8")
    before = 'OUT = F / "b206-carried-reverse-word-v1"'
    assert source.count(before) == 1
    source = source.replace(before, 'OUT = F / "b206-carried-reverse-word-v2"')
    source = source.replace(
        "Five reading-table prose sections changed after the original draft; whole-article identity is not claimed.",
        "The five reading-table qualifications and 奎's sound-element prose differ from the original draft. All four word articles are byte-identical; consumed fields match, not all whole-article bytes.")
else:
    raise ValueError(kind)
effective = F / ("b206-final-" + kind + "-effective.py")
assert not effective.exists()
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
