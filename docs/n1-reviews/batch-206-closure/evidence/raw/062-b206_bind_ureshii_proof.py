"""Bind the carried exact-input preferred-donor proof without rerunning it."""
from pathlib import Path
import hashlib
import json
import shutil

import yaml

ROOT, F = Path.cwd(), Path(__file__).parent
C = Path(r"C:\Users\romanko\.copilot\session-state\08539ac5-45ce-40ef-908f-2cd9a0b6eda3\files")
SRC = C / "b206-ureshii-replay-fe852281"
OUT = F / "b206-carried-ureshii-v1"
sha = lambda raw: hashlib.sha256(raw).hexdigest()
receipt_raw = (C / "n1-b206-ureshii-preferred-proof-fe852281.json").read_bytes()
assert sha(receipt_raw) == "b5b63932a174fe9732d7ff739bdd51c4b524e432b21d61903346de852ea355e9"
receipt = json.loads(receipt_raw)
expected = {
    "n1_b206_ureshii_guard.py": receipt["runnerSha256"],
    "N1UreshiiReachability.kt": receipt["harnessSha256"],
    "input-projection.tsv": receipt["inputProjectionSha256"],
    "reading_options.txt": receipt["staticReportSha256"],
    "archived-reading_options.py": receipt["archivedInspectorSha256"],
    "native-KanjiReadings.kt": receipt["nativeReadingKtSha256"],
}
assert not OUT.exists()
for name, digest in expected.items():
    assert sha((SRC / name).read_bytes()) == digest, name
original_binary = F / "b206-native-installed-reading-v1" / "kanji.bin"
assert sha(original_binary.read_bytes()) == receipt["installedStreamSha256"]
manifest_raw = (ROOT / "manifest.json").read_bytes()
manifest = json.loads(manifest_raw)
assert manifest["contentVersion"] == "f908699273b0b8a7"
rows, hashes = [], {}
for name in sorted(n for n in manifest["files"] if n.startswith("kanji/") and n.endswith(".md")):
    raw = (ROOT / name).read_bytes().replace(b"\r\n", b"\n")
    hashes[name] = sha(raw)
    assert hashes[name] == manifest["files"][name], name
    h = yaml.safe_load(raw.decode("utf-8-sig").split("---", 2)[1])
    fields = [h["kanji"], *[",".join(values) for values in (
        h["onyomi"], h["kunyomi"], h.get("quizOnyomi", h["onyomi"]),
        h.get("quizKunyomi", h["kunyomi"]), h["distractors"], h["tags"])]]
    rows.append("\t".join(fields))
projection = ("\n".join(rows) + "\n").encode()
assert len(rows) == 2050
assert projection == (SRC / "input-projection.tsv").read_bytes()
assert sha((ROOT / "kanji" / "嬉.md").read_bytes().replace(b"\r\n", b"\n")) == receipt["installedKanjiSha256"]
OUT.mkdir()
for name in (*expected, "n1_b206_word_check.py"):
    shutil.copyfile(SRC / name, OUT / name)
(OUT / "original-receipt.json").write_bytes(receipt_raw)
record = {
    "status": "carried-coordinator-execution-with-fresh-writer-projection-binding",
    "originalReceiptSha256": sha(receipt_raw),
    "currentContentVersion": manifest["contentVersion"], "currentManifestSha256": sha(manifest_raw),
    "originalContentVersion": receipt["installedContentVersion"],
    "projectionByteEqual": True, "consumedKanjiRows": len(rows),
    "projectionSha256": sha(projection), "allConsumedKanjiHashes": hashes,
    "copiedEvidence": {p.name: sha(p.read_bytes()) for p in OUT.iterdir()},
    "resultLines": receipt["observations"],
    "limits": [
        "Fresh binding of every consumed reading/donor/tag field and the whole unchanged 嬉 article. The coordinator's JVM execution, compiled core JAR and source-build provenance are carried, not rebuilt or rerun.",
        "The source scripts retain their original environment paths for inspection, not instructions to execute them here.",
        "The original raw reading_options failure is preserved. Its unconditional fallback union is assessed against three filled preferred slots; the positive controls remove one preference, not the actual card from the pool.",
        *receipt["limits"],
    ],
}
(OUT / "binding.json").write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"contentVersion": manifest["contentVersion"], "projectionByteEqual": True,
                  "consumedKanjiRows": len(rows), "execution": "carried-not-rerun"}))
