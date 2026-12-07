"""Retain the verified publisher's fast-forward, identity and download gates."""
from pathlib import Path
import hashlib
import sys

F = Path(__file__).parent
source = (F / "b209-publication-effective.py").read_text("utf-8")
source = source.replace("B209", "B210").replace("b209", "b210").replace("batch 209", "batch 210")
source = source.replace("batch-209", "batch-210")
source = source.replace('"--batch", "209"', '"--batch", "210"')
assert "batch-209" not in source and '"--batch", "209"' not in source
target = F / "b210-publication-effective.py"
compile(source, str(target), "exec")
raw = source.encode()
if target.exists():
    assert target.read_bytes() == raw
else:
    target.write_bytes(raw)
if sys.argv[1:] == ["--prepare"]:
    print("Prepared publication gates SHA256 " + hashlib.sha256(raw).hexdigest())
    print("No GitHub mutation.")
else:
    assert sys.argv[1:] in (["content"], ["receipt"], ["verify"])
    exec(compile(source, str(target), "exec"))
