"""Pair exact screenshots at native resolution for bounded visual inspection."""
import hashlib
import json
from pathlib import Path

from PIL import Image, ImageDraw

F = Path(__file__).parent
source = F / "b200-render-author-checked"
scroll = F / "b200-scroll-author-checked"
output = F / "b200-render-dossier"
output.mkdir(exist_ok=False)
captures = json.loads((source / "results.json").read_bytes())
assert captures["contentVersion"] == "0b9ae15a0c09faaf"
records = []


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def save(name, canvas, inputs):
    destination = output / name
    canvas.save(destination)
    records.append({
        "file": name, "sha256": digest(destination),
        "dimensions": list(canvas.size),
        "inputs": [
            {"file": str(path.relative_to(F)), "sha256": digest(path)}
            for path in inputs
        ],
        "operation": "Native-resolution pixels, no scaling or cropping; labeled padding only.",
    })


desktop = [r for r in captures["captures"] if r["viewport"] == "desktop"]
mobile = {r["article"]: r for r in captures["captures"] if r["viewport"] == "mobile"}
assert len(desktop) == len(mobile) == 38
for index, left in enumerate(desktop):
    right = mobile[left["article"]]
    paths = [source / row["screenshot"] for row in (left, right)]
    for path, row in zip(paths, (left, right), strict=True):
        assert digest(path) == row["screenshotSha256"]
    with Image.open(paths[0]) as a, Image.open(paths[1]) as b:
        image = Image.new("RGB", (a.width + b.width + 12, max(a.height, b.height) + 24), "#dddddd")
        ImageDraw.Draw(image).text((4, 5), f"{index:02d}: desktop 1280px | mobile 390px", fill="black")
        image.paste(a, (0, 24))
        image.paste(b, (a.width + 12, 24))
        save(f"article-{index:02d}.png", image, paths)
    records[-1]["article"] = left["article"]

edges = sorted(scroll.glob("mobile-*-right.png"))
assert len(edges) == 20
for index in range(0, len(edges), 4):
    paths = edges[index:index + 4]
    images = [Image.open(path) for path in paths]
    width = max(image.width for image in images) + 12
    height = max(image.height for image in images) + 30
    canvas = Image.new("RGB", (2 * width, 2 * height), "#dddddd")
    draw = ImageDraw.Draw(canvas)
    for position, (path, image) in enumerate(zip(paths, images, strict=True)):
        x, y = (position % 2) * width, (position // 2) * height
        draw.text((x + 3, y + 4), path.name, fill="black")
        canvas.paste(image, (x, y + 24))
    save(f"table-edges-{index // 4 + 1:02d}.png", canvas, paths)
    for image in images:
        image.close()

(output / "inventory.json").write_text(json.dumps({
    "contentVersion": captures["contentVersion"],
    "sourceResultsSha256": digest(source / "results.json"),
    "scrollResultsSha256": digest(scroll / "results.json"),
    "records": records,
    "limits": [
        "Faithful compositions of browser captures, not another renderer execution.",
        "Inventory generation does not establish that a person or reviewer inspected the images.",
        "Not native Android, handset, touch, accessibility or native-speaker acceptance.",
    ],
}, ensure_ascii=False, indent=2) + "\n", "utf-8")
print(json.dumps({"articlePairs": len(desktop), "tableEdgeSheets": 5, "output": str(output)}))
