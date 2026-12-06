"""Include the finalized source reconciliation in the existing closure commit."""
import hashlib
import sys
from pathlib import Path

F = Path(__file__).parent
original = (F / "b205-publication-effective.py").read_bytes()
assert hashlib.sha256(original).hexdigest() == "415f87604d75aef46c90218ef51cc08608828f375d533fc543538770f8a313b1"
source = original.decode("utf-8")
before = 'run("git", "-c", "core.safecrlf=false", "add", "--", LEDGER, CLOSURE)'
after = before[:-1] + ', "docs/n1-sources/batch-205-review-reconciliation.json")'
assert source.count(before) == 1
source = source.replace(before, after)
target = F / "b205-publication-effective-v2.py"
compile(source, str(target), "exec")
raw = source.encode("utf-8")
if target.exists():
    assert target.read_bytes() == raw
else:
    target.write_bytes(raw)
if sys.argv[1:] == ["--prepare"]:
    assert before not in source and source.count(after) == 1
    print("Prepared publisher SHA256 " + hashlib.sha256(raw).hexdigest())
    print("Atomic closure staging now includes the finalized source reconciliation; signing, identity, fast-forward and public verification gates are unchanged.")
else:
    exec(compile(source, str(target), "exec"))
