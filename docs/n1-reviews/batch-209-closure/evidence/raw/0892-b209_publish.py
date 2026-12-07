"""Prepare the existing gated publisher; execution still requires closed reviews."""
from pathlib import Path
import hashlib
import sys

F = Path(__file__).parent
original = (F / "b208-publication-effective.py").read_bytes()
source = original.decode("utf-8")
for before, after in (
    ("B208", "B209"), ("b208", "b209"), ("batch-208", "batch-209"),
    ('"208"', '"209"'), ("batch 208", "batch 209"),
):
    source = source.replace(before, after)
assert "208" not in source
target = F / "b209-publication-effective.py"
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
