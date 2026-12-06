"""Print exact, bounded meaning-label inventories; no semantic filtering."""
import hashlib
import json
import sys
from pathlib import Path

root, files = Path.cwd(), Path(__file__).parent
label = sys.argv[1]
out = files / ("b203-labels-" + label)
out.mkdir(exist_ok=False)
proof = json.loads((files / "b203-author-curated-meaning-regressions.json").read_bytes())
ledger = json.loads((root / "docs/n1-sources/batch-203-progress.json").read_bytes())
new = {Path(row["article"]).stem for row in ledger["supportMappings"] if row["newArticle"]}
fields = ("currentModeledTier", "newAtPrintedCutoff", "newSampledLabels", "sampledOutsidePrintedTier")
unique = {}
for row in proof["targets"]:
    value = {key: row[key] for key in fields}
    if row["target"] in unique:
        assert unique[row["target"]] == value
    unique[row["target"]] = value
unguarded = files / "b203-author-curated-unguarded-meaning.json"
if unguarded.exists():
    for row in json.loads(unguarded.read_bytes())["targets"]:
        assert row["target"] not in unique
        unique[row["target"]] = {key: value for key, value in row.items() if key != "target"}
labels = {}
for row in unique.values():
    for candidates in row.values():
        for candidate in candidates:
            word, title = candidate["word"], candidate["title"]
            assert word not in labels or labels[word] == title
            labels[word] = title
import re
reverse_log = (files / "b203-gates-author-curated" / "word_quiz.txt").read_text("utf-8")
reverse_text = reverse_log.split("## reverse: existing words whose quizzes can draw a listed word", 1)[1]
meaning_text = reverse_text.split("### reading quiz:", 1)[0]
declared_count = int(re.search(r"meaning quizzes: (\d+)", meaning_text).group(1))
reverse_pairs = []
for line in meaning_text.splitlines():
    if "shown for" not in line:
        continue
    match = re.fullmatch(r'  (.+?) \(.+?\) "(.+?)"  shown for  (.+?) \(.+?\) "(.+?)"  \[score .+\]', line)
    assert match, line
    candidate, candidate_title, target, target_title = match.groups()
    assert candidate in new and target not in new
    for word, title in ((candidate, candidate_title), (target, target_title)):
        assert word not in labels or labels[word] == title, (word, title)
        labels[word] = title
    reverse_pairs.append((candidate, target, target_title))
assert len(reverse_pairs) == declared_count
ids = {word: f"L{number:04d}" for number, word in enumerate(sorted(labels), 1)}


def chunks(prefix, lines, limit=16000):
    part, data = 1, ""
    for line in lines:
        line = line.rstrip() + "\n"
        assert len(line.encode("utf-8")) <= limit
        if len((data + line).encode("utf-8")) > limit:
            (out / f"{prefix}-{part:02d}.txt").write_text(data, "utf-8", newline="\n")
            part, data = part + 1, ""
        data += line
    if data:
        (out / f"{prefix}-{part:02d}.txt").write_text(data, "utf-8", newline="\n")


chunks("labels", [f"{ids[word]} {word} — {labels[word]}" for word in sorted(labels)])
for target, vectors in sorted(unique.items()):
    record = {"target": target, "newArticle": target in new,
              "vectors": {key: [ids[c["word"]] for c in value] for key, value in vectors.items()}}
    chunks("target-" + target, json.dumps(record, ensure_ascii=False, indent=1).splitlines())
new_detail = []
for target in sorted(new & unique.keys()):
    vectors = unique[target]
    new_detail.append(f"\nTARGET {target}; modeled candidates {len(vectors['currentModeledTier'])}")
    if len(vectors["currentModeledTier"]) <= 100:
        new_detail.extend(f"{c['word']} — {c['title']}" for c in vectors["currentModeledTier"])
    else:
        new_detail.append("See the complete unfiltered labels inventory and this target's exact ID vector.")
    for key in ("newAtPrintedCutoff", "newSampledLabels", "sampledOutsidePrintedTier"):
        candidates = vectors.get(key, [])
        new_detail.append(f"{key}: {len(candidates)}")
        if len(candidates) <= 100:
            new_detail.extend(f"{c['word']} — {c['title']}" for c in candidates)
chunks("new-targets", new_detail)
chunks("reverse-meaning", [
    f"{candidate} shown for {ids[target]} {target} — {title}"
    for candidate, target, title in reverse_pairs
])
kanji = json.loads((files / "b203-author-curated-kanji-meaning-proof.json").read_bytes())
chunks("kanji-full", json.dumps(kanji["fullPoolChecks"], ensure_ascii=False, indent=1).splitlines())
inventory = {
    path.name: {"sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
                "bytes": path.stat().st_size, "lines": len(path.read_text("utf-8").splitlines())}
    for path in sorted(out.iterdir())
}
(out / "inventory.json").write_text(json.dumps(inventory, ensure_ascii=False, indent=2) + "\n", "utf-8")
print(json.dumps({"folder": str(out), "targets": len(unique), "labels": len(labels), "reversePairs": len(reverse_pairs),
                  "unpairedNewTargets": sorted(new - unique.keys()),
                  "labelShards": len(list(out.glob("labels-*.txt"))),
                  "newTargetShards": len(list(out.glob("new-targets-*.txt")))}, ensure_ascii=False))
