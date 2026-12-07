"""Post the accepted checkpoint once; recover uncertain attempts by reading only."""
import hashlib
import json
import os
import subprocess
from datetime import datetime, timedelta, timezone
from pathlib import Path

F = Path(__file__).parent
REPO = "stop-cran/learning-japanese"
sha = lambda b: hashlib.sha256(b).hexdigest()
load = lambda p: json.loads(p.read_bytes())
dump = lambda v: json.dumps(v, ensure_ascii=False, indent=2) + "\n"


def gh(*args):
    return subprocess.check_output(["gh", *args]).decode("utf-8").strip()


os.environ["GH_TOKEN"] = gh("auth", "token", "--user", "stop-cran")
assert gh("api", "user", "--jq", ".login") == "stop-cran"
draft = (F / "b210-issue-comment.md").read_bytes()
approved = load(F / "b210-checkpoint-review-acceptance.json")
assert approved["approved"] is True and approved["draftSha256"] == sha(draft)
assert {r["facet"] for r in approved["reviews"]} == {"consistency", "comprehensibility"}
assert len(approved["reviews"]) == 2 and not approved["openFindings"]
for row in approved["reviews"]:
    assert sha((F / row["receipt"]).read_bytes()) == row["receiptSha256"]
    receipt = load(F / row["receipt"])
    assert receipt["snapshot"] == approved["snapshot"]
    assert receipt["sourceSha256"]["sources/01-draft.md"] == row["reviewedDraftSha256"]
    assert receipt["maxCallsPerResponse"] <= 1 and not receipt["overlappingCalls"]
    assert not receipt["commonMissing"]
    assert row["disposition"] == "accepted"
    if row["reviewedDraftSha256"] != sha(draft):
        correction = load(F / row["correction"])
        assert sha((F / row["correction"]).read_bytes()) == row["correctionSha256"]
        assert correction["originalDraftSha256"] == row["reviewedDraftSha256"]
        assert correction["revisedDraftSha256"] == sha(draft)
        assert correction["disposition"] == "resolved" and correction["otherBytesUnchanged"] is True
assert not subprocess.check_output(["git", "status", "--porcelain"]).strip()
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == approved["snapshot"]
issue = json.loads(gh("api", f"repos/{REPO}/issues/60"))
assert issue["state"] == "open" and issue["number"] == 60
out = F / "b210-issue-receipt.json"
attempt_file = F / "b210-issue-post-attempt.json"
if out.exists():
    prior = load(out)
    assert prior["bodySha256"] == sha(draft)
    result = json.loads(gh("api", f"repos/{REPO}/issues/comments/{prior['id']}"))
elif attempt_file.exists():
    attempt = load(attempt_file)
    assert attempt["bodySha256"] == sha(draft)
    since = (datetime.fromisoformat(attempt["startedAt"]) - timedelta(seconds=5)).isoformat()
    pages = json.loads(gh("api", "--method", "GET", f"repos/{REPO}/issues/60/comments",
                         "-f", "since=" + since, "-F", "per_page=100",
                         "--paginate", "--slurp"))
    matches = [r for page in pages for r in page
               if r["user"]["login"] == "stop-cran" and sha(r["body"].encode("utf-8")) == sha(draft)]
    assert len(matches) == 1, (
        "Uncertain prior attempt; do not repeat POST. Inspect the saved request and GitHub before deciding.", len(matches))
    result, = matches
else:
    last_page = max(1, (issue["comments"] + 99) // 100)
    recent = []
    for page in range(max(1, last_page - 1), last_page + 1):
        recent.extend(json.loads(gh("api", f"repos/{REPO}/issues/60/comments?per_page=100&page={page}")))
    candidates = [r for r in recent if r["user"]["login"] == "stop-cran"
                  and r["body"].startswith("### B210 published:")]
    assert len(candidates) <= 1, "Multiple existing B210 checkpoints; inspect rather than posting."
    if candidates:
        result, = candidates
        assert sha(result["body"].encode("utf-8")) == sha(draft), "Existing B210 checkpoint differs; do not duplicate."
    else:
        payload = F / "b210-issue-comment-request.json"
        assert not payload.exists()
        payload.write_text(dump({"body": draft.decode("utf-8")}), "utf-8", newline="\n")
        attempt = {
            "startedAt": datetime.now(timezone.utc).isoformat(),
            "bodySha256": sha(draft), "requestSha256": sha(payload.read_bytes()),
            "snapshot": approved["snapshot"], "status": "attempt-started; outcome not yet confirmed",
        }
        with attempt_file.open("x", encoding="utf-8", newline="\n") as handle:
            handle.write(dump(attempt))
        response = gh("api", "--method", "POST", f"repos/{REPO}/issues/60/comments", "--input", str(payload))
        (F / "b210-issue-post-response.json").write_text(response + "\n", "utf-8", newline="\n")
        result = json.loads(response)
assert result["user"]["login"] == "stop-cran"
assert sha(result["body"].encode("utf-8")) == sha(draft)
confirmed = json.loads(gh("api", f"repos/{REPO}/issues/comments/{result['id']}"))
assert confirmed["id"] == result["id"] and confirmed["user"]["login"] == "stop-cran"
assert sha(confirmed["body"].encode("utf-8")) == sha(draft)
receipt = {
    "id": confirmed["id"], "url": confirmed["html_url"], "author": "stop-cran",
    "createdAt": confirmed["created_at"], "bodySha256": sha(draft),
    "contentCommit": approved["contentCommit"], "receiptCommit": approved["snapshot"],
    "reviewAcceptanceSha256": sha((F / "b210-checkpoint-review-acceptance.json").read_bytes()),
    "readBackConfirmed": True,
}
if out.exists():
    assert load(out) == receipt
else:
    out.write_text(dump(receipt), "utf-8", newline="\n")
print(json.dumps(receipt))
