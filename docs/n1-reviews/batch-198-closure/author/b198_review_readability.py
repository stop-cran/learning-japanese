"""Keep a separate text-check and inspected-render receipt for the corrections."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

F, root = Path(__file__).parent, Path.cwd()
lint = Path(r"C:\Users\romanko\AppData\Local\agency\plugins\sessions\agency-plugin-dYNBCCzNvCf0qdn8.p29100\root-1\ada-katana\lib\ada_readability.py")
assert lint.is_file()
sha = lambda data: hashlib.sha256(data).hexdigest()
paths = ["kanji/鍛.md", "kanji/鎌.md", "kanji/鎮.md", "words/閲覧.md", "words/闘争.md"]
rows = []
for name in paths:
    result = subprocess.run([sys.executable, "-B", "-X", "utf8", str(lint), "lint",
                             "--file", str(root / name), "--kind", "doc"],
                            capture_output=True, text=True, encoding="utf-8")
    rows.append({"article": name, "sha256": sha((root / name).read_bytes()),
                 "exit": result.returncode, "stdout": result.stdout, "stderr": result.stderr})
    print(name + ": " + str(result.returncode))
version = json.loads((root / "manifest.json").read_bytes())["contentVersion"]
images = []
for folder in ("b198-render-review-fixes", "b198-scroll-review-fixes"):
    receipt = json.loads((F / folder / "results.json").read_bytes())
    assert receipt["contentVersion"] == version
    records = receipt.get("captures", receipt.get("records"))
    assert len(records) == (6 if "render" in folder else 3)
    for row in records:
        assert sha((F / folder / row["screenshot"]).read_bytes()) == row["screenshotSha256"]
        images.append({"article": row["article"], "path": folder + "/" + row["screenshot"],
                       "sha256": row["screenshotSha256"]})
record = {"contentVersion": version, "checkerSha256": sha(lint.read_bytes()), "articles": rows,
          "authorInspectedImages": images,
          "authorObservation": "All six corrected-body full-page images and three right-edge reading-table images were opened and visually inspected. The metal/component mnemonic and idiom gloss are readable at both widths; copper comparison is intact. No observed clipped prose, malformed glyph or unreachable final table cell.",
          "limits": "Browser GFM/local CSS and synthetic wheel evidence only, not Android or device acceptance. Text lint and image hashes are not linguistic review."}
out = F / ("b198-review-readability-" + version + ".json")
assert not out.exists()
out.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
assert all(row["exit"] == 0 for row in rows), rows
