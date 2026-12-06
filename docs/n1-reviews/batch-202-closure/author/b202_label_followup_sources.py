"""Preserve the pre-followup draft and capture complete comparison families."""
from pathlib import Path
import hashlib
import json
import subprocess
import sys
import xml.etree.ElementTree as ET

root, files = Path.cwd(), Path(__file__).parent
sys.path.insert(0, str(root / "tools"))
from extract_n1_jmdict import extract, pinned_hash

out = files / "b202-research" / "label-followup"
out.mkdir(exist_ok=False)
ids = ["1315250", "1364500", "1597480"]
raw = extract((files / "n1-inputs" / "JMdict_e.gz").read_bytes(),
              pinned_hash("continuation-20261201"), ids)
assert [entry.findtext("ent_seq") for entry in ET.fromstring(raw)] == ids
(out / "families.xml").write_bytes(raw)
selection = {
    "schemaVersion": 1, "batch": "202", "pin": "continuation-20261201",
    "baseCommit": "301651e1f6b8dc9adce43fab0da206a3ec9a9089",
    "entryIds": ids, "xmlSha256": hashlib.sha256(raw).hexdigest(),
    "limits": "Complete pinned-family capture; not an inspection, publisher-approval or review claim.",
}
(out / "selection.json").write_text(json.dumps(selection, ensure_ascii=False, indent=2) + "\n", "utf-8")
before = files / "b202-before-label-followup"
before.mkdir(exist_ok=False)
status = subprocess.check_output(["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false",
                                  "status", "--porcelain", "--untracked-files=all"]).decode("utf-8")
names = [line[3:] for line in status.splitlines()]
assert all(name == "manifest.json" or name.startswith(("kanji/", "words/", "strokes/", "docs/n1-sources/batch-202-"))
           for name in names)
hashes = {}
for name in names:
    data = root.joinpath(*name.split("/")).read_bytes()
    target = before.joinpath(*name.split("/"))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(data)
    hashes[name] = hashlib.sha256(data).hexdigest()
for name in ("b202-word-cases.json", "b202_native_guards.py", "b202-author-diagnostics.json",
             "b202-meaning-regressions.json", "b202-unguarded-meaning.json", "b202-word-reading-proof.json"):
    data = (files / name).read_bytes()
    (before / name).write_bytes(data)
    hashes[name] = hashlib.sha256(data).hexdigest()
(before / "inventory.json").write_text(json.dumps({
    "contentVersion": json.loads((root / "manifest.json").read_bytes())["contentVersion"],
    "files": hashes, "scope": "Exact pre-followup uncommitted B202 draft and original27-case evidence inputs.",
}, ensure_ascii=False, indent=2) + "\n", "utf-8")
print(raw.decode("utf-8"))
print(json.dumps({"preservedFiles": len(hashes), "capture": str(out), "entryIds": ids}, ensure_ascii=False))
