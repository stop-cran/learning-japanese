"""Reuse unchanged GFM bytes and freshly capture the twelve corrected articles."""
from pathlib import Path
import hashlib
import json
import sys

F, ROOT = Path(__file__).parent, Path.cwd()
kind = sys.argv[1]
assert kind in ("preview", "capture")
sha = lambda raw: hashlib.sha256(raw).hexdigest()
correction = json.loads((F / "b208-draft-v5" / "review-correction.json").read_bytes())
changed = set(correction["changedArticles"])
assert len(changed) == 12
preview = F / "b208-review-v5-preview"
if kind == "preview":
    assert not preview.exists()
    preview.mkdir()
    prior = json.loads((F / "b208-final-render-bindings.json").read_bytes())
    inventory = json.loads((F / "b208-draft-v5" / "inventory.json").read_bytes())
    paths = sorted(p for p in inventory if p.endswith(".md"))
    assert len(paths) == 20
    carried = []
    for i, name in enumerate(paths):
        if name in changed:
            continue
        source = prior["sources"][name]
        raw = ROOT.joinpath(*name.split("/")).read_bytes()
        assert sha(raw) == source["rawSha256"]
        folder = Path(source["previewFolder"])
        assert folder.is_relative_to(F)
        cache = folder / (Path(source["page"]).stem + "-" + source["rawSha256"][:12] + ".gfm.html")
        rendered = cache.read_bytes()
        assert sha(rendered) == source["gfmSha256"]
        (preview / f"{i:02d}-{sha(raw)[:12]}.gfm.html").write_bytes(rendered)
        carried.append(name)
    assert len(carried) == 8
    (preview / "generation-scope.json").write_text(json.dumps({
        "freshGfmArticles": sorted(changed), "carriedGfmArticles": carried,
        "sourceBindingsSha256": sha((F / "b208-final-render-bindings.json").read_bytes()),
    }, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
    source = (F / "b208-author-v4-preview-effective.py").read_text("utf-8")
else:
    source = (F / "b208-author-v4-capture-effective.py").read_text("utf-8")
    marker = '        for i, article in enumerate(inventory["articles"]):'
    assert source.count(marker) == 1
    source = source.replace(marker, marker + '''
            if article["article"] not in changed:
                continue''')
    source = source.replace('"articles": len(inventory["articles"]),',
                            '"articles": len({r["article"] for r in rows}),')
source = source.replace("b208-author-v4-preview", "b208-review-v5-preview")
source = source.replace("b208-author-v4-render", "b208-review-v5-render")
effective = F / f"b208-review-v5-{kind}-effective.py"
assert not effective.exists()
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
