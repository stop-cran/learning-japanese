"""Use the established signed fast-forward publisher after B205 review closure."""
import hashlib
import sys
from pathlib import Path

F = Path(__file__).parent
source = (F / "b204-publication-effective.py").read_text("utf-8")
for before, after in (
    ("B204", "B205"), ("b204", "b205"), ("batch-204", "batch-205"),
    ('"204"', '"205"'), ("batch 204", "batch 205"),
):
    source = source.replace(before, after)
assert "204" not in source
target = F / "b205-publication-effective.py"
compile(source, str(target), "exec")
raw = source.encode("utf-8")
if target.exists():
    assert target.read_bytes() == raw
else:
    target.write_bytes(raw)
if sys.argv[1:] == ["--prepare"]:
    print("Prepared publisher SHA256 " + hashlib.sha256(raw).hexdigest())
else:
    exec(compile(source, str(target), "exec"))
