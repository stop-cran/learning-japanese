"""Checkpoint the reviewed B204 tree merged with accepted upstream45566204."""
import hashlib
import json
import os
import subprocess
from pathlib import Path

ROOT, F = Path.cwd(), Path(__file__).parent
SELECTION = "46ef1be9ba5f64e828dbd90c276537193a7894f1"
REVIEWED = "0633ae36089d0a86b6a6ca195966d195c9daff58"
UPSTREAM = "455662043a617ef047ef35e0768751acd1770fbe"
KEY = "D4C9A275A218AF747B787AFA9D94B9D311BD26A7"
MEMBERSHIP = "docs/n1-sources/batch-204-membership.json"
LEDGER = "docs/n1-sources/batch-204-progress.json"
sha = lambda raw: hashlib.sha256(raw).hexdigest()
git = lambda *args: subprocess.check_output(
    ["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false",
     "-c", "core.autocrlf=false", *args], cwd=ROOT)
text = lambda *args: git(*args).decode("utf-8").strip()
assert text("rev-parse", "HEAD") == REVIEWED
assert text("rev-parse", "MERGE_HEAD") == text("rev-parse", "origin/main") == UPSTREAM
acceptance = json.loads((F / "b204-acceptance.json").read_bytes())
assert acceptance["snapshot"] == REVIEWED and not acceptance["actionableOpenFindings"]
assert acceptance["reviewsAccepted"] == ["correctness", "consistency", "comprehensibility"]
ours = text("diff", "--name-only", SELECTION, REVIEWED, "--",
            "kanji", "words", "articles", "strokes").splitlines()
theirs = text("diff", "--name-only", SELECTION, UPSTREAM).splitlines()
assert len(ours) == 24 and len(theirs) == 6 and "manifest.json" in theirs
assert not set(ours) & set(theirs)
preserved = {}
for name in ours:
    expected = git("show", REVIEWED + ":" + name)
    assert git("show", ":" + name) == expected
    assert ROOT.joinpath(*name.split("/")).read_bytes().replace(b"\r\n", b"\n") == expected.replace(b"\r\n", b"\n"), name
    preserved[name] = sha(expected)
upstream = {}
for name in set(theirs) - {"manifest.json"}:
    expected = git("show", UPSTREAM + ":" + name)
    assert git("show", ":" + name) == expected
    assert ROOT.joinpath(*name.split("/")).read_bytes().replace(b"\r\n", b"\n") == expected.replace(b"\r\n", b"\n"), name
    upstream[name] = sha(expected)
for name in ("docs/n1-sources/source-index.json", "docs/n1-sources/baseline-word-candidates.json"):
    assert git("show", SELECTION + ":" + name) == git("show", UPSTREAM + ":" + name)
    assert ROOT.joinpath(*name.split("/")).read_bytes().replace(b"\r\n", b"\n") == git("show", UPSTREAM + ":" + name).replace(b"\r\n", b"\n"), name
for name in (MEMBERSHIP, LEDGER):
    value = json.loads(ROOT.joinpath(*name.split("/")).read_bytes())
    assert value["baseCommit"] == UPSTREAM and value["selectionBase"] == SELECTION
manifest = (ROOT / "manifest.json").read_bytes()
assert json.loads(manifest)["contentVersion"] == "24866b2b421921ee"
status = [r for r in git("status", "--porcelain=v1", "--untracked-files=all", "-z").decode("utf-8").split("\0") if r]
assert all(r[:2] in {"M ", " M", "UU"} for r in status), status
assert {r[3:] for r in status} == set(theirs) | {MEMBERSHIP, LEDGER}
assert (F / "b204-integration-validate.txt").read_text("utf-8-sig").strip() == "0 error(s)"
receipt = F / "b204-integration-local-commit.json"
assert not receipt.exists()
git("add", "--", MEMBERSHIP, LEDGER, "manifest.json")
assert not git("diff", "--name-only", "--diff-filter=U").strip()
assert not git("diff", "--name-only").strip()
git("diff", "--cached", "--check", "--", MEMBERSHIP, LEDGER, "manifest.json")
os.environ.update(GIT_AUTHOR_NAME="stop-cran", GIT_AUTHOR_EMAIL="stop-cran@list.ru",
                  GIT_COMMITTER_NAME="stop-cran", GIT_COMMITTER_EMAIL="stop-cran@list.ru")
git("-c", "gc.auto=0", "-c", "user.signingkey=" + KEY, "commit", "--quiet", "-S",
    "-m", "Integrate accepted main into reviewed N1 B204 candidate",
    "-m", "Preserve all24 reviewed B204 runtime blobs and upstream typing-alternative changes. Re-root membership and ledger at45566204 while retaining selectionBase46ef1be9; regenerate the combined manifest. This is a local recovery checkpoint, not publication; integrated validation and delivery gates follow.",
    "-m", "Co-authored-by: Copilot App <223556219+Copilot@users.noreply.github.com>")
head = text("rev-parse", "HEAD")
assert text("rev-parse", "HEAD^1") == REVIEWED and text("rev-parse", "HEAD^2") == UPSTREAM
assert text("show", "-s", "--format=%G? %GK %an %ae %cn %ce", head) == (
    "G " + KEY[-16:] + " stop-cran stop-cran@list.ru stop-cran stop-cran@list.ru")
git("verify-commit", head)
assert not git("status", "--porcelain").strip()
assert git("show", head + ":manifest.json") == manifest
record = {
    "snapshot": head, "reviewedSnapshot": REVIEWED, "baseCommit": UPSTREAM,
    "selectionBase": SELECTION, "contentVersion": "24866b2b421921ee",
    "manifestSha256": sha(manifest), "preservedReviewedBlobs": preserved,
    "preservedUpstreamBlobs": upstream,
    "limits": "Local signed integration checkpoint after canonical validation and manifest regeneration. Review, native and render records retain their original snapshots; fresh integrated gates and public delivery remain pending.",
    "runtimePublished": False,
}
receipt.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"snapshot": head, "reviewedBlobs": len(preserved),
                  "upstreamBlobs": len(upstream), "contentVersion": record["contentVersion"],
                  "localSignature": "G", "runtimePublished": False}))
