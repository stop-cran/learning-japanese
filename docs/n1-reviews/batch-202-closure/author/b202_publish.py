"""Use the established signed publisher after B202's accepted closure gate."""
import ast
import sys
from pathlib import Path

F = Path(__file__).parent
source = (F / "b201-publication-effective.py").read_text("utf-8")
for before, after in (
    ("b201", "b202"), ("B201", "B202"),
    ("batch-201", "batch-202"), ("batch 201", "batch 202"),
    ('"--batch", "201"', '"--batch", "202"'),
):
    assert before in source, before
    source = source.replace(before, after)
assert "201" not in source
before_lineage_fix = source.encode("utf-8")
before = 'integration = ledger["integration"]'
assert source.count(before) == 1
source = source.replace(before, 'integration = ledger["postReviewIntegration"]')
ast.parse(source)
effective = F / "b202-publication-effective.py"
raw = source.encode("utf-8")
if effective.exists():
    existing = effective.read_bytes()
    if existing != raw:
        assert existing == before_lineage_fix
        preserved = F / "b202-publication-lineage-before.py"
        assert not preserved.exists()
        preserved.write_bytes(existing)
        effective.write_bytes(raw)
else:
    effective.write_bytes(raw)
assert len(sys.argv) == 2 and sys.argv[1] in {"prepare", "content", "receipt", "verify"}
if sys.argv[1] == "prepare":
    print("B202 publisher prepared; no repository changes or network calls.")
else:
    exec(compile(source, str(effective), "exec"))
