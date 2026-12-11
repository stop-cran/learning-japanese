"""Post-review merge (r3i) of the reviewed B231 r2i with newer public main (pinned at prep time). Local only; not publication.
Main moved during the r2i delta rechecks through owner commits: 8f7aa962 adds a comparison paragraph to words/交差点.md and a
hand-off rule to .github/copilot-instructions.md; 6df1a770 adds an その次 example to words/次.md but left manifest.json stale
(its CI run 48837251944 failed at the manifest check, and the N1 audit failed on that base manifest), so the writer pushed the
manifest-only fix d29ebdae (CI 48840049861 green) before this merge. kanji/ and strokes/
must equal r2i; words/ may differ only by those upstream insert-only, same-front-matter edits. Adapted from the batch-228 r5i
post-review integration.
prep: pin origin/main (MERGE_HEAD), re-root membership/ledger baseCommit at the pin, regenerate manifest, validate, audit.
commit: sign the merge [R3i, pin], write the local receipt, r5i snapshot and ref.
Follows b219_integration_commit_r4i.py: the r3i integration record stays; only base/baseCommit move. Closure adds
postReviewIntegration."""
import hashlib
import json
import os
import re
import difflib
import subprocess
import sys
from pathlib import Path

ROOT, F = Path.cwd(), Path(__file__).parent
mode, = sys.argv[1:]
assert mode in ("prep", "commit")

B = "5dd3e27a65232480015adc692f52b93034dba951"
R3 = "2278bfc7d1b0285c62c286a6613aa7207fbf7b00"
R3I = "66dbf38032243b78a957c48139b55d7a954eae13"
PREVIOUS = "2f706df9821c0d293aa6eecc10d025319b9eca71"
KEY = "D4C9A275A218AF747B787AFA9D94B9D311BD26A7"
OWNER, EMAIL = "stop-cran", "stop-cran@list.ru"
TRAILER = "Co-authored-by: Copilot App <223556219+Copilot@users.noreply.github.com>"
MEMBERSHIP = "docs/n1-sources/batch-231-membership.json"
LEDGER = "docs/n1-sources/batch-231-progress.json"
REF = "refs/n1-public-candidates/b231-review-r3i"
PIN = F / "b231-r3i-upstream-pin.json"
sha = lambda raw: hashlib.sha256(raw).hexdigest()
git = lambda *args: subprocess.check_output(
    ["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false", "-c", "core.autocrlf=false", *args], cwd=ROOT)
text = lambda *args: git(*args).decode("utf-8").strip()
norm = lambda raw: raw.replace(b"\r\n", b"\n")
work = lambda name: ROOT.joinpath(*name.split("/")).read_bytes()
names = lambda *args: set(text(*args).splitlines()) - {""}
dump = lambda obj: (json.dumps(obj, ensure_ascii=False, indent=2) + "\n").encode()
# Status uses the checkout's own core.autocrlf: forcing false reports LF blobs checked out as CRLF as modified.
status_rows = lambda: [r for r in subprocess.check_output(
    ["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false", "status", "--porcelain=v1", "--untracked-files=all", "-z"],
    cwd=ROOT).decode("utf-8").split("\0") if r]

snap = json.loads((F / "b231-review-snapshot-r2i.json").read_bytes())
assert snap["candidate"] == R3I and snap["base"] == PREVIOUS and snap["reviewed"] == R3 and snap["round"] == "r2i"
assert snap["selectionBase"] == B and not snap["publiclyPushed"]
assert json.loads((F / "b231-writer-adjudication-final.json").read_bytes())["snapshot"] == R3I
assert text("rev-parse", "HEAD") == R3I
assert text("rev-list", "--parents", "-1", R3I).split() == [R3I, R3, PREVIOUS]

if mode == "prep":
    assert not PIN.exists()
    UP = text("rev-parse", "MERGE_HEAD")
    assert UP == text("rev-parse", "origin/main")
else:
    pin = json.loads(PIN.read_bytes())
    UP = pin["upstream"]
    assert text("rev-parse", "MERGE_HEAD") == UP
UP_COMMITS = text("rev-list", "--reverse", PREVIOUS + ".." + UP).split()
assert text("rev-list", "--reverse", "--first-parent", PREVIOUS + ".." + UP).split() == UP_COMMITS
assert text("rev-list", "--parents", "-1", UP_COMMITS[0]).split() == [UP_COMMITS[0], PREVIOUS]
assert text("merge-base", R3I, UP) == PREVIOUS
for c in UP_COMMITS:
    s = text("show", "-s", "--format=%G?%x00%ae%x00%ce", c).split("\0")
    assert s == ["G", EMAIL, EMAIL], (c, s)
