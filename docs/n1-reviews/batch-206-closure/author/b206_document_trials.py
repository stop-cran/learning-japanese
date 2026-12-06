"""Preserve the actual visual decision and a bounded uninstalled alternative."""
from pathlib import Path
import ast
import copy
import hashlib
import html
import json
import posixpath
import re
import subprocess
import sys
import urllib.request
from urllib.parse import unquote, urlsplit

F, ROOT = Path(__file__).parent, Path.cwd()
SCORES = F / "b206-document-scores"
sha = lambda raw: hashlib.sha256(raw).hexdigest()


def load(path):
    return json.loads(path.read_bytes())


def store(path, value):
    assert not path.exists(), path
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")


if sys.argv[1] == "reject-tables":
    proposal = load(SCORES / "round-2.json")
    images = F / "b206-author-v2-render"
    capture = load(images / "results.json")
    assert capture["contentVersion"] == "04370e4c38a4db68"
    corrected = {}
    for number in (0, 1, 2):
        record = load(SCORES / f"round-{number}.json")
        values = copy.deepcopy(record["scores"])
        for name in values:
            if name.startswith("kanji/"):
                values[name][6] = 3
            if number == 2 and name.startswith("words/"):
                values[name][9] = 4
        corrected[str(number)] = values
    observed = {}
    tables = {}
    archive = SCORES / "rejected-tables"
    archive.mkdir()
    for name in proposal["changed"]:
        raw = (ROOT / name).read_bytes()
        assert sha(raw) == proposal["snapshot"][name]["rawSha256"]
        (archive / Path(name).name).write_bytes(raw)
        for row in capture["captures"]:
            if row["article"] != name:
                continue
            observed[row["screenshot"]] = sha((images / row["screenshot"]).read_bytes())
            if row["viewport"] == "mobile":
                assert len(row["facts"]["tables"]) == 1
                table = row["facts"]["tables"][0]
                edge = table["rightEdgeCapture"]
                observed[edge] = sha((images / edge).read_bytes())
                tables[name] = table
    assert len(observed) == 12 and len(tables) == 4
    record = {
        "round": 2, "kind": "post-render-author-assessment", "decision": "reject",
        "supersedesProvisionalDecision": "round-2.json",
        "originalRecordsPreserved": {f"round-{n}.json": sha((SCORES / f"round-{n}.json").read_bytes()) for n in (0, 1, 2)},
        "correctedScores": corrected,
        "scoringCorrection": "The original kanji scannability ratings applied the comparison-table hard check only to word Synonyms sections. The five kanji Notes also contain prose comparisons. Apply the same strict check to all nine new articles: their retained scannability score is 3. This is a disclosed correction, not a claim that the earlier recorded scores were different.",
        "observation": "The four tables are clear at 1280px. At 390px, their explanations are initially clipped; scrolling to the reachable right edge hides the written-word labels. This adds navigation absent from the original prose/bullets. The accessibility dimension drops from 4.5 to 4, so the trial cannot be retained even though its average rises.",
        "actualImagesViewed": observed, "mobileTableFacts": tables,
        "renderFailure": False,
        "limits": "GFM with the same local CSS, not Android rendering. A reachable table is not a technical failure, but this formatting trial worsened narrow-screen use. Numeric judgments are not linguistic certification.",
        "next": "Restore the four words. Test one uninstalled bullet alternative for 孟春; no claim that every possible alternative is exhausted.",
    }
    store(SCORES / "round-2-render-assessment.json", record)
    print(json.dumps({"decision": "reject", "actuallyViewedTrialImages": len(observed), "mobileScroll": {n: t["maxScroll"] for n, t in tables.items()}}))
