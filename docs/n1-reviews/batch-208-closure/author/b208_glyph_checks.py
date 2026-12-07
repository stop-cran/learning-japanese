"""Check the final glyph-only delta while carrying only byte-identical GFM."""
from pathlib import Path
import hashlib
import json
import sys

F, ROOT = Path(__file__).parent, Path.cwd()
kind = sys.argv[1]
assert kind in ("readability", "preview", "capture")
sha = lambda raw: hashlib.sha256(raw).hexdigest()
changed = {"kanji/包.md", "kanji/巴.md"}
manifest = json.loads((ROOT / "manifest.json").read_bytes())
preview = F / "b208-glyph-preview"
if kind == "readability":
    source = (F / "b208_author_checks_v2.py").read_text("utf-8")
    for old, new in (
        ('VERSION = "8d4d521d814c8152"', f'VERSION = "{manifest["contentVersion"]}"'),
        ('"b208-author-final-checks-v2"', '"b208-glyph-checks"'),
        ('"b208-draft-v4"', '"b208-draft-v6"'),
        ("assert len(articles) == 19", "assert len(articles) == 21"),
        ('F / "b208-canonical-v4.json"', 'F / "b208-draft-v6" / "canonical.json"'),
    ):
        assert source.count(old) == 1
        source = source.replace(old, new)
elif kind == "preview":
    preview.mkdir(exist_ok=False)
    prior = json.loads((F / "b208-review-final-render-bindings.json").read_bytes())
    inventory = json.loads((F / "b208-draft-v6" / "inventory.json").read_bytes())
    paths = sorted(p for p in inventory if p.endswith(".md"))
    assert len(paths) == 21
    carried = []
    for i, name in enumerate(paths):
        if name in changed:
            continue
        row = prior["sources"][name]
        raw = ROOT.joinpath(*name.split("/")).read_bytes()
        assert sha(raw) == row["rawSha256"]
        folder = Path(row["previewFolder"])
        cache = folder / (Path(row["page"]).stem + "-" + row["rawSha256"][:12] + ".gfm.html")
        rendered = cache.read_bytes()
        assert sha(rendered) == row["gfmSha256"]
        (preview / f"{i:02d}-{sha(raw)[:12]}.gfm.html").write_bytes(rendered)
        carried.append(name)
    assert len(carried) == 19
    (preview / "generation-scope.json").write_text(json.dumps({
        "freshGfmArticles": sorted(changed), "carriedGfmArticles": carried,
        "sourceBindingsSha256": sha((F / "b208-review-final-render-bindings.json").read_bytes()),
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
source = source.replace("b208-author-v4-preview", "b208-glyph-preview")
source = source.replace("b208-author-v4-render", "b208-glyph-render")
effective = F / ("b208-glyph-" + kind + "-effective.py")
assert not effective.exists()
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
