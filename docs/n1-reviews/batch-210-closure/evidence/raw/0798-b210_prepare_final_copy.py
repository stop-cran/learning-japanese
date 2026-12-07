"""Bind the one-word correction and prepare a small final confirmation packet."""
from pathlib import Path
import hashlib
import json
import shutil
import subprocess

F, ROOT = Path(__file__).parent, Path.cwd()
HEAD = "6069b8c188750c489b7bec8af4f23fe496ca6add"
PREVIOUS = "8e681945b0c762b3504be9428eb998f1834bc587"
BASE = "1fe8f3b5f6728febec851b7ea5b4ea8ce3ddd359"
SELECTION = "5bb77c76a45629d2f11dc3ac1ba9dcf2b7f90873"
sha = lambda raw: hashlib.sha256(raw).hexdigest()
encode = lambda value: (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode()
git = lambda *args: subprocess.check_output(["git", "-c", "core.longpaths=true", *args])
assert git("rev-parse", "HEAD").decode().strip() == HEAD
assert git("rev-parse", "HEAD~2").decode().strip() == PREVIOUS
assert git("rev-parse", "origin/main").decode().strip() == BASE
assert not git("status", "--porcelain").strip()
assert set(git("diff", "--name-only", "-z", PREVIOUS, HEAD).decode().strip("\0").split("\0")) == {
    "words/押印.md", "manifest.json"}
manifest_raw = git("show", HEAD + ":manifest.json")
manifest, old_manifest = json.loads(manifest_raw), json.loads(git("show", PREVIOUS + ":manifest.json"))
assert manifest["contentVersion"] == "2e8745c882b1be2a"
assert sha(manifest_raw) == "507545ebb377cde13a890dd99df193b99f58a937d00ece669915794ca9b11880"
before, after = (git("show", ref + ":words/押印.md") for ref in (PREVIOUS, HEAD))
assert after == before.replace(b"do not teach", b"do not assume") and before.count(b"do not teach") == 1
assert before.split(b"---", 2)[1] == after.split(b"---", 2)[1]
old_manifest["contentVersion"] = manifest["contentVersion"]
old_manifest["files"]["words/押印.md"] = manifest["files"]["words/押印.md"]
assert old_manifest == manifest
old_inventory = json.loads((F / "b210-draft-v3/inventory.json").read_bytes())
articles = sorted(name for name in old_inventory if name.endswith(".md"))
assert len(articles) == 21
bindings = {}
for name in old_inventory:
    old, new = (git("show", ref + ":" + name) for ref in (PREVIOUS, HEAD))
    assert name == "words/押印.md" or old == new, name
    assert sha(new.replace(b"\r\n", b"\n")) == manifest["files"][name]
    bindings[name] = {
        "rawGitSha256": sha(new), "runtimeSha256": manifest["files"][name],
        "identicalToExpandedSnapshot": old == new,
        "frontMatterIdentical": old.split(b"---", 2)[1] == new.split(b"---", 2)[1]
        if name.endswith(".md") else None,
    }
for name in ("docs/n1-sources/batch-210-progress.json", "docs/n1-sources/batch-210-membership.json",
             "docs/n1-sources/batch-210-jmdict.xml", "docs/n1-sources/batch-210-lexical-selection.json"):
    assert git("show", PREVIOUS + ":" + name) == git("show", HEAD + ":" + name)

packet = F / ("b210-final-confirmation-" + HEAD[:12])
packet.mkdir(exist_ok=False)
(packet / "snapshot.txt").write_text(
    f"B210 final copy confirmation: {HEAD}\nExpanded reviewed snapshot: {PREVIOUS}\n"
    f"Integrated base: {BASE}\nSelection base: {SELECTION}\n"
    f"Content version: {manifest['contentVersion']}\nExact manifest SHA-256: {sha(manifest_raw)}\n"
    "One learner word changed: 'do not teach' -> 'do not assume' in words/押印.md:35.\n"
    "The other20 scoped article bodies, all strokes, all front matter and all source ledgers are unchanged.\n"
    "Native witnesses and526 tests remain bound to the expanded snapshot; this packet does not relabel them as new runs.\n"
    "Current canonical/archive/package checks and two new rendered captures are supplied separately.\n"
    "The shared initial and expanded source packets remain available. No peer report or author score is included.\n"
    "Still unpublished. Use only this packet or the writer worktree for any Git queries, never the primary checkout.\n",
    "utf-8", newline="\n")
(packet / "revision-from-expanded.diff").write_bytes(git(
    "--no-pager", "diff", "--no-ext-diff", PREVIOUS, HEAD, "--", "words/押印.md", "manifest.json"))
(packet / "word-article.txt").write_bytes(after)
(packet / "runtime-bindings.json").write_bytes(encode({
    "snapshot": HEAD, "previous": PREVIOUS, "contentVersion": manifest["contentVersion"],
    "manifestSha256": sha(manifest_raw), "runtimePaths": bindings,
    "lineEndingCorrection": {
        "intermediateCommit": "201516efb17396748b83125f658e87615b47c158",
        "observation": "The wording edit introduced39 CRLF endings where the prior committed article used LF. Normalized runtime content was already correct, but the raw one-word invariant failed.",
        "resolution": "A separate signed commit used Git's targeted renormalization for this one path. The current blob is exactly the original LF blob with teach replaced by assume; no history was rewritten and the manifest contentVersion did not change.",
    },
    "selectorEvidence": {
        "snapshot": PREVIOUS, "sourcesAndFrontMatterUnchanged": True,
        "fullWitnessFreezeSha256": sha((F / "b210-review-freeze-v3.json").read_bytes()),
        "limits": "Earlier real-core/extracted matrices and full tests carry by unchanged selection fields and code. No new native, full-suite, Android or device run is claimed.",
    },
}))
(packet / "local-signatures.txt").write_bytes(git("log", "--format=%H %G? %GK %ce", BASE + ".." + HEAD))

preview = F / "b210-author-final-preview"
preview.mkdir(exist_ok=False)
old_preview = F / "b210-author-v3-preview"
old_previews = json.loads((old_preview / "inventory.json").read_bytes())
copied = []
for index, row in enumerate(old_previews["articles"]):
    name = row["article"]
    if name == "words/押印.md":
        continue
    assert sha(ROOT.joinpath(*name.split("/")).read_bytes()) == row["rawSha256"], name
    cache = f"{index:02d}-{row['rawSha256'][:12]}.gfm.html"
    shutil.copyfile(old_preview / cache, preview / cache)
    copied.append(cache)
assert len(copied) == 20
outputs = {}
source = (F / "b210_author_preview_v3.py").read_text("utf-8")
source = source.replace("b210-author-v3-preview", "b210-author-final-preview").replace(PREVIOUS, HEAD)
outputs["b210_author_final_preview.py"] = source
source = (F / "b210_author_render_v3.py").read_text("utf-8")
source = source.replace("b210-author-v3-", "b210-author-final-")
source = source.replace("Capture actual desktop/mobile layouts of every B210 preview.",
                        "Capture the final changed article in both actual viewports.")
marker = '        for i, article in enumerate(inventory["articles"]):\n'
assert source.count(marker) == 1
source = source.replace(marker, marker + '            if article["article"] != "words/押印.md":\n                continue\n')
source = source.replace('"articles": len(inventory["articles"]), "captures": len(rows)',
                        '"sourceArticles": len(inventory["articles"]), "freshCapturedArticles": 1, "captures": len(rows)')
outputs["b210_author_final_render.py"] = source
source = (F / "b171_manifest_evidence.py").read_text("utf-8")
source = source.replace("B171", "B210").replace("b171", "b210").replace("batch-171", "batch-210")
source = source.replace('["git",', '["git", "-c", "core.longpaths=true",')
outputs["b210_manifest_final_effective.py"] = source
for name, source in outputs.items():
    path = F / name
    assert not path.exists()
    compile(source, str(path), "exec")
    path.write_text(source, "utf-8", newline="\n")
(F / "b210-final-copy-preparation.json").write_bytes(encode({
    "snapshot": HEAD, "expandedSnapshot": PREVIOUS, "contentVersion": manifest["contentVersion"],
    "manifestSha256": sha(manifest_raw), "runtimePaths": bindings,
    "cachedUnchangedGfmBodies": copied, "preparedScripts": {name: sha(source.encode()) for name, source in outputs.items()},
    "limits": "Preparation and exact byte comparison only; final captures, gates and reviewer confirmations are not yet completed.",
}))
print(json.dumps({"snapshot": HEAD, "contentVersion": manifest["contentVersion"],
                  "runtimePaths": len(bindings), "changedArticleBodies": 1,
                  "unchangedFrontMatter": 21, "cachedGfmBodies": len(copied)}))
