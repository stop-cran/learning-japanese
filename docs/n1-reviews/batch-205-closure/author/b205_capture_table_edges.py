"""Capture the actual far-right table view, separately from complete left-edge pages."""
from pathlib import Path
import hashlib
import json

from playwright.sync_api import sync_playwright

F = Path(__file__).parent
folder = F / "b205-author-v3-preview"
out = F / "b205-author-v3-table-edges"
out.mkdir()
inventory = json.loads((folder / "inventory.json").read_bytes())
rows = []
with sync_playwright() as runtime:
    browser = runtime.chromium.launch(channel="msedge", headless=True)
    page = browser.new_page(viewport={"width": 390, "height": 844}, device_scale_factor=1)
    for i, article in enumerate(inventory["articles"]):
        page.goto((folder / article["page"]).as_uri(), wait_until="load")
        page.evaluate("document.fonts.ready")
        for j, table in enumerate(page.locator("main table").all()):
            reach = table.evaluate("(t) => {t.scrollLeft=t.scrollWidth; return {left:t.scrollLeft,max:t.scrollWidth-t.clientWidth};}")
            assert abs(reach["left"] - reach["max"]) <= 1
            image = out / f"mobile-{i:02d}-table-{j:02d}.png"
            table.screenshot(path=str(image))
            rows.append({"article": article["article"], "table": j, "reach": reach,
                         "image": image.name, "sha256": hashlib.sha256(image.read_bytes()).hexdigest()})
    page.close()
    browser.close()
(out / "results.json").write_text(json.dumps({
    "contentVersion": inventory["contentVersion"], "captures": rows,
    "scope": "Actual horizontally scrolled mobile table captures, not a claim that pixels were inspected."
}, ensure_ascii=False, indent=2) + "\n", "utf-8")
print(json.dumps({"tableCaptures": len(rows), "contentVersion": inventory["contentVersion"]}))
