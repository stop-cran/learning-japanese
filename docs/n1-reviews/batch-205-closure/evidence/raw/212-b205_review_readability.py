"""Recheck the installed corrections against the unchanged retained baselines."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b205_draft_readability.py").read_text("utf-8")
before = 'draft = F / "b205-draft-v1"'
assert source.count(before) == 1
source = source.replace(before, "draft = ROOT")
effective = F / "b205-review-readability-effective.py"
assert not effective.exists(), effective
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
