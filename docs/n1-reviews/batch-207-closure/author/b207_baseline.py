"""Re-derive the next roster baseline from accepted main, without authoring cards."""
from collections import Counter
import hashlib
import json
from pathlib import Path
import subprocess

F, ROOT = Path(__file__).parent, Path.cwd()
BASE = "b9228b49c381aa1ddbd9478e49e4d9996cbe5420"
git = lambda *args: subprocess.check_output(["git", "--no-pager", *args], cwd=ROOT)
sha = lambda raw: hashlib.sha256(raw).hexdigest()
assert git("rev-parse", "HEAD").decode().strip() == BASE
assert git("rev-parse", "origin/main").decode().strip() == BASE
assert not git("status", "--porcelain")
accepted = json.loads((F / "zehi-type-cues-078eff5f436e/accepted-delivery.json").read_bytes())
assert accepted["receiptCommit"] == BASE
manifest_raw = git("show", BASE + ":manifest.json")
assert sha(manifest_raw) == accepted["manifestSha256"]
manifest = json.loads(manifest_raw)
source_raw = git("show", BASE + ":docs/n1-sources/source-index.json")
source = json.loads(source_raw)
pending = [row for row in source if row["statusAtFreeze"] == "pending"]
absent = [row for row in pending if row["article"] not in manifest["files"]]
assert (len(source), len(pending), len(pending)-len(absent), len(absent)) == (1232, 1228, 1060, 168)
record = {
    "baseCommit": BASE, "contentVersion": manifest["contentVersion"],
    "manifestSha256": sha(manifest_raw), "sourceIndexGitBlobSha256": sha(source_raw),
    "sourceRows": len(source), "frozenAdditions": len(pending),
    "deliveredAdditions": len(pending)-len(absent), "absent": len(absent),
    "absentGrades": dict(Counter(row["metadata"]["grade"] for row in absent)),
    "kanji": sum(name.startswith("kanji/") and name.endswith(".md") for name in manifest["files"]),
    "words": sum(name.startswith("words/") and name.endswith(".md") for name in manifest["files"]),
    "remainingRows": [{"kanji": row["kanji"], "sourceRow": row["sourceRow"],
                       "on": row["metadata"]["onyomi"], "kun": row["metadata"]["kunyomi"]} for row in absent],
    "status": "Verified delivered baseline; no B207 selection or publication yet.",
}
target = F / "b207-baseline.json"
raw = (json.dumps(record, ensure_ascii=False, indent=2) + "\n").encode()
assert not target.exists()
target.write_bytes(raw)
print(json.dumps({**{k:v for k,v in record.items() if k!="remainingRows"},
                  "nextRows": record["remainingRows"][:16]}, ensure_ascii=False))
