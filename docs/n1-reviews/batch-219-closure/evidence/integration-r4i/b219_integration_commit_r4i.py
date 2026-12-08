"""Sign the post-review merge of closed B219 R4 with newer public main (24f05e57, #80). Local only; not publication."""
import hashlib
import json
import os
import subprocess
from pathlib import Path

ROOT, F = Path.cwd(), Path(__file__).parent
SELECTION = "6c241ca3f26d8437ba0cc3a05ddf5d81383bc1c1"
R3I = "4705540a243de734e8d9d0314383179717321a09"
R4 = "f744f8514800e43615198a60ba6d4e2976a204ba"
PREVIOUS = "fb885c1ec36d13ae2655dcaf86e75862e503a9b5"
UPSTREAM = "24f05e57472fc56482fd29acbe3e1a83246a1d94"
KEY = "D4C9A275A218AF747B787AFA9D94B9D311BD26A7"
OWNER, EMAIL = "stop-cran", "stop-cran@list.ru"
TRAILER = "Co-authored-by: Copilot App <223556219+Copilot@users.noreply.github.com>"
MEMBERSHIP = "docs/n1-sources/batch-219-membership.json"
LEDGER = "docs/n1-sources/batch-219-progress.json"
REF = "refs/n1-public-candidates/b219-review-r4i"
STAT_ONLY = "kanji/朝.md"
sha = lambda raw: hashlib.sha256(raw).hexdigest()
git = lambda *args: subprocess.check_output(
    ["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false", "-c", "core.autocrlf=false", *args], cwd=ROOT)
text = lambda *args: git(*args).decode("utf-8").strip()
norm = lambda raw: raw.replace(b"\r\n", b"\n")
work = lambda name: ROOT.joinpath(*name.split("/")).read_bytes()
names = lambda *args: set(text(*args).splitlines()) - {""}
# Status uses the checkout's own core.autocrlf: forcing false reports LF blobs checked out as CRLF as modified.
status_rows = lambda: [r for r in subprocess.check_output(
    ["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false", "status", "--porcelain=v1", "--untracked-files=all", "-z"],
    cwd=ROOT).decode("utf-8").split("\0") if r]

assert text("rev-parse", "HEAD") == R4
assert text("rev-parse", "MERGE_HEAD") == text("rev-parse", "origin/main") == UPSTREAM
assert text("merge-base", R4, UPSTREAM) == PREVIOUS
assert text("rev-list", "--parents", "-1", R4).split() == [R4, R3I]
assert text("rev-list", "--parents", "-1", R3I).split()[2] == PREVIOUS
snap = json.loads((F / "b219-review-snapshot-r4.json").read_bytes())
assert snap["candidate"] == R4 and snap["base"] == PREVIOUS and len(snap["changedPaths"]) == 27
ours = set(snap["changedPaths"])
assert ours == names("diff", "--name-only", PREVIOUS, R4)
theirs = names("diff", "--name-only", PREVIOUS, UPSTREAM)
assert len(theirs) == 35 and ours & theirs == {"manifest.json"}
assert {MEMBERSHIP, LEDGER} <= ours
upstream_paths = theirs - {"manifest.json"}

# Re-rooted records: exact programmatic expectation from the reviewed R4 blobs.
m = json.loads(git("show", R4 + ":" + MEMBERSHIP))
assert m["baseCommit"] == PREVIOUS and m["selectionBase"] == SELECTION
m["baseCommit"] = UPSTREAM
want = {MEMBERSHIP: (json.dumps(m, ensure_ascii=False, indent=2) + "\n").encode()}
led = json.loads(git("show", R4 + ":" + LEDGER))
assert led["base"] == led["baseCommit"] == PREVIOUS and led["selectionBase"] == SELECTION
assert led["integration"]["upstream"] == PREVIOUS and led["integration"]["upstreamPullRequest"] == 79
assert "postReviewIntegration" not in led and "integratedSnapshot" not in led
for k in ("base", "baseCommit"):
    led[k] = UPSTREAM
want[LEDGER] = (json.dumps(led, ensure_ascii=False, indent=2) + "\n").encode()
for name, raw in want.items():
    assert work(name) == raw, name

preserved, upstream = {}, {}
for name in sorted(ours - {"manifest.json", MEMBERSHIP, LEDGER}):
    expected = git("show", R4 + ":" + name)
    assert git("show", ":" + name) == expected and norm(work(name)) == norm(expected), name
    preserved[name] = sha(expected)
for name in sorted(upstream_paths):
    expected = git("show", UPSTREAM + ":" + name)
    assert git("show", ":" + name) == expected and norm(work(name)) == norm(expected), name
    upstream[name] = sha(expected)
for name in ("docs/n1-sources/source-index.json", "docs/n1-sources/baseline-word-candidates.json"):
    assert git("show", SELECTION + ":" + name) == git("show", UPSTREAM + ":" + name) == norm(work(name)), name

