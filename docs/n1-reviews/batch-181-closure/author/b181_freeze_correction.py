"""Freeze the fourteen corrected paths against their verified proof hashes."""
import hashlib
import json
import subprocess
from pathlib import Path

root = Path.cwd()
files = Path(__file__).parent
proof = json.loads((files / "b181-confirmation-proofs.json").read_bytes())
expected = {
    "kanji/暑.md", "kanji/爽.md", "kanji/狩.md", "kanji/猟.md", "kanji/獲.md", "kanji/珠.md",
    "words/犠牲.md", "words/狩猟.md", "words/玉.md", "words/監獄.md", "words/真珠.md",
    "docs/n1-sources/batch-181-progress.json", "docs/n1-sources/batch-181-external-evidence.json",
    "manifest.json",
}


def git(*args):
    return subprocess.check_output(
        ["git", "-c", "core.longpaths=true", "-c", "core.autocrlf=false",
         "-c", "core.quotepath=false", *args]
    )


assert git("rev-parse", "HEAD").decode().strip() == proof["initialSnapshot"] == proof["checkedHead"]
assert not git("diff", "--cached", "--name-only").strip()
actual = set(git("ls-files", "-m", "-o", "--exclude-standard").decode("utf-8").splitlines())
assert actual == expected == set(proof["currentChangedFiles"])
for name in sorted(expected):
    assert hashlib.sha256((root / name).read_bytes()).hexdigest() == proof["currentChangedFiles"][name], name
git("add", "--", *sorted(expected))
assert set(git("diff", "--cached", "--name-only").decode("utf-8").splitlines()) == expected
for name in sorted(expected):
    assert git("show", ":" + name) == (root / name).read_bytes(), name
git("-c", "core.whitespace=cr-at-eol", "diff", "--cached", "--check")
print("Verified exact proof-bound staged bytes for all 14 B181 correction files.")