issues = []
for c in UP_COMMITS:
    for n in re.findall(r"#(\d+)", text("log", "-1", "--format=%B", c)):
        if int(n) not in issues:
            issues.append(int(n))
UP_ISSUES = issues
ours = set(snap["changedPaths"])
assert ours == names("diff", "--name-only", PREVIOUS, R3I)
UP_PATHS = names("diff", "--name-only", PREVIOUS, UP)
assert ours & UP_PATHS == {"manifest.json"}
assert {MEMBERSHIP, LEDGER} <= ours
upstream_paths = UP_PATHS - {"manifest.json"}
assert not any(p.split("/", 1)[0] in ("kanji", "strokes") for p in upstream_paths), upstream_paths
UP_WORDS = sorted(p for p in upstream_paths if p.startswith("words/"))
assert UP_WORDS and not set(UP_WORDS) & ours


def front(raw):
    t = norm(raw).decode("utf-8")
    assert t.startswith("---\n")
    return t[:t.index("\n---\n", 4)]


for p in UP_WORDS:
    old, new = git("show", PREVIOUS + ":" + p), git("show", UP + ":" + p)
    assert git("show", R3I + ":" + p) == old and front(old) == front(new), p
    ops = difflib.SequenceMatcher(None, norm(old).split(b"\n"), norm(new).split(b"\n"), autojunk=False).get_opcodes()
    assert {o[0] for o in ops} == {"equal", "insert"}, (p, ops)


def rerooted():
    m = json.loads(git("show", R3I + ":" + MEMBERSHIP))
    assert m["baseCommit"] == PREVIOUS and m["selectionBase"] == B
    m["baseCommit"] = UP
    led = json.loads(git("show", R3I + ":" + LEDGER))
    assert led["base"] == led["baseCommit"] == PREVIOUS and led["selectionBase"] == B
    assert led["integration"]["upstream"] == PREVIOUS and led["integration"]["preMergeHead"] == R3 and led["integration"]["merged"] is True
    assert "postReviewIntegration" not in led and "integratedSnapshot" not in led
    for k in ("base", "baseCommit"):
        led[k] = UP
    return {MEMBERSHIP: dump(m), LEDGER: dump(led)}


py = [sys.executable, "-X", "utf8", "-B"]
if mode == "prep":
    for name in (MEMBERSHIP, LEDGER):
        raw = git("show", R3I + ":" + name)
        assert dump(json.loads(raw)) == raw
    for name, raw in rerooted().items():
        ROOT.joinpath(*name.split("/")).write_bytes(raw)
    subprocess.check_call(py + ["tools/build_manifest.py"], cwd=ROOT)
    v = subprocess.run(py + ["tools/validate.py"], cwd=ROOT, capture_output=True)
    with (F / "b231-r3i-validate.txt").open("xb") as h:
        h.write(v.stdout)
    tail = v.stdout.decode("utf-8-sig").strip().splitlines()[-1]
    assert v.returncode == 0 and tail == "0 error(s)", (v.returncode, tail)
    a = subprocess.run(py + ["tools/audit_n1_batch.py", "--batch", "231"], cwd=ROOT, capture_output=True)
    with (F / "b231-r3i-audit.json").open("xb") as h:
        h.write(a.stdout)
    with (F / "b231-r3i-audit.err").open("xb") as h:
        h.write(a.stderr)
    assert a.returncode == 0, a.stderr.decode("utf-8", "replace")
    audit = json.loads(a.stdout)
    version = json.loads(work("manifest.json"))["contentVersion"]
    assert audit["baseCommit"] == UP and audit["manifestFresh"] and audit["contentVersion"] == version
    assert audit["exactBaseRuntimePreservedOutsideRecordedChanges"]
    with PIN.open("xb") as h:
        h.write(dump({"upstream": UP, "upstreamCommits": UP_COMMITS, "upstreamIssues": UP_ISSUES, "upstreamWords": UP_WORDS,
                      "upstreamPaths": sorted(UP_PATHS), "reviewed": R3I, "previousBase": PREVIOUS, "selectionBase": B}))
    print(json.dumps({"upstream": UP, "commits": len(UP_COMMITS), "issues": UP_ISSUES, "validate": tail,
                      "contentVersion": version}, ensure_ascii=False, indent=2))
    sys.exit(0)

