"""Publish only the preserved checkpoint evidence with the established release gates."""
import hashlib
import json
import os
from pathlib import Path
import runpy
import subprocess

F, ROOT = Path(__file__).parent, Path.cwd()
accepted = json.loads((F / "b208-checkpoint-review-acceptance.json").read_bytes())
BASE = accepted["snapshot"]
PREFIX = "docs/n1-reviews/batch-208-publication/checkpoint-review/"
sha = lambda raw: hashlib.sha256(raw).hexdigest()
assert (F / "b208-checkpoint-archive-validate.txt").read_text("utf-8").strip() == "0 error(s)"
ns = runpy.run_path(str(F / "b208-publication-effective.py"), run_name="b208_publisher")
git, gh, run = ns["git"], ns["gh"], ns["run"]
os.environ["GH_TOKEN"] = ns["read"]("gh", "auth", "token", "--user", "stop-cran")
assert gh("api", "user", "--jq", ".login") == "stop-cran"
os.environ.update(GIT_AUTHOR_NAME="stop-cran", GIT_AUTHOR_EMAIL="stop-cran@list.ru",
                  GIT_COMMITTER_NAME="stop-cran", GIT_COMMITTER_EMAIL="stop-cran@list.ru")
assert git("rev-parse", "HEAD") == ns["remote"]() == BASE
assert not git("diff", "--name-only", "HEAD", "--", "kanji", "words", "strokes", "manifest.json")
inventory_path = ROOT.joinpath(*PREFIX.split("/")) / "inventory.json"
inventory = json.loads(inventory_path.read_bytes())
assert inventory["receiptSnapshot"] == BASE
manifest = (ROOT / "manifest.json").read_bytes()
run("git", "-c", "core.safecrlf=false", "add", "--", PREFIX)
paths = subprocess.check_output(
    ["git", "-c", "core.longpaths=true", "diff", "--cached", "--name-only", "-z"]
).decode("utf-8").strip("\0").split("\0")
expected = {PREFIX + name for name in inventory["files"]} | {PREFIX + "inventory.json"}
assert set(paths) == expected
for path in paths:
    raw = subprocess.check_output(["git", "-c", "core.longpaths=true", "show", ":" + path])
    relative = path.removeprefix(PREFIX)
    digest = (sha(inventory_path.read_bytes()) if relative == "inventory.json"
              else inventory["files"][relative]["sha256"])
    assert sha(raw) == digest, path
run("git", "diff", "--cached", "--check", "--",
    PREFIX + ".gitattributes", PREFIX + "inventory.json", PREFIX + "provenance.json")
ns["sign"]("Archive reviewed B208 public checkpoint")
receipt = ns["release"](BASE)
assert (ROOT / "manifest.json").read_bytes() == manifest
assert not git("diff", "--name-only", BASE, receipt["commit"], "--",
               "manifest.json", "kanji", "words", "strokes")
print(json.dumps({"checkpointArchiveCommit": receipt["commit"], "runId": receipt["runId"],
                  "archivedFiles": len(paths), "manifestSha256": sha(manifest),
                  "runtimeChanged": False, "comment": inventory["postedComment"]}))
