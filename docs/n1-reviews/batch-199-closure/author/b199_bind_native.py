"""Rehash the retained selector and caller sources for this signed candidate."""
import json
import subprocess
from pathlib import Path

files = Path(__file__).parent
snapshot = subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip()
capture = json.loads((files / "b199-author-draft-author-final.json").read_bytes())
assert subprocess.check_output(["git", "rev-parse", "HEAD^"]).decode().strip() == capture["baseCommit"]
source = (files / "b198_bind_native.py").read_text("utf-8").replace("b198", "b199")
assert source.count("181eda62b441b4be3b8df5c191a7a81acfed2cc5") == 1
source = source.replace("181eda62b441b4be3b8df5c191a7a81acfed2cc5", snapshot)
exec(compile(source, str(files / "b199-native-binding-effective.py"), "exec"))
