"""Test two bounded formatting alternatives without installing either."""
from pathlib import Path
import ast
import copy
import hashlib
import html
import json
import re
import subprocess
import sys
import urllib.request

from playwright.sync_api import sync_playwright

F, ROOT = Path(__file__).parent, Path.cwd()
OUT = F / "b207-format-trials"
SCORES = F / "b207-document-scores"
sha = lambda raw: hashlib.sha256(raw).hexdigest()


def save(path, value):
    assert not path.exists(), path
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n",
                    "utf-8", newline="\n")


assert not OUT.exists()
OUT.mkdir()
baseline = json.loads((SCORES / "round-0.json").read_bytes())
corrected = copy.deepcopy(baseline["scores"])
for name in corrected:
    corrected[name][6] = 3
save(SCORES / "baseline-hard-check-correction.json", {
    "originalRecordSha256": sha((SCORES / "round-0.json").read_bytes()),
    "scores": corrected,
    "reason": "The first prospective record applied the comparison-table hard check only to words. The five kanji Notes also contain prose comparisons. Correct the same rule consistently before evaluating any trial; do not overwrite the original record.",
    "priorEvidence": "B206 round-2-render-assessment recorded the same hard-check correction and rejected scrolling comparison tables. These B207 trials use the present source and are not relabelled B206 captures.",
    "average": sum(map(sum, corrected.values())) / 110, "minimum": 3,
})
source = (ROOT / "kanji" / "尭.md").read_text("utf-8")
old = (
    "[喬](喬.md) and [高](高.md) also concern height. They are not interchangeable in every word.\n\n"
    "For the lower shape, compare [元](元.md), [先](先.md), and [売](売.md). Similar spreading strokes do not make the complete characters identical. "
)
assert source.count(old) == 1
variants = {
    "table": (
        "| Compare | What the comparison shows |\n| --- | --- |\n"
        "| [喬](喬.md) and [高](高.md) | Also concern height; they are not interchangeable in every word. |\n"
        "| [元](元.md), [先](先.md), and [売](売.md) | Compare the lower spreading strokes. The complete characters are not identical. |\n\n"
    ),
    "bullets": (
        "- [喬](喬.md) and [高](高.md) also concern height. They are not interchangeable in every word.\n"
        "- For the lower shape, compare [元](元.md), [先](先.md), and [売](売.md). Similar spreading strokes do not make the complete characters identical.\n\n"
    ),
}
template = ast.parse((F / "b207-author-v3-preview-effective.py").read_text("utf-8"))
style = next(ast.literal_eval(n.value) for n in template.body if
             isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "style" for t in n.targets))
token = subprocess.check_output(["gh", "auth", "token", "--user", "stop-cran"], text=True).strip()
headers = {"Authorization": "Bearer " + token, "Accept": "application/vnd.github+json",
           "Content-Type": "application/json", "X-GitHub-Api-Version": "2022-11-28"}
assert json.load(urllib.request.urlopen(urllib.request.Request("https://api.github.com/user", headers=headers)))["login"] == "stop-cran"
receipts = []
with sync_playwright() as runtime:
    browser = runtime.chromium.launch(channel="msedge", headless=True)
    try:
        for name, replacement in variants.items():
            folder = OUT / name
            folder.mkdir()
            text = source.replace(old, replacement)
            raw = text.encode()
            (folder / "尭.md").write_bytes(raw)
            payload = json.dumps({"text": text.split("---", 2)[2].strip(), "mode": "gfm",
                                  "context": "stop-cran/learning-japanese"}).encode()
            body = urllib.request.urlopen(urllib.request.Request(
                "https://api.github.com/markdown", headers=headers, data=payload)).read()
            (folder / "body.gfm.html").write_bytes(body)
            page_path = folder / "index.html"
            page_path.write_text('<!doctype html><html lang="en"><meta charset="utf-8">'
                '<meta name="viewport" content="width=device-width,initial-scale=1">'
                f"<style>{style}</style><header>B207 uninstalled {html.escape(name)} trial</header>"
                f"<main>{body.decode()}</main></html>", "utf-8", newline="\n")
            observations = []
            for viewport, width in (("desktop", 1280), ("mobile", 390)):
                page = browser.new_page(viewport={"width": width, "height": 900}, device_scale_factor=1)
                page.goto(page_path.as_uri(), wait_until="load")
                page.evaluate("document.fonts.ready")
                facts = page.evaluate("""() => ({width:innerWidth,
                  documentWidth:document.documentElement.scrollWidth,
                  tables:[...document.querySelectorAll('main table')].map(t=>({
                    width:t.clientWidth,scrollWidth:t.scrollWidth,rows:t.rows.length}))})""")
                assert facts["documentWidth"] <= width
                path = folder / f"{viewport}.png"
                page.screenshot(path=str(path), full_page=True)
                observations.append({"viewport": viewport, "facts": facts,
                                     "image": path.name, "sha256": sha(path.read_bytes())})
                if viewport == "mobile" and name == "table":
                    last = page.locator("main table").last
                    reach = last.evaluate("(t)=>{t.scrollLeft=t.scrollWidth;return {left:t.scrollLeft,max:t.scrollWidth-t.clientWidth}}")
                    assert abs(reach["left"] - reach["max"]) <= 1
                    edge = folder / "mobile-comparison-right.png"
                    last.screenshot(path=str(edge))
                    observations[-1]["rightEdge"] = {"image": edge.name, "sha256": sha(edge.read_bytes()), **reach}
                page.close()
            receipts.append({"trial": name, "sourceSha256": sha(raw), "baseSourceSha256": sha(source.encode()),
                             "gfmSha256": sha(body), "captures": observations})
    finally:
        browser.close()
save(OUT / "capture.json", {"article": "kanji/尭.md", "trials": receipts,
    "renderer": "GitHub Markdown API with the identical author-preview CSS; headless Edge",
    "status": "Uninstalled alternatives awaiting actual visual assessment.",
    "limits": "Local trial links were not rewritten into a navigation fixture. These captures assess layout, not link resolution or Android/device rendering."})
lint = Path(r"C:\Users\romanko\AppData\Local\agency\plugins\sessions\agency-plugin-dYNBCCzNvCf0qdn8.p29100\root-1\ada-katana\lib\ada_readability.py")
results = {}
for name in baseline["scores"]:
    command = [sys.executable, "-B", "-X", "utf8", str(lint), "lint", "--file", str(ROOT / name), "--kind", "doc"]
    result = subprocess.run(command, capture_output=True, timeout=60)
    text = result.stdout + result.stderr
    (OUT / (name.replace("/", "-") + ".lint.txt")).write_bytes(text)
    results[name] = {"exitCode": result.returncode, "outputSha256": sha(text)}
save(OUT / "lint.json", results)
print(json.dumps({"uninstalledTrials": len(receipts), "captures": 5,
                  "lintFailures": [p for p, r in results.items() if r["exitCode"] != 0]}))
