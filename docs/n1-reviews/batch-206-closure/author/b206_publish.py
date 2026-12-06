"""Use the established signed fast-forward publisher after B206 acceptance."""
import hashlib
import sys
from pathlib import Path

F = Path(__file__).parent
original = (F / "b205-publication-effective-v2.py").read_bytes()
source = original.decode("utf-8")
for before, after in (
    ("B205", "B206"), ("b205", "b206"), ("batch-205", "batch-206"),
    ('"205"', '"206"'), ("batch 205", "batch 206"),
):
    source = source.replace(before, after)
assert "205" not in source
target = F / "b206-publication-effective.py"
compile(source, str(target), "exec")
raw = source.encode("utf-8")
if target.exists():
    assert target.read_bytes() == raw
else:
    target.write_bytes(raw)
if sys.argv[1:] == ["--prepare"]:
    print("Publisher source SHA256 " + hashlib.sha256(original).hexdigest())
    print("Prepared publisher SHA256 " + hashlib.sha256(raw).hexdigest())
    print("Preparation only; no commit, push or GitHub mutation.")
else:
    exec(compile(source, str(target), "exec"))
