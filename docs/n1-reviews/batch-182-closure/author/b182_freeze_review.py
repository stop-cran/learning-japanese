"""Freeze only the reviewed corrections, preserving initial bytes and identities."""
import json
import subprocess
from pathlib import Path

import yaml

root = Path.cwd()
files = Path(__file__).parent
initial = json.loads((files / "b182-panel-state.json").read_bytes())["snapshot"]


def git(*args):
    return subprocess.check_output(
        ["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false", *args])


assert git("rev-parse", "HEAD").decode().strip() == initial
assert not git("diff", "--cached", "--name-only").strip()
articles = {f"kanji/{ch}.md" for ch in "然愚病音疎瑠疾痴"}
articles |= {f"words/{word}.md" for word in
             ("装甲", "免疫", "瑠璃", "疫病", "天然痘", "音痴", "疾患", "愚痴")}
paths = articles | {"manifest.json"} | {
    f"docs/n1-sources/batch-182-{suffix}" for suffix in
    ("progress.json", "jmdict-selection.json", "jmdict.xml", "external-evidence.json")}
actual = set(git("ls-files", "-m", "-o", "--exclude-standard").decode().splitlines())
assert actual == paths and len(paths) == 21, (actual - paths, paths - actual)
for name in sorted(articles):
    before_bytes = git("show", initial + ":" + name)
    path = root / name
    before = yaml.safe_load(before_bytes.decode("utf-8").split("---", 2)[1])
    after = yaml.safe_load(path.read_text("utf-8").split("---", 2)[1])
    if name in ("words/瑠璃.md", "words/疫病.md"):
        added = "紺" if name == "words/瑠璃.md" else "天然痘"
        assert after["quiz_exclusions"] == before["quiz_exclusions"] + [added]
        after["quiz_exclusions"] = before["quiz_exclusions"]
    if name == "words/音痴.md":
        assert before["title"] == "tone-deafness; ineptness in a field"
        assert after["title"] == "tone-deafness"
        after["title"] = before["title"]
    assert before == after, name
    payload = path.read_bytes().replace(b"\r\n", b"\n")
    if b"\r\n" in before_bytes:
        assert before_bytes.count(b"\r\n") == before_bytes.count(b"\n"), name
        payload = payload.replace(b"\n", b"\r\n")
    if payload != path.read_bytes():
        path.write_bytes(payload)
        print("Restored initial line-ending style:", name)
git("-c", "core.autocrlf=false", "add", "--", *sorted(paths))
assert set(git("diff", "--cached", "--name-only").decode().splitlines()) == paths
for name in paths:
    assert git("show", ":" + name) == (root / name).read_bytes(), name
git("-c", "core.whitespace=cr-at-eol", "diff", "--cached", "--check")
print("Verified exact staged bytes for 21 B182 review-correction files; 16 learner articles.")
