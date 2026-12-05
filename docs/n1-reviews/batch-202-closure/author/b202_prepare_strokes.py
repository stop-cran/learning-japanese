"""Verify and convert the first five name-use strokes outside shipped paths."""
from pathlib import Path
import hashlib
import json
import subprocess
import sys

F, ROOT = Path(__file__).parent, Path.cwd()
OUT = F / "b202-research" / "strokes"
window = json.loads((OUT.parent / "investigation-window.json").read_bytes())
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == window["baseCommit"]
assert "".join(row["kanji"] for row in window["lookupRows"]) == "之也亘亦亨"
sys.path.insert(0, str(ROOT / "tools"))
import generate_strokes

variants = json.loads((ROOT / "tools" / "order_variants.json").read_bytes())
snapshot = json.loads((ROOT / "docs" / "n1-source-snapshot.json").read_bytes())
converter_hash = hashlib.sha256(Path(generate_strokes.__file__).read_bytes().replace(b"\r\n", b"\n")).hexdigest()
assert converter_hash == snapshot["kanjivg"]["converter"]["normalizedSha256"]
assert generate_strokes.KANJIVG_REVISION == snapshot["kanjivg"]["revision"]
OUT.mkdir(exist_ok=True)


def preserve(path, raw):
    if path.exists():
        assert path.read_bytes() == raw, path
    else:
        path.write_bytes(raw)


evidence = []
for row in window["lookupRows"]:
    ch = row["kanji"]
    path = OUT / f"{ord(ch):05x}.svg"
    svg = path.read_bytes() if path.exists() else generate_strokes.fetch_svg(ch).encode("utf-8")
    inventory = row["kanjivgInventory"]
    blob = hashlib.sha1(f"blob {len(svg)}\0".encode() + svg).hexdigest()
    assert len(svg) == inventory["size"] and blob == inventory["sha"], ch
    stroke = generate_strokes.convert(ch, svg.decode("utf-8"))
    if ch in variants:
        stroke["orderVariants"] = variants[ch]
    assert stroke["strokeCount"] == len(stroke["strokes"]) == row["metadata"]["strokes"]
    assert all(len(s["points"]) == generate_strokes.POINTS_PER_STROKE for s in stroke["strokes"])
    raw = (json.dumps(stroke, ensure_ascii=False, separators=(",", ":")) + "\n").encode()
    preserve(path, svg)
    preserve(OUT / (ch + ".json"), raw)
    evidence.append({
        "kanji": ch,
        "revision": generate_strokes.KANJIVG_REVISION,
        "gitBlob": blob,
        "bytes": len(svg),
        "sha256": hashlib.sha256(svg).hexdigest(),
        "runtimeSha256": hashlib.sha256(raw).hexdigest(),
        "dictionaryStrokeCount": row["metadata"]["strokes"],
        "sourceStrokePaths": stroke["strokeCount"],
        "pointsPerStroke": generate_strokes.POINTS_PER_STROKE,
        "converterNormalizedSha256": converter_hash,
    })
preserve(OUT.parent / "stroke-evidence.json",
         (json.dumps(evidence, ensure_ascii=False, indent=2) + "\n").encode("utf-8"))
print("Verified off-runtime stroke files:", len(evidence), "; reviewed/published: 0")
