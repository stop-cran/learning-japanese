"""Recount verified B188 before selecting the next ten absent Joyo rows."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b176_candidates.py").read_text("utf-8")
source = source.replace("b176", "b189").replace("B176", "B189")
source = source.replace("2669fda9206efe12aac2e969ec122f90425c28d1",
                        "820171441344d381647139af76c196de3a7a0639")
source = source.replace("batch-175-progress.json", "batch-188-progress.json")
for before, after in (
    ("len(absent) == 450", "len(absent) == 320"),
    ("len(joyo) == 255", "len(joyo) == 125"),
    ('"publishedAdditions": 778', '"publishedAdditions": 908'),
    ('"undelivered": 450', '"undelivered": 320'),
    ('"joyoRemaining": 255', '"joyoRemaining": 125'),
):
    assert source.count(before) == 1, before
    source = source.replace(before, after)
exec(compile(source, str(files / "b189-candidates-effective.py"), "exec"))
