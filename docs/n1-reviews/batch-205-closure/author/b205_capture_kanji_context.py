"""Capture complete current articles behind proposed kanji quiz guards and distractors."""
from pathlib import Path
import hashlib
import json
import subprocess

F, ROOT = Path(__file__).parent, Path.cwd()
OUT = F / "b205-preselection" / "kanji-context"
selection = json.loads((F / "b205-research" / "author-selection.json").read_bytes())
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == selection["baseCommit"]
assert not OUT.exists()
manifest = json.loads((ROOT / "manifest.json").read_bytes())
ids = sorted({c for card in selection["cards"].values()
              for c in card["distractors"] + card["quiz_exclusions"]} - set(selection["members"]))
records, chunks, text = [], [], ""
for c in ids:
    name = f"kanji/{c}.md"
    raw = (ROOT / "kanji" / (c + ".md")).read_bytes().replace(b"\r\n", b"\n")
    digest = hashlib.sha256(raw).hexdigest()
    assert digest == manifest["files"][name]
    block = f"===== {name}; SHA256 {digest} =====\n" + raw.decode() + "\n"
    if text and len((text + block).encode()) > 14000:
        chunks.append(text)
        text = ""
    text += block
    records.append({"article": name, "sha256": digest, "bytes": len(raw)})
if text:
    chunks.append(text)
OUT.mkdir()
for i, text in enumerate(chunks, 1):
    (OUT / f"articles-{i:02}.txt").write_text(text, "utf-8", newline="\n")
(OUT / "inventory.json").write_text(json.dumps({
    "baseCommit": selection["baseCommit"], "articles": records,
    "inspection": "Mechanical capture only; complete author reads and guard adjudication pending.",
}, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"articles": len(records), "chunks": len(chunks)}, ensure_ascii=False))
