"""Use the established signed, fast-forward publisher after B204 acceptance."""
import hashlib
import sys
from pathlib import Path

F = Path(__file__).parent
source = (F / "b203-publication-effective.py").read_text("utf-8")
for before, after in (
    ("B203", "B204"),
    ("b203", "b204"),
    ("batch-203", "batch-204"),
    ('"203"', '"204"'),
    ("batch 203", "batch 204"),
):
    source = source.replace(before, after)
assert "203" not in source
target = F / "b204-publication-effective.py"
compile(source, str(target), "exec")
payload = source.encode("utf-8")
if target.exists():
    assert target.read_bytes() == payload
else:
    target.write_bytes(payload)
if sys.argv[1:] == ["--prepare"]:
    print("Prepared publisher SHA256 " + hashlib.sha256(payload).hexdigest())
else:
    exec(compile(source, str(target), "exec"))
