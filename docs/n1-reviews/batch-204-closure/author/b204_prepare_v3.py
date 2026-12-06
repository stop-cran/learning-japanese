"""Rebind six candidates against the accepted base, preserving earlier evidence."""
from pathlib import Path
import hashlib
import json
import subprocess

F = Path(__file__).parent
original = (F / "b204_prepare.py").read_bytes()
assert hashlib.sha256(original).hexdigest() == "cdf5c2ec0ea73142257375eb249a2e7fcaa1f6cd659fb0e05a0c4d51bcf8c5b3"
installed = json.loads((F / "b204-local-install.json").read_bytes())
held = json.loads((F / "b204-seven-draft-hold" / "snapshot.json").read_bytes())
allowed = set(installed["installed"]) | {name for name in held if "/" in name} | {"manifest.json"}
status = subprocess.check_output(["git", "status", "--porcelain", "-z", "--untracked-files=all"])
changed = {record[3:].decode("utf-8") for record in status.split(b"\0") if record}
assert changed <= allowed, sorted(changed - allowed)
selection = json.loads((F / "b204-research-v3" / "author-selection.json").read_bytes())
assert [row["kanji"] for row in selection["selections"]] == list("佑倖倭偲匡叡")
assert [row["kanji"] for row in selection["setAside"]] == list("侃侑勺只")
assert [row["kanji"] for row in selection["rejectedSupportCandidates"]] == ["叡"]
source = original.decode("utf-8")
changes = {
    'RESEARCH, DRAFT = F / "b204-research", F / "b204-draft-v1"':
        'RESEARCH, DRAFT = F / "b204-research-v3", F / "b204-draft-v3"',
    'MEMBERS = list("佑倖倭偲匡叡只")': 'MEMBERS = list("佑倖倭偲匡叡")',
    'assert not subprocess.check_output(["git", "status", "--porcelain"]), "Expected clean isolated worktree"':
        'assert changed <= allowed, "Only the bound private draft may be present"',
    'assert name not in manifest["files"] and not ROOT.joinpath(*name.split("/")).exists()':
        'assert name not in manifest["files"]\n'
        '    if ROOT.joinpath(*name.split("/")).exists():\n'
        '        assert ROOT.joinpath(*name.split("/")).read_bytes() == DRAFT.joinpath(*name.split("/")).read_bytes(), name',
}
for before, after in changes.items():
    assert source.count(before) == 1, before
    source = source.replace(before, after)
effective = F / "b204-prepare-v3-effective.py"
assert not effective.exists()
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
