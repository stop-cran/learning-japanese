"""Recount the verified B190 receipt before selecting B191's next Joyo rows."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b176_candidates.py").read_text("utf-8")
source = source.replace("b176", "b191").replace("B176", "B191")
for before, after in (
    ("2669fda9206efe12aac2e969ec122f90425c28d1", "6fd342011be8a034e9b1c9a480bea3cce22d4534"),
    ("batch-175-progress.json", "batch-190-progress.json"),
    ("len(absent) == 450", "len(absent) == 300"),
    ("len(joyo) == 255", "len(joyo) == 105"),
    ('"publishedAdditions": 778', '"publishedAdditions": 928'),
    ('"undelivered": 450', '"undelivered": 300'),
    ('"joyoRemaining": 255', '"joyoRemaining": 105'),
):
    assert source.count(before) == 1, before
    source = source.replace(before, after)
exec(compile(source, str(files / "b191-candidates-effective.py"), "exec"))
