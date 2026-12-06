"""Replay the literal B204 word guards without changing the native harness."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b202-native-guards-effective.py").read_text("utf-8")
for before, after in (
    ("B202", "B204"),
    ("b202-native-guards", "b204-native-guards"),
    ("b202-word-cases.json", "b204-word-cases.json"),
    ("== 29", "== 22"),
    ("Twenty-nine hand-authored", "Twenty-two hand-authored"),
):
    assert before in source, before
    source = source.replace(before, after)
effective = F / "b204-native-guards-effective.py"
assert not effective.exists()
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"), {"__name__": "__main__", "__file__": str(effective)})
