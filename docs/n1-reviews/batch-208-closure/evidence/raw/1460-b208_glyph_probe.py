"""Inspect the existing preview's real font and the pinned official 包 glyph."""
from pathlib import Path
import hashlib
import json

import fitz
from playwright.sync_api import sync_playwright

F = Path(__file__).parent
OUT = F / "b208-glyph-adjudication"
OUT.mkdir(exist_ok=False)
sha = lambda data: hashlib.sha256(data).hexdigest()
pdf = F / "n1-inputs" / "joyokanjihyo_20101130.pdf"
record = {"pdf": {"path": str(pdf), "sha256": sha(pdf.read_bytes())}, "matches": []}
with fitz.open(pdf) as document:
    for i, page in enumerate(document):
        for block in page.get_text("dict")["blocks"]:
            for line in block.get("lines", []):
                for span in line["spans"]:
                    if span["text"].strip() != "包":
                        continue
                    rect = fitz.Rect(span["bbox"])
                    clip = fitz.Rect(max(0, rect.x0 - 25), max(0, rect.y0 - 12),
                                     min(page.rect.width, rect.x1 + 230),
                                     min(page.rect.height, rect.y1 + 55))
                    name = f"joyo-p{i+1:03d}-match{len(record['matches'])+1:02d}.png"
                    page.get_pixmap(matrix=fitz.Matrix(3, 3), clip=clip).save(OUT / name)
                    record["matches"].append({
                        "pdfPage": i + 1, "span": span, "clip": list(clip), "image": name,
                        "imageSha256": sha((OUT / name).read_bytes()),
                        "pageTextContains": page.get_text()[max(0, page.get_text().find("包") - 100):page.get_text().find("包") + 250],
                    })
assert record["matches"], "No standalone 包 glyph found in the pinned table"
preview = F / "b208-review-v5-preview" / "04.html"
with sync_playwright() as runtime:
    browser = runtime.chromium.launch(channel="msedge", headless=True)
    page = browser.new_page(viewport={"width": 390, "height": 844}, device_scale_factor=1)
    page.goto(preview.as_uri(), wait_until="load")
    page.evaluate("document.fonts.ready")
    target = page.locator("main p").filter(has_text="whose inner shape resembles")
    assert target.count() == 1
    target.evaluate("(p) => p.id = 'glyph-probe-paragraph'")
    target.screenshot(path=str(OUT / "notes-default.png"))
    client = page.context.new_cdp_session(page)
    client.send("DOM.enable")
    client.send("CSS.enable")
    root = client.send("DOM.getDocument")["root"]["nodeId"]
    node = client.send("DOM.querySelector", {"nodeId": root, "selector": "#glyph-probe-paragraph"})["nodeId"]
    record["preview"] = {
        "path": str(preview), "sha256": sha(preview.read_bytes()),
        "defaultComputedStyle": target.evaluate("(p) => ({family:getComputedStyle(p).fontFamily,size:getComputedStyle(p).fontSize,lang:document.documentElement.lang})"),
        "defaultPlatformFonts": client.send("CSS.getPlatformFontsForNode", {"nodeId": node})["fonts"],
    }
    page.set_viewport_size({"width": 1280, "height": 900})
    target.evaluate("(p) => {p.style.fontSize='64px'; p.style.lineHeight='1.6'}")
    target.screenshot(path=str(OUT / "notes-enlarged-same-font.png"))
    record["preview"]["enlargedPlatformFonts"] = client.send("CSS.getPlatformFontsForNode", {"nodeId": node})["fonts"]
    record["preview"]["enlargedChange"] = "Viewport and paragraph size only; font-family and language unchanged."
    browser.close()
for name in ("notes-default.png", "notes-enlarged-same-font.png"):
    record["preview"][name] = sha((OUT / name).read_bytes())
record["limits"] = "A source-glyph/font observation, not Android/device verification. Actual image interpretation is separate from capture/hash success."
(OUT / "receipt.json").write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n",
                                 "utf-8", newline="\n")
print(json.dumps({"pdfMatches": len(record["matches"]),
                  "pdfPages": [m["pdfPage"] for m in record["matches"]],
                  "platformFonts": record["preview"]["defaultPlatformFonts"]}, ensure_ascii=False))
