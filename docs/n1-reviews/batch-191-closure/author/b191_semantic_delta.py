"""Present the corrected-snapshot semantic evidence without duplicating old vectors."""
from pathlib import Path
import difflib
import hashlib
import json
import subprocess

from b191_semantic_dossier import FIELDS

files = Path(__file__).parent
head = subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip()
assert head == "6addb7535f4eed4299e389316620d6cf31bc8fec"
out = files / ("b191-semantic-delta-" + head[:12])
assert not out.exists(), out
before_path = files / "b191-meaning-regressions.json"
after_path = files / "b191-meaning-regressions-review-correction.json"
before, after = (json.loads(path.read_bytes()) for path in (before_path, after_path))
assert after["snapshot"] == head
confirmation = files / ("b191-confirmation-" + head[:12])
documents = {}
for name in ("snapshot.txt", "actual-diff.txt", "hash-bindings.json", "kanji-朗.md", "words-託す.md"):
    documents[name] = (confirmation / name).read_text("utf-8")
# The consistency continuation receives only its own earlier facet reports.
documents["snapshot.txt"] = (
    f"Current snapshot: {head}\nInitial shared snapshot: fca8ad2e48d4a892fa5272d3510eb670d62a1e45\n"
    f"Content version: {after['contentVersion']}\n"
    "This is the correction overlay on the immutable b191-semantic-fca8ad2e48d4 dossier.\n"
    "Review only the remaining consistency/quiz-semantic scope and confirm the two original GPT findings. "
    "Original source-coverage work is supplied prior evidence, not a fresh claim by the continuation reviewer.\n"
    "The other facets' reports are not included. Complete initial articles remain in b191-packet-fca8ad2e48d4; "
    "the two complete current articles and actual four-file diff are here.\n"
    "Changed/new vectors below retain all four evidence fields separately. Combine them with unchanged old vectors, "
    "not with a selected or semantically filtered subset. Samples and modeled tiers are not exhaustive native reachability.\n"
)
for stage in ("initial", "addendum"):
    documents[f"previous-gpt-{stage}.md"] = (
        files / "b191-review-runs" / f"gpt-{stage}-1.md"
    ).read_text("utf-8")


def vectors(record):
    result = {}
    for row in record["targets"]:
        vector = {field: {(item["word"], item["title"]) for item in row[field]} for field in FIELDS}
        if row["target"] in result:
            assert result[row["target"]] == vector
        result[row["target"]] = vector
    return result


old_vectors, new_vectors = vectors(before), vectors(after)
assert not old_vectors.keys() - new_vectors.keys()
old_pairs = {tuple(pair) for pair in before["pairs"]}
new_pairs = {tuple(pair) for pair in after["pairs"]}
assert new_pairs - old_pairs == {tuple(sorted(("託す", "送る")))}
assert not old_pairs - new_pairs
unchanged, changed, added = [], [], []
blocks = []
for target, vector in sorted(new_vectors.items()):
    previous = old_vectors.get(target)
    if previous == vector:
        unchanged.append(target)
        continue
    (added if previous is None else changed).append(target)
    blocks.append(f"\nTARGET {target}; {'NEW complete vector' if previous is None else 'CHANGED field deltas'}\n")
    for field in FIELDS:
        if previous is None:
            blocks.append(field + ":\n" + "".join(f"{word} | {title}\n" for word, title in sorted(vector[field])))
        else:
            added_labels = vector[field] - previous[field]
            removed_labels = previous[field] - vector[field]
            blocks.append(field + f": +{len(added_labels)} -{len(removed_labels)}\n"
                          + "".join(f"+ {word} | {title}\n" for word, title in sorted(added_labels))
                          + "".join(f"- {word} | {title}\n" for word, title in sorted(removed_labels)))
parts, part = [], ""
for block in blocks:
    for line in block.splitlines(keepends=True):
        assert len(line.encode("utf-8")) <= 15000
        if len((part + line).encode("utf-8")) > 15500:
            parts.append(part)
            part = ""
        part += line
if part:
    parts.append(part)
for index, text in enumerate(parts, 1):
    documents[f"vector-delta-{index:02d}.txt"] = text
summary = {
    "snapshot": head, "contentVersion": after["contentVersion"],
    "oldTargets": len(old_vectors), "currentTargets": len(new_vectors),
    "unchangedTargets": unchanged, "changedTargets": changed, "newTargets": added,
    "currentDirectPairs": len(new_pairs),
    "newDirectPair": ["託す", "送る"],
    "currentDirectionalPartialFixtures": len(after["partialPoolChecks"]),
    "newPairFixtures": [row for row in after["partialPoolChecks"]
                        if {row["target"], row["forbidden"]} == {"託す", "送る"}],
    "oldProofSha256": hashlib.sha256(before_path.read_bytes()).hexdigest(),
    "currentProofSha256": hashlib.sha256(after_path.read_bytes()).hexdigest(),
}
assert len(summary["newPairFixtures"]) == 2
assert all(not row["afterDrawable"] and row["afterWrongChoices"] == 2
           for row in summary["newPairFixtures"])
documents["vector-binding.json"] = json.dumps(summary, ensure_ascii=False, indent=2) + "\n"
old_gate = (files / "b191-gates-corrected/word_quiz.txt").read_text("utf-8-sig")
new_gate = (files / "b191-gates-review-correction/word_quiz.txt").read_text("utf-8-sig")
documents["printed-word-audit.diff"] = "".join(difflib.unified_diff(
    old_gate.splitlines(True), new_gate.splitlines(True),
    fromfile="initial-word-quiz.txt", tofile="corrected-word-quiz.txt"
)) or "The complete printed word audit is byte-equal after newline normalization.\n"
green_path = files / "b191-takusu-okuru-green.json"
green = json.loads(green_path.read_bytes())
bound = {}
for path, digest in green["runtimePaths"].items():
    checkout = (Path.cwd() / path).read_bytes()
    committed = subprocess.check_output(["git", "show", head + ":" + path])
    assert hashlib.sha256(checkout).hexdigest() == digest
    assert checkout.replace(b"\r\n", b"\n") == committed.replace(b"\r\n", b"\n")
    bound[path] = {
        "greenAndCurrentCheckoutSha256": digest,
        "committedBlobSha256": hashlib.sha256(committed).hexdigest(),
        "manifestHash": hashlib.sha256(committed.replace(b"\r\n", b"\n")).hexdigest(),
    }
documents["direct-regression.json"] = json.dumps({
    "currentSnapshot": head, "greenRecord": green, "byteContinuity": bound,
    "limits": "The original green record names its then-HEAD and working-tree hashes; exact byte continuity to the current signed commit is established above. It is not relabeled as a newly run native test.",
}, ensure_ascii=False, indent=2) + "\n"
documents["proof-label-correction.json"] = (files / "b191-proof-metadata-correction.json").read_text("utf-8")
for name, text in documents.items():
    assert len(text.encode("utf-8")) <= 17000, (name, len(text.encode("utf-8")))
out.mkdir()
for name, text in documents.items():
    (out / name).write_text(text, "utf-8", newline="\n")
inventory = {
    name: {"bytes": len(text.encode("utf-8")), "lines": len(text.splitlines()),
           "sha256": hashlib.sha256(text.encode("utf-8")).hexdigest()}
    for name, text in documents.items()
}
(out / "inventory.json").write_text(json.dumps(inventory, ensure_ascii=False, indent=2) + "\n", "utf-8")
print(json.dumps({key: summary[key] for key in ("snapshot", "oldTargets", "currentTargets",
                                             "changedTargets", "newTargets",
                                             "currentDirectPairs")}, ensure_ascii=False))
