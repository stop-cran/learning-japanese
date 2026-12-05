"""Isolate corrected-tree outputs and reuse only exact retained helper inputs."""
import hashlib
import json
from pathlib import Path

F = Path(__file__).parent
checks = F / "b198-review-checks"
preview = F / "b198-review-preview"
assert not checks.exists() and not preview.exists()
names = [
    "b198_checks.py", "b193_checks.py", "b191_extra_proofs.py",
    "b190_meaning_regressions.py", "b176_meaning_regressions.py",
    "b173_meaning_regressions.py", "b190-kanji-meaning-effective.py",
    "b190-reverse-effective.py", "b171_reverse_kanji.py",
    "b192-word-reading-effective.py", "b192-native-source.json",
    "b172-native-Words.kt", "b192-native-Words.kt", "b192-native-QuizBuilder.kt",
    "b198-local-effective.py", "b198-meta-effective.py",
]
inputs = {name: (F / name).read_bytes() for name in names}
initial = json.loads((F / "b198-preview" / "inventory.json").read_bytes())
assert initial["contentVersion"] == "73bb8acb2faaeaa9"
caches = {}
for index, row in enumerate(initial["articles"]):
    name = f"{index:02d}-{row['rawSha256'][:12]}.gfm.html"
    payload = (F / "b198-preview" / name).read_bytes()
    assert hashlib.sha256(payload).hexdigest() == row["gfmSha256"]
    caches[name] = payload
assert len(caches) == 37

checks.mkdir()
for name, data in inputs.items():
    (checks / name).write_bytes(data)
meta = (checks / "b198-meta-effective.py").read_text("utf-8")
needle = "print(json.dumps(record,ensure_ascii=False))"
assert meta.count(needle) == 1
meta = meta.replace(needle, '''dirty = bool(subprocess.check_output(["git", "status", "--porcelain"]).strip())
record["gitHead"] = record["snapshot"]
record["snapshot"] = None if dirty else record["gitHead"]
record["uncommittedChangesIncluded"] = dirty
manifest = json.loads((root / "manifest.json").read_bytes())
record["contentVersion"] = manifest["contentVersion"]
record["scannedArticleManifestHashes"] = {
    name: manifest["files"][name]
    for name in sorted(set(cards) | {f"kanji/{c}.md" for c in l["membership"]})
}
''' + needle)
(checks / "b198-meta-effective.py").write_text(meta, "utf-8", newline="\n")

preview.mkdir()
for name, data in caches.items():
    (preview / name).write_bytes(data)
source = (F / "b191_preview.py").read_text("utf-8")
source = source.replace("b191", "b198").replace("B191", "B198").replace("batch-191", "batch-198")
source = source.replace('"b198-preview"', '"b198-review-preview"')
(F / "b198_review_preview.py").write_text(source, "utf-8", newline="\n")
capture = (F / "b191_capture_preview.py").read_text("utf-8")
capture = capture.replace("b191", "b198").replace("B191", "B198")
capture = capture.replace('"b198-preview"', '"b198-review-preview"')
needle = 'rows = []'
assert capture.count(needle) == 1
capture = capture.replace(needle, '''selected = [row for row in inventory["articles"]
            if row["article"] in {"kanji/鍛.md", "kanji/鎌.md", "kanji/鎮.md"}]
assert len(selected) == 3
rows = []''')
capture = capture.replace('enumerate(inventory["articles"])', 'enumerate(selected)')
capture = capture.replace('len(inventory["articles"])', 'len(selected)')
(F / "b198_review_capture.py").write_text(capture, "utf-8", newline="\n")
inventory = {
    "sourceFiles": {name: hashlib.sha256(data).hexdigest() for name, data in inputs.items()},
    "isolatedFiles": {name: hashlib.sha256((checks / name).read_bytes()).hexdigest() for name in names},
    "adaptation": "Only metadata-delta attribution changes: record dirty input explicitly, do not name HEAD as the reviewed snapshot when uncommitted, and bind all scanned files by manifest hashes. Other helpers are byte-identical copies; outputs stay in the new directory. The original source wrapper remains in its original folder with the same pinned inputs.",
    "initialPreviewCacheFiles": {name: hashlib.sha256(data).hexdigest() for name, data in caches.items()},
    "preview": "Full 37-page current preview; only the three changed bodies are newly captured at both widths. Header-only word edits will be bound to unchanged initial bodies. No native/device claim.",
}
(checks / "runner-inputs.json").write_text(
    json.dumps(inventory, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"isolatedHelpers": len(inputs), "verifiedInitialGfmCaches": len(caches)}))
