"""Check exact B205 learner blobs for the documented Android rare-Han ranges."""
import hashlib
import json
import subprocess
from pathlib import Path

F = Path(__file__).parent
SNAPSHOT = "1319c8e35ea327d6c9742c0a6ca7d9d3b1a875b1"
BASE = "03ab49d3433cd84540495b3de317877f33a68f0f"
RANGES = ((0x2E80, 0x2FDF), (0x3400, 0x4DBF), (0xF900, 0xFAFF), (0x20000, 0x2FFFF))


def hits(text):
    return [
        {"line": number, "character": ch, "codePoint": f"U+{ord(ch):04X}"}
        for number, line in enumerate(text.splitlines(), 1)
        for ch in sorted(set(line), key=ord)
        if any(low <= ord(ch) <= high for low, high in RANGES)
    ]


for low, high in RANGES:
    assert hits(chr(low)) and hits(chr(high))
    assert not hits(chr(low - 1)) and not hits(chr(high + 1))
assert not hits("叶哉啄喬嘉圭")
state = json.loads((F / "b205-panel-state.json").read_bytes())
assert state["snapshot"] == SNAPSHOT and state["base"] == BASE
rows = []
for category, names in (("new", state["commonNewArticles"]), ("retained", state["commonReusedArticles"])):
    for name in names:
        raw = subprocess.check_output(["git", "show", SNAPSHOT + ":" + name])
        row = {
            "path": name, "category": category,
            "sha256": hashlib.sha256(raw).hexdigest(),
            "rareHanRangeHits": hits(raw.decode("utf-8")),
        }
        if category == "retained":
            before = subprocess.check_output(["git", "show", BASE + ":" + name])
            row["baseSha256"] = hashlib.sha256(before).hexdigest()
            row["baseRareHanRangeHits"] = hits(before.decode("utf-8"))
        rows.append(row)
assert len(rows) == 17 and sum(r["category"] == "new" for r in rows) == 13
unexpected = [r for r in rows if r["rareHanRangeHits"]]
record = {
    "snapshot": SNAPSHOT, "acceptedBase": BASE, "newArticles": 13, "retainedArticles": 4,
    "rangesChecked": [[f"U+{low:04X}", f"U+{high:04X}"] for low, high in RANGES],
    "boundaryControls": "Each inclusive endpoint accepted, each adjacent out-of-range code point rejected; all six batch glyphs are outside the four ranges.",
    "articleBlobs": rows, "articlesWithRangeHits": len(unexpected),
    "method": "Read all seventeen exact Git learner blobs and classify every Unicode code point per line. Retained articles also retain exact accepted-base hashes and range observations.",
    "scope": "These documented ranges only. No Android covered-set/font inventory, native renderer, physical device, or repair of prior baseline glyph defects is certified.",
}
target = F / ("b205-glyph-check-" + SNAPSHOT[:12] + ".json")
assert not target.exists()
target.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"snapshot": SNAPSHOT, "articles": len(rows), "articlesWithRangeHits": len(unexpected),
                  "receiptSha256": hashlib.sha256(target.read_bytes()).hexdigest()}))
assert not unexpected, [(r["path"], r["rareHanRangeHits"]) for r in unexpected]
