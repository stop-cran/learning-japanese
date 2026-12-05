"""Exercise horizontal scrolling of every kanji reading table at 390px."""
from pathlib import Path
import hashlib
import json

from playwright.sync_api import sync_playwright

files = Path(__file__).parent
preview = files / "b202-confirm-preview"
inventory = json.loads((preview / "inventory.json").read_bytes())
output = files / "b202-confirm-scroll-final"
output.mkdir(exist_ok=False)
records = []
with sync_playwright() as runtime:
    browser = runtime.chromium.launch(channel="msedge", headless=True)
    page = browser.new_page(viewport={"width": 390, "height": 844}, device_scale_factor=1)
    for index, article in enumerate(inventory["articles"]):
        page.goto((preview / article["page"]).as_uri(), wait_until="load")
        page.evaluate("document.fonts.ready")
        table = page.locator("main table")
        if table.count() == 0:
            continue
        assert table.count() == 1, article
        table.scroll_into_view_if_needed()
        before = table.evaluate("(t) => ({left:t.scrollLeft,width:t.clientWidth,total:t.scrollWidth})")
        assert before["left"] == 0 and before["total"] > before["width"], article
        table.hover()
        page.mouse.wheel(1000, 0)
        page.wait_for_function("""() => {
            const t=document.querySelector('main table');
            return Math.abs(t.scrollLeft-(t.scrollWidth-t.clientWidth))<=1;
        }""", timeout=5000)
        after = table.evaluate("""t => {
            const box=t.getBoundingClientRect();
            return {left:t.scrollLeft,max:t.scrollWidth-t.clientWidth,
                lastColumn:[...t.rows].map(r=>{
                    const c=r.cells[r.cells.length-1], b=c.getBoundingClientRect();
                    return {text:c.textContent,left:b.left,right:b.right,
                        fits:b.left>=box.left-1 && b.right<=box.right+1};
                })};
        }""")
        assert all(cell["fits"] for cell in after["lastColumn"]), (article, after)
        image = output / f"mobile-{index:02d}-right.png"
        table.screenshot(path=str(image))
        page.mouse.wheel(-1000, 0)
        page.wait_for_function(
            "() => document.querySelector('main table').scrollLeft === 0", timeout=5000
        )
        records.append({
            "article": article["article"], "rawArticleSha256": article["rawSha256"],
            "before": before, "after": after, "returnedToStart": True,
            "screenshot": image.name, "screenshotSha256": hashlib.sha256(image.read_bytes()).hexdigest(),
        })
    browser.close()
expected = {row["article"] for row in inventory["articles"] if row["article"].startswith("kanji/")}
expected.add("words/心頭を滅却すれば火も亦涼し.md")
assert len(expected) == len(records) == 17
assert {row["article"] for row in records} == expected
record = {
    "contentVersion": inventory["contentVersion"], "renderer": inventory["renderer"],
    "browser": "Headless Microsoft Edge, 390x844 viewport",
    "operation": "Synthetic horizontal mouse-wheel input to the actual scrollable table, then return to start",
    "records": records,
    "limits": "Browser-width and wheel evidence, not native Android, touch-gesture discovery, phone acceptance or a claim that the initial viewport shows every column simultaneously.",
}
(output / "results.json").write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8")
print(json.dumps({"tables": len(records), "reachedRightEdge": len(records), "allLastCellsFit": True,
                  "returnedToStart": len(records), "contentVersion": inventory["contentVersion"]}))
