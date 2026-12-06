"""Verify carried reverse-word evidence against every installed consumed field."""
from pathlib import Path
import hashlib
import json
import shutil
import subprocess

import yaml

ROOT, F = Path.cwd(), Path(__file__).parent
C = Path(r"C:\Users\romanko\.copilot\session-state\08539ac5-45ce-40ef-908f-2cd9a0b6eda3\files")
SRC = C / "b206-reverse-word-inputs-52fe464d"
OUT = F / "b206-carried-reverse-word-review-v2"
BASE = "12d2748770667f2a39a975d090d441b1b11e4733"
sha = lambda raw: hashlib.sha256(raw).hexdigest()
expected = {
    "input-projection.tsv": "032e5e08ae2bbada6bb7bbec7438f4eee798eae8acd235b4441d341b24342a97",
    "draft-prose-map.json": "f75f68a128d7a20fec9481e314d8e71f3430eb229694f2dfe4ff199e1d58eef9",
    "n1_b206_reverse_words.py": "2bac177d6c0b70884333a1cb1f4c439e724a28f93d7713b27350e9a33871f6b8",
    "N1B206ReverseWords.kt": "872a7597d83e4b6e58e98129a07cd932214bfeb3f7d494828a82d1cd4e5dad17",
}
assert not OUT.exists()
receipt_raw = (C / "n1-b206-reverse-word-donor-12d27487.json").read_bytes()
assert sha(receipt_raw) == "52fe464d9b2ced27999ac4f8db3761ceda85afc4f3b799143f730418591d1385"
receipt = json.loads(receipt_raw)
assert receipt["content"] == BASE
assert receipt["manifestSha256"] == sha(subprocess.check_output(["git", "show", BASE + ":manifest.json"]))
for name, digest in expected.items():
    assert sha((SRC / name).read_bytes()) == digest, name
assert expected["input-projection.tsv"] == receipt["inputProjectionSha256"]
assert expected["draft-prose-map.json"] == receipt["draftProseMapSha256"]
assert expected["n1_b206_reverse_words.py"] == receipt["runnerSha256"]
assert expected["N1B206ReverseWords.kt"] == receipt["harnessSha256"]
manifest_raw = (ROOT / "manifest.json").read_bytes()
manifest = json.loads(manifest_raw)
metadata, hashes = {}, {}
for name, digest in manifest["files"].items():
    if not name.startswith(("kanji/", "words/")) or not name.endswith(".md"):
        continue
    raw = (ROOT / name).read_bytes().replace(b"\r\n", b"\n")
    assert sha(raw) == digest, name
    metadata[name] = yaml.safe_load(raw.decode("utf-8-sig").split("---", 2)[1])
    hashes[name] = digest
projection = (SRC / "input-projection.tsv").read_bytes()
rebuilt, names, counts = [], [], {}
for line in projection.decode().splitlines():
    fields = line.split("\t")
    stage, identity = fields[:2]
    assert stage in ("L", "N", "W", "C")
    name = f"{'kanji' if stage in ('L', 'N') else 'words'}/{identity}.md"
    names.append(name)
    meta = metadata[name]
    if stage in ("L", "N"):
        assert fields == [stage, meta["kanji"], str(meta.get("jlpt") or "")]
        assert (stage == "N") == (identity in "奎嬉孟宏宥")
    else:
        assert fields == [stage, meta["word"], meta["reading"], ",".join(meta["kanji"]),
                          ",".join(meta["tags"]), str(meta.get("jlpt") or "")]
        assert (stage == "C") == (identity in {"奎", "孟春", "宏壮", "宥める"})
    rebuilt.append("\t".join(fields))
    counts[stage] = counts.get(stage, 0) + 1
assert counts == {"L": 2045, "N": 5, "W": 5808, "C": 4}
assert len(names) == len(set(names)) and set(names) == set(metadata)
assert ("\n".join(rebuilt) + "\n").encode() == projection
prose = json.loads((SRC / "draft-prose-map.json").read_bytes())
changed = [name for name, digest in prose.items() if sha((ROOT / name).read_bytes()) != digest]
assert set(changed) == {f"kanji/{c}.md" for c in "奎嬉孟宏宥春"} | {"words/宏壮.md"}
OUT.mkdir()
for name in (*expected, "n1_b206_word_check.py"):
    shutil.copyfile(SRC / name, OUT / name)
(OUT / "original-receipt.json").write_bytes(receipt_raw)
report = {
    "status": "carried-coordinator-execution-with-fresh-writer-projection-binding",
    "originalReceiptSha256": sha(receipt_raw), "sourceFiles": {p.name: sha(p.read_bytes()) for p in OUT.iterdir()},
    "currentManifestSha256": sha(manifest_raw), "currentContentVersion": manifest["contentVersion"],
    "allConsumedRuntimeHashes": hashes, "projectionSha256": sha(projection),
    "consumedProjectionByteEqual": True, "recordCounts": counts, "changedArticleBytesSinceOriginalInput": changed,
    "limits": [
        "The writer verified the receipt/source/input hashes and every consumed field against installed manifest-bound content. The coordinator's JVM execution and dictionary scan were not rerun.",
        "Five new kanji and retained 春 differ from the original draft, and 宏壮 now has one extra Meaning exclusion. The prior failed helper omitted 春 from its raw-file changed-set assertion; all7862 consumed fields had already matched. All four word bodies are unchanged. Every reading-consumed field across all7862 records matches; neither full-article equality nor a fresh JVM execution is claimed.",
        "Word meaning exclusions are outside this reading-only projection. This receipt provides no word-meaning evidence.",
        "Source files were copied for inspection; original environment paths in the helper are historical, not instructions to execute here.",
        *receipt["limits"],
    ],
}
(OUT / "binding.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"consumedProjectionByteEqual": True, "records": counts,
                  "contentVersion": manifest["contentVersion"], "execution": "carried, not rerun"}))
