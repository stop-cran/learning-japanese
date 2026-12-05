"""Prepare the B201 publisher; accepted review closure remains a mandatory gate."""
from pathlib import Path
import ast
import sys

F = Path(__file__).parent
source = (F / "b199-publication-effective.py").read_text("utf-8")
for before, after in (
    ("b199", "b201"), ("B199", "B201"),
    ("batch-199", "batch-201"), ("batch 199", "batch 201"),
    ('"--batch", "199"', '"--batch", "201"'),
):
    assert before in source, before
    source = source.replace(before, after)
assert "199" not in source
ast.parse(source)
effective = F / "b201-publication-effective.py"
raw = source.encode("utf-8")
if effective.exists():
    assert effective.read_bytes() == raw
else:
    effective.write_bytes(raw)
assert len(sys.argv) == 2 and sys.argv[1] in {"prepare", "content", "receipt", "verify"}
if sys.argv[1] == "prepare":
    print("B201 publisher prepared; no repository changes or network calls.")
else:
    exec(compile(source, str(effective), "exec"))
