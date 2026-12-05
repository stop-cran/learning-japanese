"""Isolate corrected B199 evidence and consolidate already inspected families."""
import hashlib
import json
import subprocess
from pathlib import Path

F = Path(__file__).parent
root = Path.cwd()
initial = "a889f372d60b56792c7d8e768c6448e7d799aaf5"
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == initial
checks = F / "b199-review-checks"
preview = F / "b199-review-preview"
assert not checks.exists() and not preview.exists()
digest = lambda data: hashlib.sha256(data).hexdigest()

selection_path = root / "docs/n1-sources/batch-199-jmdict-selection.json"
ledger_path = root / "docs/n1-sources/batch-199-progress.json"
selection = json.loads(selection_path.read_bytes())
ledger = json.loads(ledger_path.read_bytes())
inspection = selection["inspection"]
assert inspection == ledger["sources"]["dictionaryChecks"]
known = set(inspection["knownCompleteFamiliesRead"])
overlap = set(inspection["overlapFollowup"]["entryIds"])
selected = set(selection["entryIds"])
assert len(known) == 216 and len(selected) == 134
all_read = known | overlap | selected
assert len(all_read) == 238 and len(all_read - {"1440660"}) == 237
inspection.update(
    knownCompleteFamiliesRead=sorted(all_read),
    pendingFamilyParts=0,
    completeFamiliesRead=134,
    completeAuthorFamiliesInspectedAcrossPackets=238,
    method=(
        "Eight initial candidate parts (179 complete families), five additional baseline "
        "parts (37 families), one final-reference part (three families), and five complete "
        "overlap-followup parts (28 families, 18 additional) fully read. Review follow-up "
        "reread eight complete families and added 展覧会 (1440660). The final 134-family "
        "selection is a subset of 238 inspected families. The consolidated inventory "
        "includes the earlier 216-entry list, three final-reference families, 18 additional "
        "overlap families and one review addition."
    ),
)
selection["packetSha256"] = digest((root / "docs/n1-sources/batch-199-jmdict.xml").read_bytes())
assert selection["packetSha256"] == "943d55ef9eecc9932b17c611a4b09dd6db694182b094a31552e1d7cc7ebb9bc7"
selection["requestedForms"]["展覧会"] = ["1440660"]
ledger["sources"]["dictionaryChecks"] = inspection

names = [
    "b199_checks.py", "b193_checks.py", "b172_gates.py", "b191_extra_proofs.py",
    "b190_meaning_regressions.py", "b176_meaning_regressions.py",
    "b173_meaning_regressions.py", "b190-kanji-meaning-effective.py",
    "b190-reverse-effective.py", "b171_reverse_kanji.py",
    "b192-word-reading-effective.py", "b192-native-source.json",
    "b172-native-Words.kt", "b192-native-Words.kt", "b192-native-QuizBuilder.kt",
    "b199-local-effective.py", "b199-meta-effective.py", "b199_meta_context.py",
]
inputs = {name: (F / name).read_bytes() for name in names}
initial_preview = json.loads((F / "b199-preview/inventory.json").read_bytes())
assert initial_preview["contentVersion"] == "d8e321350e32b0bd"
caches = {}
for index, row in enumerate(initial_preview["articles"]):
    name = f"{index:02d}-{row['rawSha256'][:12]}.gfm.html"
    payload = (F / "b199-preview" / name).read_bytes()
    assert digest(payload) == row["gfmSha256"]
    caches[name] = payload
assert len(caches) == 38

checks.mkdir()
for name, data in inputs.items():
    (checks / name).write_bytes(data)
meta_path = checks / "b199-meta-effective.py"
meta = meta_path.read_text("utf-8")
needle = "record.update(\n    snapshot=None,"
assert meta.count(needle) == 1
meta = meta.replace(
    needle,
    'dirty = bool(subprocess.check_output(["git", "status", "--porcelain"]).strip())\n'
    'record.update(\n    snapshot=None if dirty else record["snapshot"],',
).replace("uncommittedChangesIncluded=True,", "uncommittedChangesIncluded=dirty,")
meta_path.write_text(meta, "utf-8", newline="\n")
context_path = checks / "b199_meta_context.py"
context = context_path.read_text("utf-8")
context = context.replace('"snapshot": None,', '"snapshot": raw["snapshot"],')
context_path.write_text(context, "utf-8", newline="\n")

preview.mkdir()
for name, data in caches.items():
    (preview / name).write_bytes(data)
source = (F / "b191_preview.py").read_text("utf-8")
source = source.replace("b191", "b199").replace("B191", "B199").replace("batch-191", "batch-199")
source = source.replace('"b199-preview"', '"b199-review-preview"')
(F / "b199_review_preview.py").write_text(source, "utf-8", newline="\n")

changed = {
    "kanji/雅.md", "kanji/審.md", "kanji/器.md", "kanji/御.md", "kanji/霊.md",
    "words/陳列.md", "words/陶器.md",
}
capture = (F / "b191_capture_preview.py").read_text("utf-8")
capture = capture.replace("b191", "b199").replace("B191", "B199")
capture = capture.replace('"b199-preview"', '"b199-review-preview"')
needle = '        for i, article in enumerate(inventory["articles"]):\n'
assert capture.count(needle) == 1
capture = capture.replace(
    needle, needle + f'            if article["article"] not in {sorted(changed)!r}:\n                continue\n'
)
capture = capture.replace('"articles": len(inventory["articles"])', f'"articles": {len(changed)}')
(F / "b199_review_capture.py").write_text(capture, "utf-8", newline="\n")

scroll = (F / "b191_scroll_evidence.py").read_text("utf-8")
scroll = scroll.replace("b191", "b199").replace('"b199-preview"', '"b199-review-preview"')
scroll = scroll.replace('"b199-scroll-review-correction"', '"b199-review-scroll"')
needle = 'if not article["article"].startswith("kanji/"):'
assert scroll.count(needle) == 1
scroll = scroll.replace(needle, f'if article["article"] not in {sorted(p for p in changed if p.startswith("kanji/"))!r}:')
scroll = scroll.replace("== 25", "== 5").replace(": 25", ": 5")
(F / "b199_review_scroll.py").write_text(scroll, "utf-8", newline="\n")

for path, data in [(selection_path, selection), (ledger_path, ledger)]:
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")

record = {
    "initialSnapshot": initial,
    "sourceFiles": {name: digest(data) for name, data in inputs.items()},
    "isolatedFiles": {name: digest((checks / name).read_bytes()) for name in names},
    "adaptation": "Only metadata attribution is adjusted to distinguish dirty inputs from a committed snapshot. The contextual reconciliation preserves the raw scanner failures. Other helpers are byte-identical copies with outputs in the new directory.",
    "initialPreviewCacheFiles": {name: digest(data) for name, data in caches.items()},
    "changedBodyArticles": sorted(changed),
    "preview": "Full current 38-page preview; fresh desktop/mobile captures for seven changed bodies and five reading-table right-edge captures. Unchanged bodies retain their original evidence. No native/device claim.",
    "dictionaryInventoryReconciliation": {
        "earlierListed": len(known), "overlapAdditional": sorted(overlap - known),
        "finalReferenceAndReviewAdditional": sorted(selected - known - overlap),
        "consolidated": len(all_read), "selectedFamilies": len(selected),
        "packetSha256": selection["packetSha256"],
    },
}
(checks / "runner-inputs.json").write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"isolatedHelpers": len(inputs), "initialGfmCaches": len(caches),
                  "changedBodies": len(changed), "selectedFamilies": len(selected),
                  "consolidatedInspectedFamilies": len(all_read)}))
