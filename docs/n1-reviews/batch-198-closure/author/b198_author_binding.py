"""Bind retained and rerun checks to the exact final author draft."""
import difflib
import hashlib
import json
from pathlib import Path

root, files = Path.cwd(), Path(__file__).parent
sha = lambda data: hashlib.sha256(data).hexdigest()
old_name = "b198-author-draft-gates-fixed.json"
new_name = "b198-author-draft-author-round-1.json"
old = json.loads((files / old_name).read_bytes())
new = json.loads((files / new_name).read_bytes())
assert old["baseCommit"] == new["baseCommit"]
assert old["selectorHeaders"].keys() == new["selectorHeaders"].keys()
changed_headers = [p for p in old["selectorHeaders"]
                   if old["selectorHeaders"][p] != new["selectorHeaders"][p]]
assert changed_headers == ["kanji/鎮.md"], changed_headers
for name, digest in new["files"].items():
    assert sha((root / name).read_bytes()) == digest, name
word_headers = {p: v for p, v in new["selectorHeaders"].items() if p.startswith("words/")}
assert word_headers == {p: v for p, v in old["selectorHeaders"].items() if p.startswith("words/")}
meaning_name = "b198-meaning-regressions.json"
assert (files / meaning_name).read_bytes() == (
    files / "b198-qualified-proofs" / meaning_name).read_bytes()

changed_files = [p for p in new["files"] if new["files"][p] != old["files"][p]]
learner_diff = ""
for name in changed_files:
    if not name.startswith(("kanji/", "words/")):
        continue
    before = (files / "b198-author-draft-gates-fixed" / name).read_text("utf-8").splitlines(True)
    after = (root / name).read_text("utf-8").splitlines(True)
    learner_diff += "".join(difflib.unified_diff(
        before, after, fromfile="gates-fixed/" + name, tofile="author-round-1/" + name))
(files / "b198-author-round-1.diff").write_text(learner_diff, "utf-8", newline="\n")

inventory = json.loads((files / "b198-preview" / "inventory.json").read_bytes())
assert inventory["contentVersion"] == new["contentVersion"]
assert len(inventory["articles"]) == 37
for row in inventory["articles"]:
    assert row["rawSha256"] == sha((root / row["article"]).read_bytes())
render = json.loads((files / "b198-render-author-round-1" / "results.json").read_bytes())
scroll = json.loads((files / "b198-scroll-author-round-1" / "results.json").read_bytes())
assert render["contentVersion"] == scroll["contentVersion"] == new["contentVersion"]
assert len(render["captures"]) == 74 and len(scroll["records"]) == 21
for folder, rows in (("b198-render-author-round-1", render["captures"]),
                     ("b198-scroll-author-round-1", scroll["records"])):
    for row in rows:
        assert sha((files / folder / row["screenshot"]).read_bytes()) == row["screenshotSha256"]

gates = json.loads((files / "b198-gates-author-round-1" / "results.json").read_bytes())
assert gates == {"audit": 0, "quiz_safety": 0, "reading_exposure": 0, "reading_options": 0,
                 "lint": 1, "meta_scan": 0, "word_quiz": 0, "budget": 0, "grammar": 0}
proofs = [
    meaning_name, "b198-word-reading-proof.json", "b198-kanji-meaning-proof.json",
    "b198-reverse-kanji.json", "b198-local-proofs.json",
    "b198-meta-delta-" + new["contentVersion"] + ".json",
    "b198-readability-" + new["contentVersion"] + ".json",
    "b198-preview/inventory.json", "b198-render-author-round-1/results.json",
    "b198-scroll-author-round-1/results.json", "b198-author-round-1.diff",
]
for path in sorted((files / "b198-gates-author-round-1").iterdir()):
    if path.is_file():
        proofs.append(path.relative_to(files).as_posix())
record = {
    "baseCommit": new["baseCommit"], "contentVersion": new["contentVersion"],
    "capture": new_name, "captureSha256": sha((files / new_name).read_bytes()),
    "previousCapture": old_name, "previousCaptureSha256": sha((files / old_name).read_bytes()),
    "changedRuntimeAndSourcePaths": changed_files,
    "changedSelectorHeaders": changed_headers,
    "allWordHeadersUnchanged": len(word_headers),
    "wordHeaderDigest": sha(json.dumps(word_headers, sort_keys=True).encode("utf-8")),
    "wordMeaningExecution": {
        "inputContentVersion": old["contentVersion"],
        "reusedByUnchangedWordInputs": True,
        "reason": "The inspected word-meaning selector uses word headers. Every word header is identical; the sole changed kanji header adds a kanji-meaning exclusion. No fresh word-pair execution is claimed.",
        "pairs": 123, "directionalPartialCases": 246,
        "fullBeforeAndAfterDraws": 49200, "partialBeforeAndAfterDraws": 49200,
        "coverage": "Twelve new word targets have direct pairs. The separate 鎌 report is still required.",
    },
    "rerunOnThisDraft": ["word-reading", "kanji-meaning", "reverse-kanji", "raw gates",
                        "legacy diagnostic reconciliation", "metadata delta", "readability",
                        "37 desktop/mobile pages", "21 right-edge tables"],
    "proofSha256": {name: sha((files / name).read_bytes()) for name in proofs},
    "limits": [
        "Raw legacy lint remains red (42 errors/40 warnings); exact baseline/schema/alias reconciliation is not a lint pass.",
        "Native-order Python models and browser captures are not Android execution, phone acceptance or native-speaker certification.",
        "The unchanged word-pair proof retains its original counterfactual and approximation limitations.",
        "No independent review or publication has occurred."
    ],
}
out = files / "b198-evidence" / "author-final-binding.json"
assert not out.exists(), out
out.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"contentVersion": new["contentVersion"], "changedHeaders": changed_headers,
                  "unchangedWordHeaders": len(word_headers), "proofFiles": len(proofs)},
                 ensure_ascii=False))
