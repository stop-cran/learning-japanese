"""Re-render revised bodies and capture only the seven changed learner pages."""
from pathlib import Path
import hashlib
import json
import subprocess
import sys

F, ROOT = Path(__file__).parent, Path.cwd()
SNAPSHOT = "1319c8e35ea327d6c9742c0a6ca7d9d3b1a875b1"
LABEL = "review-corrections-v1"
changed = {
    "kanji/啄.md", "kanji/喬.md", "kanji/嘉.md", "kanji/圭.md",
    "words/啄木.md", "words/喬木.md", "words/圭角.md",
}
old = F / "b205-author-v3-preview"
new = F / f"b205-{LABEL}-preview"
kind = sys.argv[1]
assert kind in {"preview", "capture"}, kind
sha = lambda raw: hashlib.sha256(raw).hexdigest()


def body(raw):
    return raw.decode("utf-8").replace("\r\n", "\n").split("---", 2)[2].strip()


if kind == "preview":
    inventory = json.loads((old / "inventory.json").read_bytes())
    assert inventory["contentVersion"] == "e43c81ed1ef15980"
    new.mkdir(exist_ok=False)
    rows = []
    for i, row in enumerate(inventory["articles"]):
        name = row["article"]
        before = subprocess.check_output(["git", "show", SNAPSHOT + ":" + name])
        assert row["rawSha256"] in {sha(before), sha(before.replace(b"\n", b"\r\n"))}, name
        after = ROOT.joinpath(*name.split("/")).read_bytes()
        reused = body(before) == body(after)
        assert reused == (name not in changed), name
        if reused:
            cache = old / f"{i:02d}-{row['rawSha256'][:12]}.gfm.html"
            rendered = cache.read_bytes()
            assert sha(rendered) == row["gfmSha256"], name
            (new / f"{i:02d}-{sha(after)[:12]}.gfm.html").write_bytes(rendered)
        rows.append({"article": name, "unchangedRenderedBody": reused,
                     "bodySha256": sha(body(after).encode("utf-8"))})
    assert sum(r["unchangedRenderedBody"] for r in rows) == 10
    (new / "cache-reuse.json").write_text(json.dumps({
        "snapshot": SNAPSHOT,
        "oldInventorySha256": sha((old / "inventory.json").read_bytes()),
        "changedArticles": sorted(changed),
        "articles": rows,
        "scope": "Reuse only ten byte-verified unchanged GFM bodies. Fetch seven changed bodies; regenerate all page wrappers and current content-version labels. Not a new inspection of unchanged pixels.",
    }, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
    result = subprocess.run([sys.executable, "-B", "-X", "utf8", str(F / "b205_checks.py"),
                             "preview", LABEL])
    raise SystemExit(result.returncode)

source = (F / "b205-author-v3-capture-effective.py").read_text("utf-8")
changes = (
    ('folder = files / "b205-author-v3-preview"',
     f'folder = files / "b205-{LABEL}-preview"'),
    ('out = files / "b205-author-v3-render"',
     f'out = files / "b205-{LABEL}-render"'),
    ('out.mkdir(exist_ok=False)',
     'inventory["articles"] = [r for r in inventory["articles"] '
     'if r["article"] in changed]\n'
     'assert len(inventory["articles"]) == 7\n'
     'out.mkdir(exist_ok=False)'),
)
for before, after in changes:
    assert source.count(before) == 1, before
    source = source.replace(before, after)
effective = F / f"b205-{LABEL}-capture-effective.py"
assert not effective.exists(), effective
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))

edges = []
with sync_playwright() as runtime:
    browser = runtime.chromium.launch(channel="msedge", headless=True)
    page = browser.new_page(viewport={"width": 390, "height": 844}, device_scale_factor=1)
    for i, article in enumerate(inventory["articles"]):
        if not article["article"].startswith("kanji/"):
            continue
        page.goto((folder / article["page"]).as_uri(), wait_until="load")
        page.evaluate("document.fonts.ready")
        tables = page.locator("main table")
        assert tables.count() == 1, article
        table = tables.first
        reach = table.evaluate("(t) => {t.scrollLeft=t.scrollWidth; return {left:t.scrollLeft,max:t.scrollWidth-t.clientWidth};}")
        assert abs(reach["left"] - reach["max"]) <= 1, (article, reach)
        image = out / f"mobile-{i:02d}-table-00.png"
        table.screenshot(path=str(image))
        edges.append({"article": article["article"], "screenshot": image.name,
                      "sha256": sha(image.read_bytes()), "scroll": reach})
    page.close()
    browser.close()
assert len(edges) == 4
(out / "table-edges.json").write_text(json.dumps({
    "contentVersion": inventory["contentVersion"],
    "viewport": {"width": 390, "height": 844},
    "captures": edges,
    "limits": "Actual right-edge browser captures of four revised kanji tables. Not Android/device evidence; capture alone is not visual inspection.",
}, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"additionalRightEdgeCaptures": len(edges)}))
