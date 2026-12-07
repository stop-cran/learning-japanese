"""Freeze the expanded article scope and prepare reproducible reader checks."""
from pathlib import Path
import hashlib
import json
import subprocess

F, ROOT = Path(__file__).parent, Path.cwd()
HEAD = "8e681945b0c762b3504be9428eb998f1834bc587"
VERSION = "8a2225bdb5d1b89f"
sha = lambda raw: hashlib.sha256(raw).hexdigest()


def git(*args):
    return subprocess.check_output(["git", "-c", "core.longpaths=true", *args])


def save(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n",
                    "utf-8", newline="\n")


assert git("rev-parse", "HEAD").decode().strip() == HEAD
assert not git("status", "--porcelain").strip()
manifest_raw = (ROOT / "manifest.json").read_bytes()
manifest = json.loads(manifest_raw)
assert manifest["contentVersion"] == VERSION
ledger = json.loads((ROOT / "docs" / "n1-sources" / "batch-210-progress.json").read_bytes())
new_words = {r["article"] for r in ledger["supportMappings"] + ledger["supplementaryMappings"]
             if r["newArticle"]}
names = {f"{kind}/{c}.{ext}" for kind, ext in (("kanji", "md"), ("strokes", "json"))
         for c in ledger["membership"]}
names |= new_words | {r["article"] for r in ledger["changedReusedPassages"]}
assert len(new_words) == 6 and len(names) == 26
out = F / "b210-draft-v3"
out.mkdir(exist_ok=False)
inventory = {}
for name in sorted(names):
    raw = ROOT.joinpath(*name.split("/")).read_bytes().replace(b"\r\n", b"\n")
    assert sha(raw) == manifest["files"][name]
    assert raw == git("show", HEAD + ":" + name).replace(b"\r\n", b"\n")
    target = out.joinpath(*name.split("/"))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(raw)
    inventory[name] = {"sha256": sha(raw), "bytes": len(raw)}
save(out / "inventory.json", inventory)
save(out / "revision.json", {
    "snapshot": HEAD, "baseCommit": ledger["baseCommit"], "selectionBase": ledger["selectionBase"],
    "contentVersion": VERSION, "manifestSha256": sha(manifest_raw),
    "articleCount": 21, "runtimePaths": 26, "newWords": sorted(new_words),
    "originalReviewedSnapshot": "bb68643ca658ebbc8b895b06778a4246c76bdfed",
    "boundary": "Expanded local signed candidate, not independently accepted or published.",
})
outputs, inputs = {}, {}


def source(name):
    raw = (F / name).read_bytes()
    inputs[name] = sha(raw)
    return raw.decode().replace("\r\n", "\n")


text = source("b210-author-v2-preview-effective.py")
text = text.replace("b210-author-v2-preview", "b210-author-v3-preview")
old = 'paths.update(row["article"] for row in ledger["supportMappings"])'
assert text.count(old) == 1
text = text.replace(old,
    'paths.update(row["article"] for row in ledger["supportMappings"] + ledger["supplementaryMappings"])')
text = text.replace("paths = sorted(paths)", "paths = sorted(paths)\nassert len(paths) == 21", 1)
text = text.replace("(root / name).read_bytes()", 'root.joinpath(*name.split("/")).read_bytes()')
text = text.replace("(root / target).is_file()", 'root.joinpath(*target.split("/")).is_file()')
text = text.replace('"baseCommit": ledger["baseCommit"],', '"snapshot": "' + HEAD + '", "baseCommit": ledger["baseCommit"],', 1)
outputs["b210_author_preview_v3.py"] = text
text = source("b210-author-v2-capture-effective.py").replace("b210-author-v2-", "b210-author-v3-")
outputs["b210_author_render_v3.py"] = text
text = source("b210-author-checks-v2-effective.py")
for old, new in (("ae1dc7be3dcf87fb", VERSION),
                 ("b210-author-checks-v2", "b210-author-checks-v3"),
                 ("b210-draft-v2", "b210-draft-v3"),
                 ("len(articles) == 18", "len(articles) == 21"),
                 ("corrected B209", "integrated corrected B210")):
    assert text.count(old) == 1, old
    text = text.replace(old, new)
outputs["b210_author_checks_v3.py"] = text
for name, text in outputs.items():
    assert not (F / name).exists()
    compile(text, str(F / name), "exec")
    (F / name).write_text(text, "utf-8", newline="\n")
save(F / "b210-author-preparation-v3.json", {
    "snapshot": HEAD, "contentVersion": VERSION, "inputs": inputs,
    "outputs": {n: sha(t.encode()) for n, t in outputs.items()},
    "scope": sorted(n for n in names if n.endswith(".md")),
    "boundary": "Captured source and prepared helpers; render, readability checks and inspection not yet performed.",
})
print(json.dumps({"snapshot": HEAD, "contentVersion": VERSION, "runtimePaths": len(names), "articles": 21}))
