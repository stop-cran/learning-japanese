"""Deduplicate the printed candidate labels without dropping target membership."""
from pathlib import Path
import hashlib
import json
import re

F = Path(__file__).parent
source = F / "b205-gates-author-v1" / "word_quiz.txt"
out = F / "b205-author-meaning-tier-inventory-v2.json"
assert not out.exists()
raw = source.read_bytes()
rows, targets = {}, {}
target, meaning = None, False
for line_number, line in enumerate(raw.decode("utf-8").splitlines(), 1):
    if line.startswith("## reverse:"):
        target, meaning = None, False
        continue
    if line.startswith("## "):
        target = line[3:].split(" (", 1)[0]
        targets[target] = {"printedCandidates": 0}
    elif line.startswith("### "):
        meaning = target is not None and line.startswith("### meaning")
    elif meaning and line.startswith("scored slots needed:"):
        targets[target]["cutoffStatement"] = line
    elif meaning:
        match = re.fullmatch(r'  (\d+)  (.+?) \((.*?)\) "(.*?)"  shared tags=\[(.*?)\]', line)
        if match:
            score, word, reading, title, tags = match.groups()
            row = rows.setdefault(word, {"word": word, "reading": reading, "title": title, "targets": {}})
            assert row["reading"] == reading and row["title"] == title
            row["targets"][target] = {"score": int(score), "sourceLine": line_number, "sharedTags": tags}
            targets[target]["printedCandidates"] += 1
assert set(targets) == {"叶える", "叶う", "快哉", "啄木", "喬木", "嘉納", "圭角"}
record = {
    "source": str(source), "sourceSha256": hashlib.sha256(raw).hexdigest(),
    "targets": targets, "uniqueCandidates": len(rows),
    "rows": list(rows.values()),
    "priorV1Correction": "V1 included the separate reverse-analysis heading as an empty eighth target. No candidate row was added or removed; the original V1 output is retained.",
    "scope": "Complete literal candidate labels printed for the seven new meaning targets; not a new linguistic verdict or an exhaustive native-order reachability proof.",
}
out.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
text = F / "b205-author-meaning-tier-labels-v2.txt"
assert not text.exists()
text.write_text("\n".join(
    f'{row["word"]} ({row["reading"]}) — {row["title"]} — ' +
    ",".join(f'{target}:{data["score"]}' for target, data in row["targets"].items())
    for row in rows.values()
) + "\n", "utf-8", newline="\n")
codes = {"叶える": "E", "叶う": "U", "快哉": "K", "啄木": "T", "喬木": "J", "嘉納": "N", "圭角": "G"}
compact = F / "b205-author-meaning-tier-compact-v2.txt"
assert not compact.exists()
compact.write_text("Codes: " + "; ".join(code + "=" + word for word, code in codes.items()) + "\n" +
    "\n".join(f'{row["word"]}: {row["title"]} [' +
              "".join(codes[target] for target in row["targets"]) + "]" for row in rows.values()) +
    "\n", "utf-8", newline="\n")
print(json.dumps({"targets": targets, "uniqueCandidates": len(rows), "labels": str(text)}, ensure_ascii=False))
