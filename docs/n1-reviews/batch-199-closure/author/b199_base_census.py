"""Count the accepted base from Git objects, independent of export-ignore."""
import hashlib
import json
import subprocess
from collections import Counter
from pathlib import Path

F = Path(__file__).parent
BASE = "8be6fc0e22dc1a0eea45ad2467f9b73316adb79b"
CANDIDATE = "a889f372d60b56792c7d8e768c6448e7d799aaf5"
digest = lambda data: hashlib.sha256(data).hexdigest()


def git(*args):
    return subprocess.check_output(
        ["git", "-c", "core.quotepath=false", "-c", "core.longpaths=true", *args])


raw = git("show", BASE + ":docs/n1-sources/source-index.json")
index = json.loads(raw)
pending = [row for row in index if row["statusAtFreeze"] == "pending"]
assert len(pending) == len({row["article"] for row in pending}) == 1228
preserved = [row for row in index if row["statusAtFreeze"] != "pending"]
assert len(preserved) == 4
paths = set(git("ls-tree", "-r", "--name-only", "-z", BASE, "--", "kanji").decode().split("\0"))
paths.discard("")
delivered = [row for row in pending if row["article"] in paths]
absent = [row for row in pending if row["article"] not in paths]
levels_raw = git("grep", "-n", "-e", "^jlpt:", BASE, "--", "kanji")
levels = {}
for line in levels_raw.decode("utf-8").splitlines():
    revision, article, line_number, declaration = line.split(":", 3)
    assert revision == BASE and article not in levels and line_number.isdigit()
    levels[article] = int(declaration.split(":", 1)[1].strip())
counts = Counter(levels[row["article"]] for row in delivered)
grades = Counter(int(row["metadata"]["grade"]) for row in absent)
assert counts == {1: 1002, 2: 6}
assert sum(counts.values()) == len(delivered) == 1008 and len(absent) == 220
assert sum(count for grade, count in grades.items() if grade <= 8) == 25
assert sum(count for grade, count in grades.items() if grade in {9, 10}) == 195
assert all(row["article"] in paths for row in preserved)
added = git("diff", "--diff-filter=A", "--name-only", BASE, CANDIDATE, "--", "kanji").decode().splitlines()
expected = {f"kanji/{glyph}.md" for glyph in "陣陪陳陵陶隆隷雅雌霊"}
assert set(added) == expected
assert expected <= {row["article"] for row in absent}
result = {
    "baseCommit": BASE, "candidate": CANDIDATE,
    "sourceIndexGitObject": git("rev-parse", BASE + ":docs/n1-sources/source-index.json").decode().strip(),
    "sourceIndexSha256": digest(raw),
    "baseKanjiTree": git("rev-parse", BASE + ":kanji").decode().strip(),
    "levelDeclarationsSha256": digest(levels_raw),
    "frozenPendingRows": len(pending), "baseDelivered": len(delivered),
    "deliveredLevels": dict(sorted(counts.items())),
    "preservedN2": [{"kanji": row["kanji"], "article": row["article"]}
                    for row in delivered if levels[row["article"]] == 2],
    "absent": len(absent), "absentGradeCounts": dict(sorted(grades.items())),
    "absentJoyo": 25, "absentNameUse": 195,
    "preExistingFrozenRows": len(preserved),
    "preExistingRowsPresent": [row["article"] for row in preserved],
    "yoException": {"present": "kanji/妖.md" in paths,
                    "inFrozenPendingRows": any(row["kanji"] == "妖" for row in pending)},
    "candidateAddsTenOfTheAbsentRows": sorted(added),
    "limits": "Exact accepted-base Git objects, not a local-file census or export archive. "
              "Presence and level accounting do not certify linguistic coverage or publish the candidate.",
}
out = F / "b199-base-census.json"
encoded = (json.dumps(result, ensure_ascii=False, indent=2) + "\n").encode()
if out.exists():
    assert out.read_bytes() == encoded
else:
    out.write_bytes(encoded)
print(json.dumps({"baseDelivered": len(delivered), "levels": dict(counts),
                  "absentJoyo": 25, "absentNameUse": 195,
                  "preservedN2": result["preservedN2"], "receipt": out.name}, ensure_ascii=False))
