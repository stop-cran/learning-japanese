"""Prepare the established signed fast-forward publisher for accepted B207."""
import hashlib
import sys
from pathlib import Path

F = Path(__file__).parent
original = (F / "b206-publication-effective.py").read_bytes()
source = original.decode("utf-8")
for before, after in (
    ("B206", "B207"), ("b206", "b207"), ("batch-206", "batch-207"),
    ('"206"', '"207"'), ("batch 206", "batch 207"),
):
    source = source.replace(before, after)
assert "206" not in source
target = F / "b207-publication-effective.py"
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
