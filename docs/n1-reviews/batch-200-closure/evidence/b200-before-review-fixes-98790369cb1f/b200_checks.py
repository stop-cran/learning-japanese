"""Use the retained bounded check implementations for B200."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b193_checks.py").read_text("utf-8")
for before, after in (
    ("b193", "b200"), ("B193", "B200"), ("batch-193", "batch-200"),
    ('"193"', '"200"'), ('"batch": 193', '"batch": 200'),
    ("twelve new words", "sixteen new words"),
    ("貫き通す", "駆ける"), ("貞節", "必須"),
):
    source = source.replace(before, after)
exec(compile(source, str(F / "b200-checks-effective.py"), "exec"))