assert pin["upstreamCommits"] == UP_COMMITS and pin["upstreamIssues"] == UP_ISSUES and pin["upstreamWords"] == UP_WORDS
assert pin["upstreamPaths"] == sorted(UP_PATHS) and pin["reviewed"] == R3I and pin["previousBase"] == PREVIOUS
want = rerooted()
for name, raw in want.items():
    assert work(name) == raw, name
preserved, upstream = {}, {}
for name in sorted(ours - {"manifest.json", MEMBERSHIP, LEDGER}):
    expected = git("show", R3I + ":" + name)
    assert git("show", ":" + name) == expected and norm(work(name)) == norm(expected), name
    preserved[name] = sha(expected)
for name in sorted(upstream_paths):
    expected = git("show", UP + ":" + name)
    assert git("show", ":" + name) == expected and norm(work(name)) == norm(expected), name
    upstream[name] = sha(expected)
for name in ("docs/n1-sources/source-index.json", "docs/n1-sources/baseline-word-candidates.json"):
    assert git("show", B + ":" + name) == git("show", UP + ":" + name) == norm(work(name)), name
manifest = work("manifest.json")
assert b"<<<<<<<" not in manifest
version = json.loads(manifest)["contentVersion"]
validate = (F / "b231-r3i-validate.txt").read_text("utf-8-sig").strip().splitlines()
assert validate[-1] == "0 error(s)", validate[-1]
audit = json.loads((F / "b231-r3i-audit.json").read_bytes())
assert audit["baseCommit"] == UP and audit["manifestFresh"] and audit["contentVersion"] == version
assert audit["exactBaseRuntimePreservedOutsideRecordedChanges"]
rows = {r[3:]: r[:2] for r in status_rows()}
added = names("diff", "--name-only", "--diff-filter=A", PREVIOUS, UP)
assert rows.pop("manifest.json") in ("UU", "M ", "MM"), rows
assert rows == {MEMBERSHIP: " M", LEDGER: " M", **{w: ("A " if w in added else "M ") for w in upstream_paths}}, rows
receipt = F / "b231-integration-r3i-local-commit.json"
snapfile = F / "b231-review-snapshot-r3i.json"
assert not receipt.exists() and not snapfile.exists() and not text("for-each-ref", "--format=%(refname)", REF)

os.environ.update(GIT_AUTHOR_NAME=OWNER, GIT_AUTHOR_EMAIL=EMAIL, GIT_COMMITTER_NAME=OWNER, GIT_COMMITTER_EMAIL=EMAIL)
os.environ["GH_TOKEN"] = subprocess.check_output(["gh", "auth", "token", "--user", OWNER]).decode().strip()
assert subprocess.check_output(["gh", "api", "user", "--jq", ".login"]).decode().strip() == OWNER
keys = json.loads(subprocess.check_output(["gh", "api", "users/stop-cran/gpg_keys"]))
assert any(k["key_id"] == KEY[-16:] and k["can_sign"] and any(e["verified"] and e["email"] == EMAIL for e in k["emails"]) for k in keys)

git("add", "--", MEMBERSHIP, LEDGER, "manifest.json")
assert not git("diff", "--name-only", "--diff-filter=U").strip()
assert names("diff", "--cached", "--name-only", R3I) == upstream_paths | {"manifest.json", MEMBERSHIP, LEDGER}
assert names("diff", "--cached", "--name-only", UP) == ours
git("diff", "--cached", "--check", "--", MEMBERSHIP, LEDGER, "manifest.json")
git("-c", "gc.auto=0", "-c", "user.signingkey=" + KEY, "commit", "--quiet", "-S",
    "-m", "Integrate newer main into closed N1 B231 review candidate",
    "-m", f"Preserve all {len(preserved)} reviewed B231 r2i runtime and evidence blobs and the {len(upstream)} upstream paths from "
          f"{UP_COMMITS[0][:8]}..{UP[:8]} ({', '.join('#%d' % i for i in UP_ISSUES) or 'pushed directly; no issue'}) exactly. Re-root membership and ledger at "
          f"{UP[:8]} while retaining selectionBase {B[:8]} and the r2i integration record; regenerate the combined manifest. "
          "Local post-review integration, not publication.",
    "-m", TRAILER)
