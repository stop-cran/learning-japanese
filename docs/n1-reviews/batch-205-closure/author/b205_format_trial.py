"""Render a bounded formatting alternative without changing the installed corpus."""
from pathlib import Path
import hashlib
import json
import re
import subprocess
import sys
import urllib.request

from playwright.sync_api import sync_playwright

F = Path(__file__).parent
trial = sys.argv[1]
assert trial in ("trial1", "trial2")
out = F / ("b205-format-" + trial)
source = out / "快哉.md"
raw = source.read_bytes()
body = raw.decode("utf-8").replace("\r\n", "\n").split("---", 2)[2].strip()
assert not (out / "index.html").exists()
token = subprocess.check_output(["gh", "auth", "token", "--user", "stop-cran"]).decode().strip()
headers = {"Authorization": f"Bearer {token}", "Accept": "application/vnd.github+json",
           "X-GitHub-Api-Version": "2022-11-28", "Content-Type": "application/json"}
user = json.load(urllib.request.urlopen(urllib.request.Request("https://api.github.com/user", headers=headers)))
assert user["login"] == "stop-cran"
payload = json.dumps({"text": body, "mode": "gfm", "context": "stop-cran/learning-japanese"}).encode()
rendered = urllib.request.urlopen(urllib.request.Request("https://api.github.com/markdown", data=payload, headers=headers)).read()
(out / "body.gfm.html").write_bytes(rendered)
before = (F / "b205-author-v3-preview" / "16.html").read_text("utf-8")
assert before.count("<main>") == before.count("</main>") == 1
page_text = before.split("<main>")[0] + "<main>" + rendered.decode() + "</main></html>"
page_text = page_text.replace("B205 draft", "B205 " + trial).replace(
    "Content version e43c81ed1ef15980.", "Private formatting alternative; not installed.")
(out / "index.html").write_text(page_text, "utf-8", newline="\n")
rows = []
with sync_playwright() as runtime:
    browser = runtime.chromium.launch(channel="msedge", headless=True)
    for label, width, height in [("desktop", 1280, 900), ("mobile", 390, 844)]:
        page = browser.new_page(viewport={"width": width, "height": height})
        page.goto((out / "index.html").as_uri(), wait_until="load")
        page.evaluate("document.fonts.ready")
        facts = page.evaluate("""() => ({documentWidth:document.documentElement.scrollWidth,
            tables:[...document.querySelectorAll('main table')].map(t=>({
              width:t.clientWidth,scrollWidth:t.scrollWidth,cells:[...t.rows].map(r=>r.cells.length)}))})""")
        assert facts["documentWidth"] <= width + 1
        image = out / (label + ".png")
        page.screenshot(path=str(image), full_page=True)
        if label == "mobile" and page.locator("main table").count():
            table = page.locator("main table")
            reach = table.evaluate("(t)=>{t.scrollLeft=t.scrollWidth;return {left:t.scrollLeft,max:t.scrollWidth-t.clientWidth};}")
            assert abs(reach["left"] - reach["max"]) <= 1
            table.screenshot(path=str(out / "mobile-table-right.png"))
        rows.append({"viewport": label, "facts": facts, "image": image.name,
                     "sha256": hashlib.sha256(image.read_bytes()).hexdigest()})
        page.close()
    browser.close()
(out / "capture.json").write_text(json.dumps({
    "sourceSha256": hashlib.sha256(raw).hexdigest(),
    "renderer": "Same GitHub Markdown API and local CSS as the genuine round-zero baseline.",
    "captures": rows, "limits": "Uninstalled formatting alternative; no visual inspection is implied by capture."
}, ensure_ascii=False, indent=2) + "\n", "utf-8")
print(json.dumps(rows, ensure_ascii=False))
