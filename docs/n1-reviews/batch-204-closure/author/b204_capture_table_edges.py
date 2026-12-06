"""Capture every reading table's reachable left, middle and right edge at mobile width."""
from pathlib import Path
import hashlib
import json

from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright

F = Path(__file__).parent
folder = F / "b204-six-author-v2-preview"
inventory = json.loads((folder / "inventory.json").read_bytes())
OUT = F / "b204-six-author-v2-table-edges"
OUT.mkdir(exist_ok=False)
rows = []
with sync_playwright() as runtime:
    browser = runtime.chromium.launch(channel="msedge", headless=True)
    page = browser.new_page(viewport={"width": 390, "height": 844}, device_scale_factor=1)
    for i, article in enumerate(inventory["articles"]):
        if not article["article"].startswith("kanji/"):
            continue
        page.goto((folder / article["page"]).as_uri(), wait_until="load")
        page.evaluate("document.fonts.ready")
        table = page.locator("main table")
        assert table.count() == 1
        images = []
        for label, fraction in (("left", 0.0), ("middle", 0.5), ("right", 1.0)):
            facts = table.evaluate("""(t, fraction) => {
                const max = t.scrollWidth - t.clientWidth;
                t.scrollLeft = max * fraction;
                return {left:t.scrollLeft,max,clientWidth:t.clientWidth,
                    rows:[...t.rows].map(r => ({height:r.getBoundingClientRect().height,
                        cells:r.cells.length})), direction:getComputedStyle(t).direction};
            }""", fraction)
            assert abs(facts["left"] - facts["max"] * fraction) <= 1
            assert facts["direction"] == "ltr" and all(r["cells"] == 3 for r in facts["rows"])
            image = OUT / f"{label}-{i:02d}.png"
            table.screenshot(path=str(image))
            images.append(image)
            rows.append({"article": article["article"], "state": label, "facts": facts,
                         "screenshot": image.name, "sha256": hashlib.sha256(image.read_bytes()).hexdigest()})
        with Image.open(images[0]) as first:
            width, height = first.size
        comparison = Image.new("RGB", (width * 3 + 40, height + 40), "white")
        labels = ImageDraw.Draw(comparison)
        for column, (label, image) in enumerate(zip(("left", "middle", "right"), images)):
            labels.text((10 + column * (width + 10), 8), label, fill="black")
            with Image.open(image) as capture:
                comparison.paste(capture, (10 + column * (width + 10), 30))
        comparison.save(OUT / f"table-{i:02d}.png")
    page.close()
    browser.close()
(OUT / "receipt.json").write_text(json.dumps({
    "contentVersion": inventory["contentVersion"], "renderer": inventory["renderer"],
    "viewport": {"width": 390, "height": 844}, "captures": rows,
    "limits": "Actual browser scroll positions and screenshots; screenshots require separate human/model inspection. Not an Android or physical-phone run."
}, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"tables": len(rows) // 3, "leftMiddleRightCaptures": len(rows)}))
