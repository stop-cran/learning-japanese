"""Cover the two new words absent from the direct-pair proof."""
import json
import subprocess
from pathlib import Path

files = Path(__file__).parent
snapshot = subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip()
capture = json.loads((files / "b199-author-draft-author-final.json").read_bytes())
assert subprocess.check_output(["git", "rev-parse", "HEAD^"]).decode().strip() == capture["baseCommit"]
source = (files / "b196_unguarded_meaning.py").read_text("utf-8")
for before, after in (
    ("b196", "b199"), ("batch-196", "batch-199"),
    ("e153f59b6357bb07226ff50cff7ff4c9e723d236", snapshot),
    ('["発酵", "邦人", "酵素"]', '["奴隷", "陪審"]'),
    ('"totalDraws": 300', '"totalDraws": 200'), ('"draws": 300', '"draws": 200'),
    ("These three new words", "These two new words"),
):
    assert before in source, before
    source = source.replace(before, after)
exec(compile(source, str(files / "b199-unguarded-effective.py"), "exec"))
