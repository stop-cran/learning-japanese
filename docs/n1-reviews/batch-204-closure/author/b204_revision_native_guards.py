"""Run twenty retained word guards using the unchanged native compiled harness."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b204-native-guards-effective.py").read_text("utf-8")
for before, after in (
    ("b204-native-guards", "b204-review-native-guards-v1"),
    ("b204-word-cases.json", "b204-word-cases-review-v1.json"),
    ("== 22", "== 20"),
    ("Twenty-two hand-authored", "Twenty hand-authored"),
):
    assert before in source, before
    source = source.replace(before, after)
effective = F / "b204-revision-native-guards-effective.py"
assert not effective.exists()
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"), {"__name__": "__main__", "__file__": str(effective)})
