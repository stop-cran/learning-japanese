"""Run the unchanged extracted JVM selector against the 43 frozen pair cases."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b201_native_guards.py").read_text("utf-8")
for before, after in (
    ("27 authored", "43 authored"),
    ("== 27", "== 43"),
    ("Twenty-seven authored", "Forty-three authored"),
    ('declarations_path = ROOT / "docs" / "n1-sources" / "batch-201-progress.json"',
     'declarations_path = F / "b201-review-guard-cases.json"'),
    ("b201-native-guards-effective.py", "b201-native-review-effective.py"),
):
    assert source.count(before) == 1, before
    source = source.replace(before, after)
exec(compile(source, str(F / "b201-native-review-adapter.py"), "exec"))
