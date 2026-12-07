"""Repeat the full pinned-source join at the corrected content version."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b210_reverse_word_screen_v1.py").read_text("utf-8")
old = "b210-four-v1-reverse-word-screen.json"
assert source.count(old) == 1
source = source.replace(old, "b210-four-v2-reverse-word-screen.json")
effective = F / "b210-reverse-word-v2-effective.py"
assert not effective.exists()
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