head = text("rev-parse", "HEAD")
assert text("rev-list", "--parents", "-1", head).split() == [head, R3I, UP]
s = text("show", "-s", "--format=%G?%x00%GF%x00%an%x00%ae%x00%cn%x00%ce", head).split("\0")
assert s == ["G", KEY, OWNER, EMAIL, OWNER, EMAIL], s
assert text("log", "-1", "--format=%B", head).endswith(TRAILER)
git("verify-commit", head)
assert git("show", head + ":manifest.json") == manifest
for name, raw in want.items():
    assert git("show", head + ":" + name) == raw
assert not status_rows(), status_rows()
trees = {}
for k in ("kanji", "strokes"):
    t = text("rev-parse", head + ":" + k)
    assert t == text("rev-parse", R3I + ":" + k), k
    trees[k] = t
assert sorted(names("diff", "--name-only", R3I, head, "--", "kanji", "words", "strokes")) == UP_WORDS
reviewed_runtime = {}
for name in sorted(p for p in ours if p.split("/", 1)[0] in ("kanji", "words", "strokes")):
    reviewed_runtime[name] = text("rev-parse", head + ":" + name)
    assert reviewed_runtime[name] == text("rev-parse", R3I + ":" + name), name
upstream_runtime = {}
for name in UP_WORDS:
    upstream_runtime[name] = text("rev-parse", head + ":" + name)
    assert upstream_runtime[name] == text("rev-parse", UP + ":" + name), name
git("update-ref", "--create-reflog", REF, head, "0" * 40)
tree = text("rev-parse", head + "^{tree}")
record = {
    "snapshot": head, "tree": tree, "parents": [R3I, UP], "reviewedCandidate": R3I,
    "baseCommit": UP, "previousBase": PREVIOUS, "selectionBase": B, "upstreamIssues": UP_ISSUES,
    "upstreamCommits": UP_COMMITS, "upstreamPushedDirectly": True, "ref": REF,
    "contentVersion": version, "manifestSha256": sha(manifest),
    "manifestEntries": sum(len(v) for v in json.loads(manifest).values() if isinstance(v, (list, dict))),
    "reviewedContentVersion": snap["contentVersion"], "reviewedManifestSha256": snap["manifestSha256"],
    "rerootedRecords": {k: sha(v) for k, v in want.items()},
    "preservedReviewedBlobs": preserved, "preservedUpstreamBlobs": upstream,
    "reviewedRuntimeTreesIdentical": trees, "reviewedRuntimeBlobsIdentical": reviewed_runtime,
    "upstreamRuntimeWords": upstream_runtime,
    "limits": "Local signed post-review integration after canonical validation, N1 audit and manifest regeneration. kanji/ and "
              "strokes/ equal the reviewed 66dbf380 trees and every B231 runtime path keeps its reviewed blob; words/ differs "
              "only by the upstream insert-only edits " + ", ".join(UP_WORDS) + ", outside B231's paths. "
              "B231 review, native and render receipts stay bound to 66dbf380; integrated gates and public delivery remain pending.",
    "upstreamManifestStale": sorted(p for p in UP_WORDS if json.loads(git("show", UP + ":manifest.json"))["files"].get(p) != upstream[p]),
    "runtimePublished": False, "pushed": False,
}
receipt.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
changed = sorted(names("diff", "--name-only", UP, head))
assert set(changed) == ours, set(changed) ^ ours
snapshot = {
    "candidate": head, "base": UP, "reviewed": R3I, "selectionBase": B, "tree": tree, "privateLocal": head,
    "round": "r3i", "priorCandidate": R3I, "previousBase": PREVIOUS, "manifestSha256": sha(manifest), "contentVersion": version,
    "upstreamIssues": UP_ISSUES, "upstreamCommits": UP_COMMITS, "changedPaths": changed, "publiclyPushed": False,
    "postReview": True, "reviewedRuntimeTreesIdentical": trees, "reviewedRuntimeBlobsIdentical": reviewed_runtime,
    "upstreamRuntimeWords": upstream_runtime, "upstreamPullRequests": [],
}
snapfile.write_text(json.dumps(snapshot, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({k: record[k] for k in ("snapshot", "tree", "contentVersion", "manifestSha256", "manifestEntries")}
                 | {"reviewedBlobs": len(preserved), "upstreamBlobs": len(upstream), "changedPaths": len(changed)},
                 ensure_ascii=False))