manifest = work("manifest.json")
assert b"<<<<<<<" not in manifest
version = json.loads(manifest)["contentVersion"]
validate = (F / "b219-r4i-validate.txt").read_text("utf-8-sig").strip().splitlines()
assert validate[-1] == "0 error(s)", validate[-1]
audit = json.loads((F / "b219-r4i-audit.json").read_bytes())
assert audit["baseCommit"] == UPSTREAM and audit["manifestFresh"] and audit["contentVersion"] == version
assert audit["exactBaseRuntimePreservedOutsideRecordedChanges"]

rows = {r[3:]: r[:2] for r in status_rows()}
assert rows.pop(STAT_ONLY, " M") == " M"
assert not git("diff", "--name-only", "--", STAT_ONLY).strip()
assert text("hash-object", "--", STAT_ONLY) == text("rev-parse", ":" + STAT_ONLY)
added = names("diff", "--name-only", "--diff-filter=A", PREVIOUS, UPSTREAM)
assert rows == {"manifest.json": "UU", MEMBERSHIP: " M", LEDGER: " M",
                **{w: ("A " if w in added else "M ") for w in upstream_paths}}, rows
receipt = F / "b219-integration-r4i-local-commit.json"
assert not receipt.exists() and not text("for-each-ref", "--format=%(refname)", REF)

os.environ.update(GIT_AUTHOR_NAME=OWNER, GIT_AUTHOR_EMAIL=EMAIL, GIT_COMMITTER_NAME=OWNER, GIT_COMMITTER_EMAIL=EMAIL)
os.environ["GH_TOKEN"] = subprocess.check_output(["gh", "auth", "token", "--user", OWNER]).decode().strip()
assert subprocess.check_output(["gh", "api", "user", "--jq", ".login"]).decode().strip() == OWNER
keys = json.loads(subprocess.check_output(["gh", "api", "users/stop-cran/gpg_keys"]))
assert any(k["key_id"] == KEY[-16:] and k["can_sign"] and any(e["verified"] and e["email"] == EMAIL for e in k["emails"]) for k in keys)

git("add", "--", MEMBERSHIP, LEDGER, "manifest.json")
assert not git("diff", "--name-only", "--diff-filter=U").strip()
assert names("diff", "--cached", "--name-only", R4) == upstream_paths | {"manifest.json", MEMBERSHIP, LEDGER}
assert names("diff", "--cached", "--name-only", UPSTREAM) == ours
git("diff", "--cached", "--check", "--", MEMBERSHIP, LEDGER, "manifest.json")
git("-c", "gc.auto=0", "-c", "user.signingkey=" + KEY, "commit", "--quiet", "-S",
    "-m", "Integrate newer main into closed N1 B219 review candidate",
    "-m", "Preserve all 24 reviewed B219 R4 runtime and evidence blobs and the 34 upstream listening voice-recast paths from #80 exactly. Re-root membership and ledger at 24f05e57 while retaining selectionBase 6c241ca3 and the #79 integration record; regenerate the combined manifest. Local post-review integration, not publication.",
    "-m", TRAILER)
head = text("rev-parse", "HEAD")
assert text("rev-list", "--parents", "-1", head).split() == [head, R4, UPSTREAM]
s = text("show", "-s", "--format=%G?%x00%GF%x00%an%x00%ae%x00%cn%x00%ce", head).split("\0")
assert s == ["G", KEY, OWNER, EMAIL, OWNER, EMAIL], s
assert text("log", "-1", "--format=%B", head).endswith(TRAILER)
git("verify-commit", head)
assert git("show", head + ":manifest.json") == manifest
for name, raw in want.items():
    assert git("show", head + ":" + name) == raw
left = status_rows()
assert all(r == " M " + STAT_ONLY for r in left), left
git("update-ref", "--create-reflog", REF, head, "0" * 40)
tree = text("rev-parse", head + "^{tree}")
record = {
    "snapshot": head, "tree": tree, "parents": [R4, UPSTREAM], "reviewedCandidate": R4,
    "baseCommit": UPSTREAM, "previousBase": PREVIOUS, "selectionBase": SELECTION, "upstreamPullRequest": 80, "ref": REF,
    "contentVersion": version, "manifestSha256": sha(manifest),
    "manifestEntries": sum(len(v) for v in json.loads(manifest).values() if isinstance(v, (list, dict))),
    "reviewedContentVersion": snap["contentVersion"], "reviewedManifestSha256": snap["manifestSha256"],
    "rerootedRecords": {k: sha(v) for k, v in want.items()},
    "preservedReviewedBlobs": preserved, "preservedUpstreamBlobs": upstream,
    "limits": "Local signed post-review integration after canonical validation, N1 audit and manifest regeneration. B219 review, native and render receipts stay bound to f744f851; integrated gates and public delivery remain pending.",
    "runtimePublished": False, "pushed": False,
}
receipt.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({k: record[k] for k in ("snapshot", "tree", "contentVersion", "manifestSha256", "manifestEntries")}
                 | {"reviewedBlobs": len(preserved), "upstreamBlobs": len(upstream)}, ensure_ascii=False))
