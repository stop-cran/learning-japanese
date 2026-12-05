"""Render the two committed spelling-cue lessons through the established GFM/Edge path."""
from pathlib import Path
import subprocess
import sys

files = Path(__file__).parent
revision, mode = sys.argv[1:3]
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == revision
paths = ["words/搾る.md", "words/絞る.md"]
for name in paths + ["manifest.json"]:
    assert (Path.cwd() / name).read_bytes() == subprocess.check_output(["git", "show", revision + ":" + name])
if mode == "preview":
    source = (files / "b191_preview.py").read_text("utf-8")
    start, end = source.index("ledger = "), source.index("token = ")
    source = source[:start] + f"ledger = {{'baseCommit': '{revision}'}}\npaths = {paths!r}\n" + source[end:]
    source = source.replace("b191-preview", "issue73-preview-" + revision[:12]).replace("B191", "Spelling cues")
elif mode == "capture":
    source = (files / "b191_capture_preview.py").read_text("utf-8")
    source = source.replace("b191-preview", "issue73-preview-" + revision[:12]).replace("b191-render-", "issue73-render-")
    sys.argv = [sys.argv[0], revision[:12]]
else:
    raise ValueError(mode)
exec(compile(source, "Issue 73 " + mode, "exec"))
