"""Inspect the exact checkpoint's GFM layout and linked public GitHub objects."""
import ast
import hashlib
import json
import re
import subprocess
import urllib.request
from pathlib import Path
from urllib.parse import urlsplit

from PIL import Image
from playwright.sync_api import sync_playwright

F = Path(__file__).parent
sha = lambda raw: hashlib.sha256(raw).hexdigest()
draft_path = F / "b208-issue-comment.md"
raw = draft_path.read_bytes()
token = subprocess.check_output(["gh", "auth", "token", "--user", "stop-cran"]).decode().strip()
headers = {"Authorization": "Bearer " + token, "Accept": "application/vnd.github+json",
           "Content-Type": "application/json", "X-GitHub-Api-Version": "2022-11-28"}


def api(path):
    with urllib.request.urlopen(urllib.request.Request("https://api.github.com/" + path,
                                                      headers=headers)) as response:
        return json.load(response)


assert api("user")["login"] == "stop-cran"
links = []
for url in dict.fromkeys(re.findall(r"\]\((https://[^)]+)\)", raw.decode())):
    parsed = urlsplit(url)
    assert parsed.netloc == "github.com" and not parsed.query and not parsed.fragment
    parts = parsed.path.strip("/").split("/")
    repo, kind = "/".join(parts[:2]), parts[2]
    if kind == "commit":
        data = api(f"repos/{repo}/commits/{parts[3]}")
        assert data["sha"] == parts[3] and data["commit"]["verification"]["verified"]
        result = {"kind": kind, "commit": data["sha"], "verified": True}
    elif kind == "actions":
        assert parts[3] == "runs"
        data = api(f"repos/{repo}/actions/runs/{parts[4]}")
        assert data["conclusion"] == "success"
        result = {"kind": "ci", "headSha": data["head_sha"], "conclusion": data["conclusion"]}
    elif kind == "blob":
        ref, path = parts[3], "/".join(parts[4:])
        data = api(f"repos/{repo}/contents/{path}?ref={ref}")
        assert data["type"] == "file" and data["path"] == path
        result = {"kind": kind, "ref": ref, "gitBlob": data["sha"]}
    elif kind == "issues":
        data = api(f"repos/{repo}/issues/{parts[3]}")
        assert data["state"] == "open"
        result = {"kind": kind, "state": data["state"]}
    else:
        raise ValueError(url)
    links.append({"url": url, **result})

out = F / "b208-checkpoint-render"
assert not out.exists()
payload = json.dumps({"text": raw.decode(), "mode": "gfm",
                      "context": "stop-cran/learning-japanese"}).encode()
with urllib.request.urlopen(urllib.request.Request(
        "https://api.github.com/markdown", data=payload, headers=headers)) as response:
    gfm = response.read()
assert b"<h3" in gfm and not re.search(rb"<(?:script|iframe)\b", gfm, re.I)
tree = ast.parse((F / "b208-author-v4-preview-effective.py").read_text("utf-8"))
style, = [ast.literal_eval(node.value) for node in tree.body
          if isinstance(node, ast.Assign)
          and any(isinstance(target, ast.Name) and target.id == "style" for target in node.targets)]
page_text = (
    '<!doctype html><html lang="en"><meta charset="utf-8">'
    '<meta name="viewport" content="width=device-width,initial-scale=1">'
    '<title>B208 issue checkpoint preview</title><style>' + style + '</style>'
    '<header class="meta">Unposted issue checkpoint. GitHub Markdown API; local CSS.</header>'
    '<main>' + gfm.decode() + '</main></html>'
)
out.mkdir()
(out / "source.gfm.html").write_bytes(gfm)
(out / "index.html").write_text(page_text, "utf-8", newline="\n")
captures = []
with sync_playwright() as runtime:
    browser = runtime.chromium.launch(channel="msedge", headless=True)
    for label, width, height in (("desktop", 1280, 900), ("mobile", 390, 844)):
        page = browser.new_page(viewport={"width": width, "height": height}, device_scale_factor=1)
        page.goto((out / "index.html").as_uri(), wait_until="load")
        page.evaluate("document.fonts.ready")
        facts = page.evaluate("""() => ({
            title: document.querySelector('main h3')?.textContent,
            width: innerWidth, documentWidth: document.documentElement.scrollWidth,
            height: document.documentElement.scrollHeight,
            links: [...document.querySelectorAll('main a[href]')].filter(a=>!a.href.includes('#')).length
        })""")
        assert facts["title"] and facts["documentWidth"] <= width + 1
        image_path = out / (label + ".png")
        page.screenshot(path=str(image_path), full_page=True)
        row = {"viewport": label, "facts": facts, "file": image_path.name,
               "sha256": sha(image_path.read_bytes()), "tiles": []}
        if label == "mobile":
            with Image.open(image_path) as image:
                for number, top in enumerate(range(0, image.height, 1200), 1):
                    tile = out / f"mobile-part-{number}.png"
                    image.crop((0, max(0, top - 60), image.width, min(top + 1260, image.height))).save(tile)
                    row["tiles"].append({"file": tile.name, "sha256": sha(tile.read_bytes())})
        captures.append(row)
        page.close()
    browser.close()
record = {
    "draftSha256": sha(raw), "gfmSha256": sha(gfm), "links": links, "captures": captures,
    "renderer": "GitHub Markdown API plus local CSS; headless Microsoft Edge at1280 and390px",
    "limits": "Screenshots and DOM assertions are not a human observation. Writer pixel inspection is recorded separately.",
}
(out / "results.json").write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n",
                                   "utf-8", newline="\n")
print(json.dumps(record))