elif sys.argv[1] == "render-bullets":
    from playwright.sync_api import sync_playwright

    folder = F / "b206-format-trial3"
    source = folder / "孟春.md"
    assert not (folder / "capture.json").exists()
    raw = source.read_bytes()
    original = (F / "b206-draft-v2" / "words" / "孟春.md").read_text("utf-8")
    text = raw.decode("utf-8").replace("\r\n", "\n")
    assert text.split("## Synonyms and antonyms")[0] == original.split("## Synonyms and antonyms")[0]
    assert text.split("## Distinctive meaning")[1] == original.split("## Distinctive meaning")[1]
    template = (F / "b206-author-v2-preview-effective.py").read_text("utf-8")
    parsed = ast.parse(template)
    style = next(ast.literal_eval(node.value) for node in parsed.body
                 if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "style" for t in node.targets))
    token = subprocess.check_output(["gh", "auth", "token", "--user", "stop-cran"], text=True).strip()
    headers = {"Authorization": f"Bearer {token}", "Accept": "application/vnd.github+json",
               "Content-Type": "application/json", "X-GitHub-Api-Version": "2022-11-28"}
    user = json.load(urllib.request.urlopen(urllib.request.Request("https://api.github.com/user", headers=headers)))
    assert user["login"] == "stop-cran"
    payload = json.dumps({"text": text.split("---", 2)[2].strip(), "mode": "gfm",
                          "context": "stop-cran/learning-japanese"}).encode()
    body = urllib.request.urlopen(urllib.request.Request("https://api.github.com/markdown", data=payload, headers=headers)).read()
    (folder / "body.gfm.html").write_bytes(body)
    preview = F / "b206-author-v2-preview"
    index = {r["article"]: r["page"] for r in load(preview / "inventory.json")["articles"]}

    def links(match):
        href = html.unescape(match.group(1))
        parsed = urlsplit(href)
        if parsed.scheme or parsed.netloc or not parsed.path:
            return match.group(0)
        target = posixpath.normpath(posixpath.join("words", unquote(parsed.path)))
        assert (ROOT / target).is_file(), target
        value = (preview / index[target]).as_uri() if target in index else (ROOT / target).as_uri()
        return 'href="' + html.escape(value, quote=True) + '"'

    rendered = re.sub(r'href="([^"]+)"', links, body.decode())
    page_path = folder / "index.html"
    page_path.write_text('<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
                        f'<style>{style}</style><header>B206 uninstalled bullet trial: 孟春</header><main>{rendered}</main></html>',
                        "utf-8", newline="\n")
    observations = []
    with sync_playwright() as runtime:
        browser = runtime.chromium.launch(channel="msedge", headless=True)
        try:
            for label, width in (("desktop", 1280), ("mobile", 390)):
                page = browser.new_page(viewport={"width": width, "height": 900}, device_scale_factor=1)
                page.goto(page_path.as_uri())
                page.evaluate("document.fonts.ready")
                facts = page.evaluate("() => ({width:innerWidth, documentWidth:document.documentElement.scrollWidth, tables:document.querySelectorAll('main table').length})")
                assert facts["documentWidth"] <= width and facts["tables"] == 0
                image = folder / f"{label}.png"
                page.screenshot(path=str(image), full_page=True)
                observations.append({"viewport": label, "facts": facts, "image": image.name, "sha256": sha(image.read_bytes())})
                page.close()
        finally:
            browser.close()
    store(folder / "capture.json", {"article": "words/孟春.md", "sourceSha256": sha(raw),
                                   "gfmSha256": sha(body), "captures": observations,
                                   "renderer": "GitHub Markdown API; same local responsive CSS; headless Edge",
                                   "initialAttempt": "Before rendering or network access, the section-equality assertion failed because read_bytes().decode retained 23/5 CRLF sequences while read_text normalized them. A read-only probe confirmed both sections equal after LF normalization; normalize both for the semantic comparison and keep the raw source hash.",
                                   "limits": "Uninstalled formatting trial. Not Android/device evidence."})
    print(json.dumps({"trial": 3, "captures": len(observations), "uninstalled": True}))
else:
    raise ValueError(sys.argv[1])
