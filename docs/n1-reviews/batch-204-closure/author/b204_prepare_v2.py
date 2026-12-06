"""Rebind the separate B204 revision without overwriting the first preparation."""
from pathlib import Path
import hashlib

F = Path(__file__).parent
original = (F / "b204_prepare.py").read_bytes()
assert hashlib.sha256(original).hexdigest() == "cdf5c2ec0ea73142257375eb249a2e7fcaa1f6cd659fb0e05a0c4d51bcf8c5b3"
text = original.decode("utf-8")
before = 'RESEARCH, DRAFT = F / "b204-research", F / "b204-draft-v1"'
assert text.count(before) == 1
text = text.replace(before, 'RESEARCH, DRAFT = F / "b204-research-v2", F / "b204-draft-v2"')
effective = F / "b204-prepare-v2-effective.py"
assert not effective.exists()
effective.write_text(text, "utf-8", newline="\n")
exec(compile(text, str(effective), "exec"))
