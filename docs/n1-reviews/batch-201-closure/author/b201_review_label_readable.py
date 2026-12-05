"""Project both new target vectors without repeating their shared label text."""
import hashlib
import json
from pathlib import Path

F = Path(__file__).parent
source = F / "b201-review-label-delta.json"
delta = json.loads(source.read_bytes())
targets = delta["newTargetVectors"]
assert set(targets) == {"悪霊", "発酵"}
labels = {}
for fields in targets.values():
    for vector in fields.values():
        for word, title in vector.items():
            assert word not in labels or labels[word] == title
            labels[word] = title
assert len(labels) == 1854
identifiers = {word: f"R{i:04d}" for i, word in enumerate(sorted(labels), 1)}
out = F / "b201-review-label-readable"
out.mkdir(exist_ok=False)


def parts(prefix, lines):
    part, data = 1, ""
    for line in lines:
        if len((data + line).encode("utf-8")) > 13000:
            (out / f"{prefix}-{part:02d}.txt").write_text(data, "utf-8", newline="\n")
            part, data = part + 1, ""
        data += line
    if data:
        (out / f"{prefix}-{part:02d}.txt").write_text(data, "utf-8", newline="\n")


parts("labels", (f"{identifiers[word]} {word} — {labels[word]}\n" for word in sorted(labels)))
projection = {
    "sourceSha256": hashlib.sha256(source.read_bytes()).hexdigest(),
    "contentVersion": delta["contentVersion"],
    "scope": "All 1854 distinct labels in the two new target roles, unfiltered and not a semantic verdict.",
    "vectors": {},
}
for target, fields in targets.items():
    tier = set(fields["currentModeledTier"])
    row = {}
    for name, vector in fields.items():
        words = set(vector)
        assert words <= tier
        if name == "currentModeledTier" and len(words) == len(labels):
            row[name] = {"allLabels": True, "count": len(words)}
        elif len(words) > len(tier) // 2 and len(words) > 10:
            row[name] = {
                "currentModeledTierExcept": [identifiers[x] for x in sorted(tier - words)],
                "count": len(words),
            }
        else:
            row[name] = {"ids": [identifiers[x] for x in sorted(words)], "count": len(words)}
    projection["vectors"][target] = row
projection["existingTargetChanges"] = delta["existingTargetChanges"]
projection["reverseMeaning"] = delta["reverseMeaning"]
parts("vectors", [json.dumps(projection, ensure_ascii=False, indent=2) + "\n"])
inventory = {
    path.name: {
        "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        "bytes": path.stat().st_size,
        "lines": len(path.read_text("utf-8").splitlines()),
    }
    for path in sorted(out.iterdir())
}
(out / "inventory.json").write_text(
    json.dumps(inventory, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n"
)
print(json.dumps({"labels": len(labels), "parts": inventory}, ensure_ascii=False))
