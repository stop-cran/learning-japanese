"""Bind the unchanged author draft and expose the final unfiltered label delta."""
import hashlib
import json
import re
import subprocess
from pathlib import Path

F, root = Path(__file__).parent, Path.cwd()


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def save(name, value):
    path = F / name
    with path.open("x", encoding="utf-8", newline="\n") as stream:
        stream.write(json.dumps(value, ensure_ascii=False, indent=2) + "\n")


capture_path = F / "b200-author-draft-author-checked.json"
capture = json.loads(capture_path.read_bytes())
assert len(capture["files"]) == 55
head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root).decode().strip()
assert head == capture["baseCommit"]
for name, expected in capture["files"].items():
    raw = root.joinpath(*name.split("/")).read_bytes()
    assert sha(raw) == expected, name
manifest = json.loads((root / "manifest.json").read_bytes())
assert manifest["contentVersion"] == capture["contentVersion"]
runtime = [name for values in manifest.values() if isinstance(values, dict) for name in values]
assert len(runtime) == len(set(runtime)) == 11225

source_dir = F / "b200-native-source-c253e650"
receipt = json.loads((source_dir / "receipt.json").read_bytes())
extra = json.loads((source_dir / "quiz-builder-receipt.json").read_bytes())
assert receipt["androidSnapshot"] == extra["snapshot"]
rows = receipt["files"] + [
    {**extra, "file": "QuizBuilder.kt", "retrieval": "Fresh exact-pin serial REST retrieval."}
]
for row in rows:
    raw = (source_dir / row["file"]).read_bytes()
    assert sha(raw) == row["sha256"]
    assert len(raw) == row["bytes"]
    assert hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest() == row["gitBlob"]
    row["lines"] = len(raw.decode("utf-8").splitlines())
selectors = {}
for name in ("Words.kt", "KanjiReadings.kt", "QuizBuilder.kt"):
    retained = F / ("b192-native-" + name)
    assert retained.read_bytes() == (source_dir / name).read_bytes(), name
    selectors[retained.name] = sha(retained.read_bytes())
assert sha((source_dir / "changes.diff").read_bytes()) == receipt["diffSha256"]
save("b200-native-source-binding.json", {
    "contentSnapshot": None, "contentVersion": capture["contentVersion"],
    "uncommittedChangesIncluded": True, "baseCommit": head,
    "repository": receipt["repository"], "androidSnapshot": receipt["androidSnapshot"],
    "priorAndroidSnapshot": receipt["priorAndroidSnapshot"],
    "sourceDirectory": str(source_dir), "sourceFiles": rows,
    "retrievalReceipts": {name: sha((source_dir / name).read_bytes())
                          for name in ("receipt.json", "quiz-builder-receipt.json", "changes.diff")},
    "identicalSelectorInputs": selectors,
    "callerDelta": "Only the retained SrsMapping comparison changes: WordArticle.toEntity carries typingHint. WordEntity.toCard and the ten other pinned files are unchanged.",
    "limits": [
        "Four ten-file receipt sources reuse exact-pin captures; six were fresh retrieves. QuizBuilder is a separate fresh retrieve. Original retrieval times and scopes are preserved.",
        "Source identity is not a native execution, semantic port-equivalence proof or installed-device evidence.",
        "Python proof metadata retains its original source labels. Exact selector bytes and inspected caller delta bind the current pin without relabeling historical runs.",
        "The separate 32-pair JVM witness uses the actual extracted c253e650 parser/entity/WordQuizBuilder path with documented stand-ins, not Room/Compose/device execution."
    ]
})


def labels(folder):
    result = {}
    for path in sorted(folder.glob("labels-*.txt")):
        for line in path.read_text("utf-8").splitlines():
            match = re.fullmatch(r"L\d+ (.+?) — (.+)", line)
            assert match, line
            word, title = match.groups()
            assert word not in result
            result[word] = title
    return result


before_dir, after_dir = F / "b200-labels-before-followup", F / "b200-labels-author-checked"
before, after = labels(before_dir), labels(after_dir)
assert len(before) == 2777 and len(after) == 4084
changed = {word: [before[word], after[word]] for word in before.keys() & after.keys()
           if before[word] != after[word]}
assert not changed
added = {word: after[word] for word in sorted(after.keys() - before.keys())}
removed = {word: before[word] for word in sorted(before.keys() - after.keys())}
destination = F / "b200-label-delta-author-checked"
destination.mkdir(exist_ok=False)
part, current = 1, ""
for word, title in added.items():
    line = word + " — " + title + "\n"
    if len((current + line).encode("utf-8")) > 16000:
        (destination / f"added-{part:02d}.txt").write_text(current, "utf-8", newline="\n")
        part, current = part + 1, ""
    current += line
if current:
    (destination / f"added-{part:02d}.txt").write_text(current, "utf-8", newline="\n")
save("b200-label-delta-author-checked.json", {
    "baseCommit": head, "contentVersion": capture["contentVersion"],
    "proofSha256": sha((F / "b200-meaning-regressions.json").read_bytes()),
    "beforeInventorySha256": sha((before_dir / "inventory.json").read_bytes()),
    "afterInventorySha256": sha((after_dir / "inventory.json").read_bytes()),
    "beforeUniqueLabels": len(before), "afterUniqueLabels": len(after),
    "added": len(added), "removed": removed, "changed": changed,
    "parts": {p.name: {"sha256": sha(p.read_bytes()), "lines": len(p.read_text("utf-8").splitlines())}
              for p in sorted(destination.iterdir())},
    "limits": [
        "Exact word/title set difference with no semantic filtering; inspection is recorded separately.",
        "The final proof has 105 targets, compared with 76 before the thirty-two added guards; new baseline counterparts account for much of the larger union.",
        "A label inventory is not complete dictionary inspection or proof that every candidate is unambiguous."
    ]
})
save("b200-author-draft-integrity.json", {
    "baseCommit": head, "snapshot": None, "contentVersion": capture["contentVersion"],
    "uncommittedChangesIncluded": True, "captureSha256": sha(capture_path.read_bytes()),
    "verifiedChangedPaths": len(capture["files"]), "runtimeFiles": len(runtime),
    "evidence": "All 55 current raw path payloads match the final author capture. Capture hashes are raw bytes, unlike manifest hashes, which normalize CRLF to LF.",
    "limits": "Candidate commit, package check, independent reviews and publication remain separate gates."
})
print(json.dumps({"verifiedDraftPaths": 55, "runtimeFiles": len(runtime),
                  "nativeSources": len(rows), "addedLabels": len(added),
                  "removedLabels": len(removed), "deltaParts": part}, ensure_ascii=False))
