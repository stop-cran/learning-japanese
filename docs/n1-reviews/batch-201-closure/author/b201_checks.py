"""Use the retained bounded check implementations for B201."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b193_checks.py").read_text("utf-8")
for before, after in (
    ("b193", "b201"), ("B193", "B201"), ("batch-193", "batch-201"),
    ('"193"', '"201"'), ('"batch": 193', '"batch": 201'),
    ("twelve new words", "eight new words"), ("貫き通す", "魂"), ("貞節", "麻"),
):
    source = source.replace(before, after)
exec(compile(source, str(F / "b201-checks-effective.py"), "exec"))
