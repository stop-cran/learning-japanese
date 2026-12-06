"""Compose lossless, labelled review plates from the actual final captures."""
import hashlib
import io
import json
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

F = Path(__file__).parent
SNAPSHOT = "27f0c05ca057d1db4e4dd7b48db6dc40bda6da3e"
RENDER = F / "b206-author-v3-render"
PREVIEW = F / "b206-author-v3-preview"
OUT = F / "b206-review-plates-27f0c05ca057"
sha = lambda raw: hashlib.sha256(raw).hexdigest()
load = lambda path: json.loads(path.read_bytes())
rawgit = lambda path: subprocess.check_output(
    ["git", "-c", "core.longpaths=true", "show", SNAPSHOT + ":" + path]
)
assert not OUT.exists()
freeze = load(F / "b206-review-freeze.json")
captures = load(RENDER / "results.json")
preview = load(PREVIEW / "inventory.json")
manifest = json.loads(rawgit("manifest.json"))
assert freeze["snapshot"] == SNAPSHOT
assert freeze["contentVersion"] == captures["contentVersion"] == preview["contentVersion"] == manifest["contentVersion"]
assert len(captures["captures"]) == 24 and len(preview["articles"]) == 12
pages = {row["article"]: row for row in preview["articles"]}
by_article = {}
for capture in captures["captures"]:
    article, viewport = capture["article"], capture["viewport"]
    assert viewport in ("desktop", "mobile")
    assert viewport not in by_article.setdefault(article, {})
    by_article[article][viewport] = capture
assert set(by_article) == set(pages)
font = ImageFont.load_default(size=14)
artifacts, records = {}, []
for index, (article, views) in enumerate(by_article.items()):
    assert set(views) == {"desktop", "mobile"}
    raw = rawgit(article)
    assert sha(raw.replace(b"\r\n", b"\n")) == manifest["files"][article]
    rendered_source = (Path.cwd() / article).read_bytes()
    assert sha(rendered_source) == pages[article]["rawSha256"], article
    assert rendered_source.replace(b"\r\n", b"\n") == raw.replace(b"\r\n", b"\n"), article
    inputs = []
    for viewport, x in (("desktop", 0), ("mobile", 1290)):
        capture = views[viewport]
        inputs.append((capture["screenshot"], capture["screenshotSha256"], x,
                       f"{viewport}: {capture['facts']['width']} px"))
    tables = views["mobile"]["facts"]["tables"]
    assert len(tables) <= 1
    if tables:
        table = tables[0]
        assert table["maxScroll"] == table["scrollWidth"] - table["width"] > 0
        inputs.append((table["rightEdgeCapture"], table["rightEdgeSha256"], 1690,
                       "same mobile table: fully right"))
    decoded, bindings = [], []
    for name, expected, x, label in inputs:
        path = RENDER / name
        assert sha(path.read_bytes()) == expected, name
        with Image.open(path) as image:
            copy = image.convert("RGB")
        decoded.append((copy, x, label))
        bindings.append({
            "source": path.relative_to(F).as_posix(), "sha256": expected,
            "size": list(copy.size), "plateRectangle": [x, 30, x + copy.width, 30 + copy.height],
        })
    width = max(x + image.width for image, x, _ in decoded)
    height = 30 + max(image.height for image, _, _ in decoded)
    assert width <= 2048 and height <= 2048
    plate = Image.new("RGB", (width, height), "#eeeeee")
    draw = ImageDraw.Draw(plate)
    for image, x, label in decoded:
        draw.text((x + 4, 6), label, font=font, fill="black")
        plate.paste(image, (x, 30))
    payload = io.BytesIO()
    plate.save(payload, format="PNG")
    with Image.open(io.BytesIO(payload.getvalue())) as reopened:
        for (image, x, _), binding in zip(decoded, bindings, strict=True):
            assert reopened.crop(binding["plateRectangle"]).tobytes() == image.tobytes()
    name = f"article-{index:02}.png"
    artifacts[name] = payload.getvalue()
    records.append({
        "article": article, "articleGitSha256": sha(raw),
        "rawRenderedSourceSha256": sha(rendered_source),
        "runtimeSha256": manifest["files"][article],
        "plate": name, "plateSha256": sha(artifacts[name]), "size": [width, height],
        "inputs": bindings, "decodedPixelsEqual": True,
    })
assert sum(len(row["inputs"]) for row in records) == 31
record = {
    "snapshot": SNAPSHOT, "contentVersion": manifest["contentVersion"],
    "renderer": preview["renderer"], "browser": captures["browser"],
    "sourceResultsSha256": sha((RENDER / "results.json").read_bytes()),
    "previewInventorySha256": sha((PREVIEW / "inventory.json").read_bytes()),
    "sourceHashBoundary": "The preview inventory binds raw checkout bytes; Git blobs and manifest runtime hashes are checked separately. Equality of the normalized source is required, not equality of CRLF and LF raw hashes.",
    "plates": records,
    "layout": "Labelled independent columns, not a unified page: full desktop, full mobile at left scroll, and the same mobile table at right scroll when present. The separate right crop is placed at the top, not its original page coordinates.",
    "limits": "Lossless pixel copies from real final-candidate captures; no rescaling, page edits or mock-ups. Composition/hash verification does not establish model pixel exposure, comprehension, interactive operation or Android/device acceptance. Original images remain available.",
}
artifacts["inventory.json"] = (json.dumps(record, ensure_ascii=False, indent=2) + "\n").encode()
OUT.mkdir()
for name, raw in artifacts.items():
    (OUT / name).write_bytes(raw)
print(json.dumps({
    "plates": len(records), "sourceCaptures": sum(len(row["inputs"]) for row in records),
    "bytes": sum(map(len, artifacts.values())),
    "inventorySha256": sha(artifacts["inventory.json"]),
    "losslessDecodedPixelChecks": 31,
}))
