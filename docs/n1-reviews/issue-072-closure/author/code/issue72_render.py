"""Use the established GitHub-Markdown/Edge renderer for the five committed repair cards."""
from pathlib import Path
import subprocess
import sys

files = Path(__file__).parent
revision = "75c1e0341e31475412485b23b58bdd06625c8e61"
paths = ["kanji/" + ch + ".md" for ch in "冠刈惰慕鹿"]
for name in paths + ["manifest.json"]:
    assert (Path.cwd() / name).read_bytes() == subprocess.check_output(
        ["git", "show", revision + ":" + name]), name
mode = sys.argv[1]
if mode == "preview":
    source = (files / "b191_preview.py").read_text("utf-8")
    start = source.index("ledger = ")
    end = source.index("token = ", start)
    source = source[:start] + f"ledger = {{'baseCommit': '{revision}'}}\npaths = {paths!r}\n" + source[end:]
    source = source.replace("b191-preview", "issue72-preview-75c1e0341e31").replace("B191", "Reading-choice repair")
elif mode == "capture":
    source = (files / "b191_capture_preview.py").read_text("utf-8")
    source = source.replace("b191-preview", "issue72-preview-75c1e0341e31").replace("b191-render-", "issue72-render-")
    sys.argv = [sys.argv[0], "75c1e0341e31"]
else:
    raise ValueError(mode)
exec(compile(source, "Issue 72 " + mode, "exec"))
