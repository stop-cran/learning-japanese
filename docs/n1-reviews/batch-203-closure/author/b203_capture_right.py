"""Capture real mobile table right edges and readable article tiles."""
import hashlib
import json
import re
import sys
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

F = Path(__file__).parent
label = sys.argv[1]
assert re.fullmatch(r"[a-z0-9-]+", label)
preview = F / f"b203-{label}-preview"
render = F / f"b203-{label}-render"
out = F / f"b203-{label}-right"
out.mkdir(exist_ok=False)
inventory = json.loads((preview / "inventory.json").read_bytes())
captures = json.loads((render / "results.json").read_bytes())
assert inventory["contentVersion"] == captures["contentVersion"]
rows = []
with sync_playwright() as runtime:
    browser = runtime.chromium.launch(channel="msedge", headless=True)
    page = browser.new_page(viewport={"width": 390, "height": 844}, device_scale_factor=1)
    for index, article in enumerate(inventory["articles"]):
        page.goto((preview / article["page"]).as_uri(), wait_until="load")
        page.evaluate("document.fonts.ready")
        tables = []
        for table in page.locator("main table").all():
            facts = table.evaluate("""t => {
                const initial = t.scrollLeft;
                t.scrollLeft = t.scrollWidth;
                return {initial, left:t.scrollLeft, max:t.scrollWidth-t.clientWidth,
                    rows:[...t.rows].map(r => [...r.cells].map(c => c.textContent))};
            }""")
            assert abs(facts["left"] - facts["max"]) <= 1
            tables.append(facts)
        if not any(table["max"] > 0 for table in tables):
            continue
        screenshot = out / f"mobile-{index:02d}-right.png"
        page.screenshot(path=str(screenshot), full_page=True)
        assert page.evaluate("document.documentElement.scrollWidth") <= 391
        rows.append({
            "article": article["article"], "tables": tables,
            "screenshot": screenshot.name,
            "sha256": hashlib.sha256(screenshot.read_bytes()).hexdigest(),
        })
    page.close()
    browser.close()

tiles = []
for capture in captures["captures"]:
    source = render / capture["screenshot"]
    assert hashlib.sha256(source.read_bytes()).hexdigest() == capture["screenshotSha256"]
    with Image.open(source) as image:
        if image.height <= 2000:
            continue
        for start in range(0, image.height, 1300):
            destination = out / (source.stem + f"-tile-{start // 1300 + 1:02d}.png")
            image.crop((0, start, image.width, min(start + 1400, image.height))).save(destination)
            tiles.append({
                "article": capture["article"], "source": source.name,
                "path": destination.name, "top": start,
                "bottom": min(start + 1400, image.height),
                "sha256": hashlib.sha256(destination.read_bytes()).hexdigest(),
            })
(out / "results.json").write_text(json.dumps({
    "contentVersion": inventory["contentVersion"],
    "renderer": inventory["renderer"],
    "rightEdgeCaptures": rows, "tiles": tiles,
    "limits": "Browser captures awaiting visual inspection, not Android or physical-phone evidence.",
}, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"rightEdgeCaptures": len(rows), "tiles": len(tiles),
                  "contentVersion": inventory["contentVersion"]}))
