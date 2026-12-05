"""Compare all exact label vectors with the initial signed review candidate."""
import hashlib
import json
import re
from pathlib import Path

F = Path(__file__).parent
old_folder, new_folder = F / "b201-labels-final", F / "b201-labels-review-final"


def load(folder):
    labels = {}
    for path in sorted(folder.glob("labels-*.txt")):
        for line in path.read_text("utf-8").splitlines():
            identifier, text = line.split(" ", 1)
            word, title = text.split(" — ", 1)
            assert identifier not in labels
            labels[identifier] = {"word": word, "title": title}
    vectors = {}
    for path in sorted(folder.glob("target-*-01.txt")):
        record = json.loads("".join(p.read_text("utf-8")
                                   for p in sorted(folder.glob(path.name[:-6] + "*.txt"))))
        vectors[record["target"]] = {
            key: {labels[value]["word"]: labels[value]["title"] for value in values}
            for key, values in record["vectors"].items()
        }
    reverse = set()
    for path in sorted(folder.glob("reverse-meaning-*.txt")):
        for line in path.read_text("utf-8").splitlines():
            match = re.fullmatch(r"(.+?) shown for (L\d+) (.+?) — (.+)", line)
            assert match, line
            candidate, identifier, target, title = match.groups()
            assert labels[identifier] == {"word": target, "title": title}
            reverse.add((candidate, target, title))
    return labels, vectors, reverse


old_labels, old, old_reverse = load(old_folder)
new_labels, new, new_reverse = load(new_folder)
assert old_labels == new_labels and len(new_labels) == 2911
assert len(old) == 33 and len(new) == 35
assert old.keys() <= new.keys()
changes = {}
for target in sorted(old):
    fields = {}
    for key in old[target]:
        before, after = old[target][key], new[target][key]
        assert all(before[word] == after[word] for word in before.keys() & after.keys())
        if before != after:
            fields[key] = {
                "beforeCount": len(before), "afterCount": len(after),
                "added": {word: after[word] for word in sorted(after.keys() - before.keys())},
                "removed": {word: before[word] for word in sorted(before.keys() - after.keys())},
            }
    if fields:
        changes[target] = fields
record = {
    "initialSnapshot": "39c357fdff8467546d66eb18c2460b8c25e2408a",
    "contentVersion": "53b2f55f4b9cc825",
    "same2911LabelsAndIdentifiers": True,
    "oldTargetCount": len(old), "currentTargetCount": len(new),
    "existingTargetChanges": changes,
    "newTargetVectors": {name: new[name] for name in sorted(new.keys() - old.keys())},
    "reverseMeaning": {
        "beforeCount": len(old_reverse), "afterCount": len(new_reverse),
        "added": sorted(new_reverse - old_reverse), "removed": sorted(old_reverse - new_reverse),
    },
    "inputInventories": {
        folder.name: hashlib.sha256((folder / "inventory.json").read_bytes()).hexdigest()
        for folder in (old_folder, new_folder)
    },
    "limits": "Unfiltered exact-vector comparison. Modeled cutoff changes and finite samples do not establish exhaustive reachability or new semantic safety.",
}
out = F / "b201-review-label-delta.json"
assert not out.exists()
out.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
text = json.dumps(record, ensure_ascii=False, indent=1) + "\n"
part, lines = 1, ""
for line in text.splitlines(keepends=True):
    if len((lines + line).encode("utf-8")) > 16000:
        (F / f"b201-review-label-delta-{part:02d}.txt").write_text(lines, "utf-8", newline="\n")
        part, lines = part + 1, ""
    lines += line
(F / f"b201-review-label-delta-{part:02d}.txt").write_text(lines, "utf-8", newline="\n")
print(json.dumps({
    "sameLabels": len(new_labels), "changedExistingTargets": sorted(changes),
    "newTargets": sorted(new.keys() - old.keys()), "reverseMeaning": record["reverseMeaning"],
    "inspectionParts": part,
}, ensure_ascii=False))
