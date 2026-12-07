"""Capture governing historical policy evidence for post-initial reconciliation."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import os
import subprocess

F, ROOT = Path(__file__).parent, Path.cwd()
SHA = "bb68643ca658ebbc8b895b06778a4246c76bdfed"
sha = lambda raw: hashlib.sha256(raw).hexdigest()
OUT = F / "b210-policy-evidence-v1"
assert not OUT.exists()
env = dict(os.environ)
env["GH_TOKEN"] = subprocess.check_output(
    ["gh", "auth", "token", "--user", "stop-cran"], text=True).strip()
assert subprocess.check_output(["gh", "api", "user", "--jq", ".login"], env=env, text=True).strip() == "stop-cran"
comments = {}
for identity in (6971336084, 7058679348, 7112026459):
    raw = subprocess.check_output(
        ["gh", "api", f"repos/stop-cran/learning-japanese/issues/comments/{identity}"], env=env)
    record = json.loads(raw)
    assert record["id"] == identity and record["user"]["login"] == "stop-cran"
    comments[str(identity)] = {
        "id": identity, "url": record["html_url"], "author": record["user"]["login"],
        "createdAt": record["created_at"], "updatedAt": record["updated_at"],
        "body": record["body"], "bodyUtf8Sha256": sha(record["body"].encode()),
    }
name = "docs/n1-authoring-notes.md"
raw = subprocess.check_output(["git", "show", SHA + ":" + name], cwd=ROOT)
lines = raw.decode("utf-8").splitlines()
start = lines.index("## Batch 159: published")
passage = "\n".join(lines[start:start + 18]) + "\n"
assert "kana-headed support article" in passage
OUT.mkdir()
for identity, record in comments.items():
    (OUT / f"comment-{identity}.json").write_text(
        json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
(OUT / "b159-contract-excerpt.txt").write_text(
    f"Snapshot {SHA}; {name}:{start + 1}-{start + 18}\n" + passage,
    "utf-8", newline="\n")
(OUT / "provenance.json").write_text(json.dumps({
    "snapshot": SHA, "sourceFile": name, "sourceGitBlobSha256": sha(raw),
    "retrievedAt": datetime.now(timezone.utc).isoformat(),
    "excerptLines": [start + 1, start + 18],
    "boundary": "Historical selection/support policy and an existing documented alternate-spelling mechanism. This capture supplies no author row justification, peer finding, policy waiver or acceptance verdict. The full B136 comment's earlier cohort and counts are historical, not B210 delivery.",
    "tagChronology": "B159's treatment of news2/spec2 is historical. The later owner comment 7112026459 and the current N1 contract add news2/spec2 to the qualifying tags; do not reuse B159's old four-tag list.",
    "intendedUse": "Post-initial reconciliation; not silently inserted into the already-frozen blind packets.",
}, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"comments": list(comments), "excerpt": [start + 1, start + 18],
                  "snapshot": SHA, "publication": False}))
