"""Preserve the single-word prose correction and its unchanged metadata."""
from pathlib import Path
import hashlib
import json
import sys

F, ROOT = Path(__file__).parent, Path.cwd()
OUT = F / "b210-draft-v2"
assert not OUT.exists()
sys.path.insert(0, str(ROOT / "tools"))
from audit_n1_batch import metadata_and_hint

sha = lambda raw: hashlib.sha256(raw).hexdigest()
initial = json.loads((F / "b210-draft-v1" / "inventory.json").read_bytes())
raw_manifest = (ROOT / "manifest.json").read_bytes()
manifest = json.loads(raw_manifest)
ledger = json.loads((ROOT / "docs" / "n1-sources" / "batch-210-progress.json").read_bytes())
runtime = {f"kanji/{c}.md" for c in ledger["membership"]} | {f"strokes/{c}.json" for c in ledger["membership"]}
runtime |= {row["article"] for row in ledger["supportMappings"] + ledger["changedReusedPassages"]}
assert len(runtime) == 23 and set(initial) == runtime | {"selection.json"}
selection = initial.pop("selection.json")
assert sha((F / "b210-draft-v1" / "selection.json").read_bytes()) == selection["sha256"]
inventory, changed = {}, []
for name, row in initial.items():
    raw = ROOT.joinpath(*name.split("/")).read_bytes().replace(b"\r\n", b"\n")
    old = (F / "b210-draft-v1").joinpath(*name.split("/")).read_bytes()
    assert sha(old) == row["sha256"]
    assert sha(raw) == manifest["files"][name]
    if raw != old:
        changed.append(name)
        assert name == "words/敏捷.md" and old.count(b"occurrence simply as") == 1
        assert old.replace(b"occurrence simply as", b"occurrence as") == raw
    if name.endswith(".md"):
        assert metadata_and_hint(old.decode()) == metadata_and_hint(raw.decode()), name
    inventory[name] = {"sha256": sha(raw), "bytes": len(raw)}
assert changed == ["words/敏捷.md"] and len(inventory) == 23
OUT.mkdir()
for name in inventory:
    target = OUT.joinpath(*name.split("/"))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(ROOT.joinpath(*name.split("/")).read_bytes().replace(b"\r\n", b"\n"))
(OUT / "inventory.json").write_text(json.dumps(inventory, ensure_ascii=False, indent=2) + "\n",
                                    "utf-8", newline="\n")
record = {
    "baseCommit": "5bb77c76a45629d2f11dc3ac1ba9dcf2b7f90873",
    "contentVersion": manifest["contentVersion"], "manifestSha256": sha(raw_manifest),
    "previousContentVersion": "3a0e90dc16ea15ec", "changedFromFirstDraft": changed,
    "change": "Removed measured filler 'simply' from the new 敏捷 article; no linguistic rule, example, title, metadata, hint, alternative, exclusion, reading or stroke changed.",
    "retainedLintBoundary": "The two other first-run lint findings occur in unchanged baseline sentences in kanji/押.md and words/押す.md; they remain disclosed rather than edited outside the retained-delta scope.",
    "sourceCompletion": "The successor contributor packet contains 114 families after the missing complete demonstrative ああ 2085080 was separately captured and read. Original captures remain preserved.",
    "captureBoundary": "The original inventory has 23 runtime files plus contributor selection.json. The initial successor capture stopped on that non-runtime path before writing its output directory; the corrected capture verifies that artifact separately and requires the exact runtime set from the ledger.",
    "publication": "Unpublished; independent reviews and render inspection remain pending.",
}
(OUT / "revision.json").write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n",
                                   "utf-8", newline="\n")
print(json.dumps(record, ensure_ascii=False))
