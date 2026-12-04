"""Verify the bounded repair, source accounting and final native-input binding from Git."""
import hashlib
import io
import json
from pathlib import Path
import subprocess
import sys

import yaml
sys.path.insert(0, str(Path.cwd() / "tools"))
from content_packages import manifest_entries

f = Path(__file__).parent
base = "55f0e01814ffe56766b00faf4d07cfb8f56c6a4c"
final = "3beafeb0a4cec1329794c5465416943a75e44b9a"
git = lambda *a, data=None: subprocess.check_output(["git", "-c", "core.quotepath=false", *a], input=data)
sha = lambda b: hashlib.sha256(b).hexdigest()
assert git("rev-parse", "HEAD").decode().strip() == final
paths = git("diff", "--name-only", base, final).decode().splitlines()
changed = {"kanji/" + ch + ".md" for ch in "冠刈惰慕鹿"}
assert set(paths) == changed | {"manifest.json"}
for path in changed:
    headers = [yaml.safe_load(git("show", rev + ":" + path).decode().replace("\r\n", "\n").split("---\n", 2)[1])
               for rev in (base, final)]
    assert headers[0].pop("distractors") != headers[1].pop("distractors")
    assert headers[0] == headers[1]
tree = [s.split(b"\t", 1) for s in git("ls-tree", "-r", "-z", final, "--", "kanji").split(b"\0")
        if s.endswith(b".md")]
stream = io.BytesIO(git("cat-file", "--batch", data=b"".join(meta.split()[2] + b"\n" for meta, _ in tree)))
cards = {}
for meta, path in tree:
    oid, typ, size = stream.readline().split()
    assert oid == meta.split()[2] and typ == b"blob"
    raw = stream.read(int(size))
    assert stream.read(1) == b"\n"
    fm = yaml.safe_load(raw.decode().replace("\r\n", "\n").split("---\n", 2)[1])
    assert path.decode() == "kanji/" + fm["kanji"] + ".md"
    cards[fm["kanji"]] = fm
assert not stream.read()
rrows, mrows = [], []
for ch, row in sorted(cards.items()):
    on, kun = row.get("onyomi", []), row.get("kunyomi", [])
    rf = (on, kun, row.get("quizOnyomi", on), row.get("quizKunyomi", kun),
          row.get("distractors", []), row.get("tags", []))
    mf = (row.get("tags", []), row.get("distractors", []), row.get("quiz_exclusions", []))
    rrows.append("\t".join([ch, *map("\x1f".join, rf)]))
    mrows.append("\t".join([ch, row["title"], *map("\x1f".join, mf)]))
rd, md = [("\n".join(rows) + "\n").encode() for rows in (rrows, mrows)]
actual = json.loads((f / "issue72-actual-native-75c1e0341e31.json").read_bytes())
assert sha(rd) == actual["readingInputSha256"] and sha(md) == actual["meaningInputSha256"]
assert sum(row["testedSeeds"] for row in actual["reading"]) == 9216
assert sum(row["seeds"] for row in actual["meaning"]) == 640
assert sum(len(row["quartets"]) for row in actual["meaning"]) == 120
for row in actual["reading"]:
    assert row["alternate"] not in row["fixedChoicesAtOriginalBadSeed"]
    if row["originalBadSeed"] is not None:
        assert len(row["fixedChoicesAtOriginalBadSeed"]) == 4
for folder in ("docs", "words", "strokes", "articles"):
    assert git("rev-parse", base + ":" + folder) == git("rev-parse", final + ":" + folder)
index = json.loads(git("show", final + ":docs/n1-sources/source-index.json"))
pending = [r for r in index if r["statusAtFreeze"] == "pending"]
delivered = [r for r in pending if r["kanji"] in cards]
remaining = [r for r in pending if r["kanji"] not in cards]
assert (len(pending), len(delivered), len(remaining)) == (1228, 988, 240)
assert sum(cards[r["kanji"]]["jlpt"] == 2 for r in delivered) == 6
assert sum(int(r["metadata"]["grade"]) <= 8 for r in remaining) == 45
old, new = [json.loads(git("show", rev + ":manifest.json")) for rev in (base, final)]
old_entries, new_entries = manifest_entries(old), manifest_entries(new)
assert old_entries.keys() == new_entries.keys()
assert {p for p in new_entries if old_entries[p] != new_entries[p]} == changed
result = dict(base=base, candidate=final, contentVersion=new["contentVersion"],
    manifestSha256=sha(git("show", final + ":manifest.json")), runtimeFiles=len(new_entries),
    filesSectionEntries=len(new["files"]),
    runtimeFilesAdded=0, runtimeFilesRemoved=0, runtimeFilesModified=sorted(changed),
    unchangedNonDistractorHeaders=5, kanjiCards=len(cards), nativeExecutedAt=actual["actualCommit"],
    readingInputBytes=len(rd), readingInputSha256=sha(rd), meaningInputBytes=len(md), meaningInputSha256=sha(md),
    delivered=988, deliveredN1=982, retainedN2=6, remaining=240, remainingJoyo=45, remainingNameUse=195,
    preservedSubtrees=["docs", "words", "strokes", "articles"],
    supersedes="issue72-integrity-3beafeb0a4ce.json: that report mislabeled the 10,017-entry files section as the complete runtime inventory.",
    limits="Git/input integrity, not a second native execution, linguistic review or publication.")
output = f / ("issue72-integrity-" + final[:12] + "-v2.json")
assert not output.exists()
output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", "utf-8")
print(json.dumps(result, ensure_ascii=False))
