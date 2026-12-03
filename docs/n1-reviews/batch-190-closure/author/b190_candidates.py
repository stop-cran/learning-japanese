"""Recount verified B189 before selecting the next ten absent Joyo rows."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b176_candidates.py").read_text("utf-8")
source = source.replace("b176", "b190").replace("B176", "B190")
for before, after in (
    ("2669fda9206efe12aac2e969ec122f90425c28d1", "d6e1c4d7de940ce1088e31ed6c13880c8dacb6a8"),
    ("batch-175-progress.json", "batch-189-progress.json"),
    ("len(absent) == 450", "len(absent) == 310"),
    ("len(joyo) == 255", "len(joyo) == 115"),
    ('"publishedAdditions": 778', '"publishedAdditions": 918'),
    ('"undelivered": 450', '"undelivered": 310'),
    ('"joyoRemaining": 255', '"joyoRemaining": 115'),
):
    assert source.count(before) == 1, before
    source = source.replace(before, after)
exec(compile(source, str(files / "b190-candidates-effective.py"), "exec"))
