"""Bind the final label delta, unchanged visual scope and inherited CRLF."""
import hashlib
import json
import re
import subprocess
from pathlib import Path

F, ROOT = Path(__file__).parent, Path.cwd()
sha = lambda raw: hashlib.sha256(raw).hexdigest()


def load_labels(folder):
    labels, by_id = {}, {}
    for path in sorted(folder.glob("labels-*.txt")):
        for line in path.read_text("utf-8").splitlines():
            match = re.fullmatch(r"(L\d+) (.+?) — (.+)", line)
            assert match, line
            identifier, word, title = match.groups()
            assert word not in labels
            labels[word], by_id[identifier] = title, word
    return labels, by_id


old_folder, new_folder = F / "b201-labels-curation", F / "b201-labels-final"
old, old_ids = load_labels(old_folder)
new, new_ids = load_labels(new_folder)
assert len(old) == 2889 and len(new) == 2911
assert all(old[word] == new[word] for word in old.keys() & new.keys())
delta = {
    "added": {word: new[word] for word in sorted(new.keys() - old.keys())},
    "removed": {word: old[word] for word in sorted(old.keys() - new.keys())},
    "existingTargets": {},
}
for path in sorted(old_folder.glob("target-*-01.txt")):
    target = path.name[len("target-"):-len("-01.txt")]
    before = json.loads("".join(p.read_text("utf-8") for p in
                              sorted(old_folder.glob(f"target-{target}-*.txt"))))
    after = json.loads("".join(p.read_text("utf-8") for p in
                             sorted(new_folder.glob(f"target-{target}-*.txt"))))
    changes = {}
    for key in before["vectors"]:
        a = {old_ids[item] for item in before["vectors"][key]}
        b = {new_ids[item] for item in after["vectors"][key]}
        if a != b:
            changes[key] = {
                "beforeCount": len(a), "afterCount": len(b),
                "added": {word: new[word] for word in sorted(b - a)},
                "removed": {word: old[word] for word in sorted(a - b)},
            }
    if changes:
        delta["existingTargets"][target] = changes
old_unpaired = json.loads((F / "b201-unguarded-meaning.json").read_bytes())
new_unpaired = json.loads((F / "b201-unguarded-meaning-labels.json").read_bytes())
assert old_unpaired["targets"] == new_unpaired["targets"]
delta["unpairedTargetVectorsUnchanged"] = True
delta["freshUnpairedProofSha256"] = sha((F / "b201-unguarded-meaning-labels.json").read_bytes())

old_preview = json.loads((F / "b201-preview" / "inventory.json").read_bytes())
new_preview = json.loads((F / "b201-preview-labels" / "inventory.json").read_bytes())
before = {row["article"]: row for row in old_preview["articles"]}
after = {row["article"]: row for row in new_preview["articles"]}
assert before.keys() == after.keys()
changed = [name for name in sorted(after) if before[name]["rawSha256"] != after[name]["rawSha256"]]
assert changed == ["kanji/麗.md", "words/沸騰.md", "words/高騰.md", "words/魂.md", "words/麻酔.md"]
for name in after.keys() - set(changed):
    assert before[name]["gfmSha256"] == after[name]["gfmSha256"]
delta["renderInspection"] = {
    "initial": "All 23 desktop/mobile pairs and all three table-edge sheets were inspected at curation 7d79a87f7ed74b58.",
    "freshPairedImagesRead": [10, 15, 19, 20, 22],
    "freshTableEdgeSheetsRead": [3],
    "changedArticles": changed,
    "unchangedRawArticlesAndRenderedBodies": 18,
    "currentCaptures": 46, "currentWheelChecks": 12,
    "result": "No new layout failure observed. The changed 麗 note now points to the reading table; 麻酔's spelling distinction is readable at both widths.",
    "limits": "Headless Edge/GitHub Markdown, not native Android or phone acceptance. Fresh inspection is five paired articles, not a second manual inspection of all 23.",
}
raw_check = subprocess.run(
    ["git", "-c", "core.autocrlf=false", "diff", "--check"], capture_output=True)
(F / "b201-default-whitespace.txt").write_bytes(raw_check.stdout + raw_check.stderr)
assert raw_check.returncode == 2
diagnostics = re.findall(r"^(.+?):(\d+): trailing whitespace\.$",
                         raw_check.stdout.decode("utf-8"), flags=re.M)
assert len(diagnostics) == 6 and {name for name, _ in diagnostics} == {"kanji/上.md", "kanji/高.md"}
line_endings = {}
base = "20a0dc460f0ec0c8fcc42fc3c99fa2508023edc3"
for name in ("kanji/上.md", "kanji/高.md"):
    before = subprocess.check_output(["git", "show", base + ":" + name])
    after = (ROOT / name).read_bytes()
    assert before.count(b"\r\n") == before.count(b"\n") > 0
    assert after.count(b"\r\n") == after.count(b"\n")
    for path, number in diagnostics:
        if path == name:
            line = after.splitlines(keepends=True)[int(number) - 1]
            assert line.endswith(b"\r\n") and not line[:-2].endswith((b" ", b"\t"))
    line_endings[name] = {"baseCrlfLines": before.count(b"\r\n"),
                          "currentCrlfLines": after.count(b"\r\n")}
checked = subprocess.run(
    ["git", "-c", "core.autocrlf=false",
     "-c", "core.whitespace=blank-at-eol,blank-at-eof,space-before-tab,cr-at-eol",
     "diff", "--check"], capture_output=True)
assert checked.returncode == 0 and not checked.stdout and not checked.stderr
delta["whitespace"] = {
    "defaultExit": 2, "diagnostics": diagnostics, "preservedLineEndings": line_endings,
    "crAtEolAwareExit": 0,
    "reason": "Six added lines retain the two baseline files' CRLF. No trailing ASCII space or tab; standard whitespace checks are retained while recognizing CRLF.",
}
delta["kanjiProofCaptionErratum"] = {
    "original": "The original proof said ten new kanji but processed the actual five members and seventeen pairs.",
    "corrected": "The current regenerated proof says five. Original evidence remains in b201-proofs-curation.",
}
destination = F / "b201-final-author-delta.json"
assert not destination.exists()
destination.write_text(json.dumps(delta, ensure_ascii=False, indent=2) + "\n", "utf-8")
print(json.dumps({
    "addedLabels": delta["added"], "removedLabels": delta["removed"],
    "changedTargetCount": len(delta["existingTargets"]),
    "changedTargets": sorted(delta["existingTargets"]),
    "unpairedTargetVectorsUnchanged": True,
    "freshPairedImagesRead": 5, "unchangedRawArticlesAndRenderedBodies": 18,
    "defaultWhitespaceDiagnostics": 6, "crAtEolAwareExit": 0,
}, ensure_ascii=False))
