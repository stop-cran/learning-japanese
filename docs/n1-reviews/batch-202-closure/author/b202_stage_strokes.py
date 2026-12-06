"""Materialize only the five verified generated stroke files in the local draft."""
from pathlib import Path
import hashlib
import json
import subprocess

ROOT, F = Path.cwd(), Path(__file__).parent
base = "301651e1f6b8dc9adce43fab0da206a3ec9a9089"
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == base
membership = json.loads((ROOT / "docs" / "n1-sources" / "batch-202-membership.json").read_bytes())
rows = json.loads((F / "b202-research" / "stroke-evidence.json").read_bytes())
assert membership["baseCommit"] == base
assert membership["membership"] == [r["kanji"] for r in rows] == list("之也亘亦亨")
for row in rows:
    ch = row["kanji"]
    raw = (F / "b202-research" / "strokes" / f"{ch}.json").read_bytes()
    assert hashlib.sha256(raw).hexdigest() == row["runtimeSha256"]
    dest = ROOT / "strokes" / f"{ch}.json"
    assert not dest.exists(), dest
    dest.write_bytes(raw)
print("Materialized five hash-verified generated strokes in the local, unpublished B202 draft.")
