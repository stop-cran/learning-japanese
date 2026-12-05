"""Inspect the sole new B198 word without direct exclusion pairs."""
import json
import subprocess
from pathlib import Path

files = Path(__file__).parent
snapshot = subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip()
capture = json.loads((files / "b198-author-draft-author-round-1.json").read_bytes())
assert subprocess.check_output(["git", "rev-parse", "HEAD^"]).decode().strip() == capture["baseCommit"]
source = (files / "b196_unguarded_meaning.py").read_text("utf-8")
source = source.replace("b196", "b198").replace("batch-196", "batch-198")
source = source.replace("e153f59b6357bb07226ff50cff7ff4c9e723d236", snapshot)
source = source.replace('["発酵", "邦人", "酵素"]', '["鎌"]')
source = source.replace('"totalDraws": 300', '"totalDraws": 100')
source = source.replace('"draws": 300', '"draws": 100')
source = source.replace("These three new words have", "This new word has")
source = source.replace("they are absent", "it is absent")
exec(compile(source, str(files / "b198-unguarded-effective.py"), "exec"))
