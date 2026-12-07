"""Capture the final changed article in both actual viewports."""
from pathlib import Path
import hashlib
import json
import sys

from PIL import Image, ImageDraw, ImageFont
from playwright.sync_api import sync_playwright

files = Path(__file__).parent
folder = files / "b210-author-final-preview"
inventory = json.loads((folder / "inventory.json").read_bytes())
out = files / "b210-author-final-render"
font = ImageFont.truetype(r"C:\Windows\Fonts\YuGothR.ttc", 14)
out.mkdir(exist_ok=False)
rows = []
with sync_playwright() as runtime:
    browser = runtime.chromium.launch(channel="msedge", headless=True)
    for label, width, height in [("desktop", 1280, 900), ("mobile", 390, 844)]:
        page = browser.new_page(viewport={"width": width, "height": height}, device_scale_factor=1)
        for i, article in enumerate(inventory["articles"]):
            if article["article"] != "words/押印.md":
                continue
            page.goto((folder / article["page"]).as_uri(), wait_until="load")
            page.evaluate("document.fonts.ready")
            facts = page.evaluate("""() => ({
                title: document.querySelector('main h1')?.textContent,
                width: innerWidth,
                documentWidth: document.documentElement.scrollWidth,
                tables: [...document.querySelectorAll('main table')].map(t => ({
                    rows: t.rows.length, cells: [...t.rows].map(r => r.cells.length),
                    width: t.clientWidth, scrollWidth: t.scrollWidth,
                    maxScroll: t.scrollWidth-t.clientWidth,
                    headings: [...t.querySelectorAll('th')].map(c => c.textContent),
                    firstHeaderLines: (() => { const r=document.createRange();
                        r.selectNodeContents(t.querySelector('th'));
                        return r.getClientRects().length; })()
                })),
                images: [...document.images].map(i => ({
                    src:i.getAttribute('src'), loaded:i.complete && i.naturalWidth>0
                })),
                anchors: [...document.querySelectorAll('main a[href^="#"]')].map(a => ({
                    href:a.getAttribute('href'),
                    exists:!!document.getElementById(decodeURIComponent(a.hash.slice(1)))
                }))
            })""")
            assert facts["title"], article
            assert facts["documentWidth"] <= width + 1, (article, facts)
            assert all(i["loaded"] for i in facts["images"]), (article, facts)
            assert all(a["exists"] for a in facts["anchors"]), (article, facts)
            assert all(len(set(t["cells"])) == 1 for t in facts["tables"]), (article, facts)
            assert all(t["firstHeaderLines"] == 1 for t in facts["tables"]), (article, facts)
            screenshot = out / f"{label}-{i:02d}.png"
            page.screenshot(path=str(screenshot), full_page=True)
            for table_index, table in enumerate(page.locator("main table").all()):
                reach = table.evaluate("(t) => {t.scrollLeft=t.scrollWidth; return {left:t.scrollLeft,max:t.scrollWidth-t.clientWidth};}")
                assert abs(reach["left"] - reach["max"]) <= 1, (article, reach)
                if label == "mobile" and reach["max"] > 0:
                    edge = out / f"{label}-{i:02d}-table-{table_index:02d}.png"
                    table.screenshot(path=str(edge))
                    facts["tables"][table_index]["rightEdgeCapture"] = edge.name
                    facts["tables"][table_index]["rightEdgeSha256"] = hashlib.sha256(edge.read_bytes()).hexdigest()
                table.evaluate("(t) => {t.scrollLeft=0;}")
            rows.append({"article": article["article"], "viewport": label, "facts": facts,
                         "screenshot": screenshot.name,
                         "screenshotSha256": hashlib.sha256(screenshot.read_bytes()).hexdigest()})
        page.close()
    browser.close()

for label in ("desktop", "mobile"):
    selected = [r for r in rows if r["viewport"] == label]
    for start in range(0, len(selected), 9):
        group = selected[start:start + 9]
        sheet = Image.new("RGB", (1230, ((len(group) + 2) // 3) * 570), "white")
        draw = ImageDraw.Draw(sheet)
        for offset, row in enumerate(group):
            x, y = (offset % 3) * 410, (offset // 3) * 570
            draw.text((x + 5, y + 3), row["article"], fill="black", font=font)
            with Image.open(out / row["screenshot"]) as image:
                # Top-of-article contacts accompany the complete per-article captures.
                crop = image.crop((0, 0, image.width, min(image.height, 1300 if label == "desktop" else 844)))
                crop.thumbnail((400, 535))
                sheet.paste(crop, (x + 5, y + 30))
        sheet.save(out / f"{label}-contact-{start // 9 + 1}.png")
(out / "results.json").write_text(json.dumps({
    "contentVersion": inventory["contentVersion"], "renderer": inventory["renderer"],
    "browser": "Playwright headless Microsoft Edge",
    "captures": rows, "limits": "Browser layout evidence, not native Android or phone acceptance."
}, ensure_ascii=False, indent=2) + "\n", "utf-8")
print(json.dumps({"sourceArticles": len(inventory["articles"]), "freshCapturedArticles": 1, "captures": len(rows),
                  "overflowOrTableOrAnchorFailures": 0, "output": str(out)}))
