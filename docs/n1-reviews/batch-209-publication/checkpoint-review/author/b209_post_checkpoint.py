"""Adapt the duplicate-safe publisher, retaining uncertain-attempt recovery guards."""
from pathlib import Path
import hashlib
import sys

F = Path(__file__).parent
source = (F / "b208-post-checkpoint-effective.py").read_text("utf-8")
source = source.replace("B208", "B209").replace("b208", "b209")
target = F / "b209-post-checkpoint-effective.py"
compile(source, str(target), "exec")
raw = source.encode()
if target.exists():
    assert target.read_bytes() == raw
else:
    target.write_bytes(raw)
if sys.argv[1:] == ["--prepare"]:
    print("Prepared duplicate-safe publisher SHA256 " + hashlib.sha256(raw).hexdigest())
    print("No GitHub mutation.")
else:
    assert not sys.argv[1:]
    exec(compile(source, str(target), "exec"))
