"""Post-review merge (r6i) of the confirmed B234 r6 candidate with newer public main (pinned at prep time). Local only;
not publication. B234 was selected, drafted and reviewed (r4 full, r5 delta, r6 confirmation) on 16a73938. After the
confirmation rechecks, main moved through three signed owner commits pushed directly without a pull request: 01a96ea5 and
250f9d01 add writing-system links to word cards and articles, and merge c444fdca joins them with 16a73938 (CI 48936083855
green). kanji/ and strokes/ must equal r6; upstream words/ and articles/ edits must keep their front matter (body-only link
pointers) and stay outside B234's paths. Adapted from the batch-231 r3i post-review integration; unlike B231, B234 had no
earlier merge, so its draft-time placeholder integration record (merged false) becomes the merged record here.
prep: pin origin/main (MERGE_HEAD), re-root membership/ledger baseCommit at the pin, regenerate manifest, validate, audit.
commit: sign the merge [R6, pin], write the local receipt, r6i snapshot and ref."""
import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT, F = Path.cwd(), Path(__file__).parent
mode, = sys.argv[1:]
assert mode in ("prep", "commit")

B = "16a739383572541779839c503c0ba6d8b900635e"
R4 = "59230ef08293e50b4af071d2c73f55407a789032"
R6 = "3f8ddf7c99403dbcdf172a81267c5ffe1ead3f5e"
KEY = "D4C9A275A218AF747B787AFA9D94B9D311BD26A7"
OWNER, EMAIL = "stop-cran", "stop-cran@list.ru"
TRAILER = "Co-authored-by: Copilot App <223556219+Copilot@users.noreply.github.com>"
MEMBERSHIP = "docs/n1-sources/batch-234-membership.json"
LEDGER = "docs/n1-sources/batch-234-progress.json"
REF = "refs/n1-public-candidates/b234-review-r6i"
PIN = F / "b234-r6i-upstream-pin.json"
INTEGRATION_KEYS = ["merged", "upstream", "previousBase", "preMergeHead", "originalReviewedCandidate", "upstreamIssues",
                    "upstreamCommits", "upstreamPaths", "upstreamPushedDirectly", "upstreamPullRequests", "intent"]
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

snap = json.loads((F / "b234-review-snapshot-r6.json").read_bytes())
assert snap["candidate"] == R6 and snap["base"] == B and snap["round"] == "r6" and not snap["publiclyPushed"]
assert json.loads((F / "b234-review-snapshot-r4.json").read_bytes())["candidate"] == R4
assert json.loads((F / "b234-writer-adjudication-final.json").read_bytes())["snapshot"] == R6
assert text("rev-parse", "HEAD") == R6
assert text("rev-list", "--parents", "-1", R6).split() == [R6, B]

if mode == "prep":
    assert not PIN.exists()
    UP = text("rev-parse", "MERGE_HEAD")
    assert UP == text("rev-parse", "origin/main")
else:
    pin = json.loads(PIN.read_bytes())
    UP = pin["upstream"]
    assert text("rev-parse", "MERGE_HEAD") == UP
UP_COMMITS = text("rev-list", "--reverse", B + ".." + UP).split()
assert subprocess.run(["git", "merge-base", "--is-ancestor", B, UP], cwd=ROOT).returncode == 0
assert B not in UP_COMMITS and UP_COMMITS[-1] == UP
assert text("merge-base", R6, UP) == B
for c in UP_COMMITS:
    s = text("show", "-s", "--format=%G?%x00%ae%x00%ce", c).split("\0")
    assert s == ["G", EMAIL, EMAIL], (c, s)
issues = []
for c in UP_COMMITS:
    for n in re.findall(r"(?<![\w/.-])#(\d+)", text("log", "-1", "--format=%B", c)):
        if int(n) not in issues:
            issues.append(int(n))
UP_ISSUES = issues
ours = set(snap["changedPaths"])
assert ours == names("diff", "--name-only", B, R6)
UP_PATHS = names("diff", "--name-only", B, UP)
assert ours & UP_PATHS == {"manifest.json"}
assert {MEMBERSHIP, LEDGER} <= ours
upstream_paths = UP_PATHS - {"manifest.json"}
assert {p.split("/", 1)[0] for p in upstream_paths} == {"words", "articles"}, upstream_paths
UP_WORDS = sorted(p for p in upstream_paths if p.startswith("words/"))
UP_ARTICLES = sorted(p for p in upstream_paths if p.startswith("articles/"))
added = names("diff", "--name-only", "--diff-filter=A", B, UP)
assert not added and not names("diff", "--name-only", "--diff-filter=DR", B, UP)


def front(raw):
    t = norm(raw).decode("utf-8")
    if not t.startswith("---\n"):
        return None
    return t[:t.index("\n---\n", 4)]


for p in sorted(upstream_paths):
    old, new = git("show", B + ":" + p), git("show", UP + ":" + p)
    assert git("show", R6 + ":" + p) == old and old != new, p
    if p.startswith("words/"):
        assert front(old) is not None and front(old) == front(new), p
    else:
        assert front(old) is None and front(new) is None, p
INTENT = (f"Selected, researched and drafted at the B233 checkpoint {B[:8]}; the r4 full review, r5 delta and r6 confirmation "
          f"rechecks all bound that base. After those rechecks main moved through {len(UP_COMMITS)} signed owner commits "
          f"{UP_COMMITS[0][:8]}..{UP[:8]} pushed directly without a pull request ({', '.join('#%d' % i for i in UP_ISSUES) or 'no issue references'}), "
          f"adding writing-system links to {len(UP_WORDS)} word cards and {len(UP_ARTICLES)} articles with unchanged front matter, "
          "outside B234's paths. Merge the confirmed r6 candidate with that main, preserve every reviewed and upstream blob exactly "
          "and regenerate the combined manifest. selectionBase keeps the snapshot the batch was selected from.")
OLD_INTEG = json.loads(git("show", R6 + ":" + LEDGER))["integration"]
assert OLD_INTEG["merged"] is False and OLD_INTEG["upstream"] == OLD_INTEG["previousBase"] == B
assert OLD_INTEG["upstreamCommits"] == OLD_INTEG["upstreamPaths"] == OLD_INTEG["upstreamPullRequests"] == []
INTEG = {"merged": True, "upstream": UP, "previousBase": B, "preMergeHead": R6, "originalReviewedCandidate": R4,
         "upstreamIssues": UP_ISSUES, "upstreamCommits": UP_COMMITS, "upstreamPaths": sorted(UP_PATHS),
         "upstreamPushedDirectly": True, "upstreamPullRequests": [], "intent": INTENT}
assert list(INTEG) == INTEGRATION_KEYS


def rerooted():
    m = json.loads(git("show", R6 + ":" + MEMBERSHIP))
    assert m["baseCommit"] == B and m["selectionBase"] == B
    m["baseCommit"] = UP
    old = json.loads(git("show", R6 + ":" + LEDGER))
    assert old["base"] == old["baseCommit"] == old["selectionBase"] == B and old["integration"] == OLD_INTEG
    assert "postReviewIntegration" not in old and "integratedSnapshot" not in old
    led = {}
    for k, v in old.items():
        led[k] = UP if k in ("base", "baseCommit") else INTEG if k == "integration" else v
    assert list(led) == list(old)
    return {MEMBERSHIP: dump(m), LEDGER: dump(led)}


py = [sys.executable, "-X", "utf8", "-B"]
if mode == "prep":
    for name in (MEMBERSHIP, LEDGER):
        raw = git("show", R6 + ":" + name)
        assert dump(json.loads(raw)) == raw
    for name, raw in rerooted().items():
        ROOT.joinpath(*name.split("/")).write_bytes(raw)
    subprocess.check_call(py + ["tools/build_manifest.py"], cwd=ROOT)
    v = subprocess.run(py + ["tools/validate.py"], cwd=ROOT, capture_output=True)
    with (F / "b234-r6i-validate.txt").open("xb") as h:
        h.write(v.stdout)
    tail = v.stdout.decode("utf-8-sig").strip().splitlines()[-1]
    assert v.returncode == 0 and tail == "0 error(s)", (v.returncode, tail)
    a = subprocess.run(py + ["tools/audit_n1_batch.py", "--batch", "234"], cwd=ROOT, capture_output=True)
    with (F / "b234-r6i-audit.json").open("xb") as h:
        h.write(a.stdout)
    with (F / "b234-r6i-audit.err").open("xb") as h:
        h.write(a.stderr)
    assert a.returncode == 0, a.stderr.decode("utf-8", "replace")
    audit = json.loads(a.stdout)
    version = json.loads(work("manifest.json"))["contentVersion"]
    assert audit["baseCommit"] == UP and audit["manifestFresh"] and audit["contentVersion"] == version
    assert audit["exactBaseRuntimePreservedOutsideRecordedChanges"]
    with PIN.open("xb") as h:
        h.write(dump({"upstream": UP, "upstreamCommits": UP_COMMITS, "upstreamIssues": UP_ISSUES, "upstreamWords": UP_WORDS,
                      "upstreamArticles": UP_ARTICLES, "upstreamPaths": sorted(UP_PATHS), "reviewed": R6, "previousBase": B,
                      "selectionBase": B, "intent": INTENT}))
    print(json.dumps({"upstream": UP, "commits": len(UP_COMMITS), "issues": UP_ISSUES, "validate": tail,
                      "contentVersion": version}, ensure_ascii=False, indent=2))
    sys.exit(0)

assert pin["upstreamCommits"] == UP_COMMITS and pin["upstreamIssues"] == UP_ISSUES and pin["upstreamWords"] == UP_WORDS
assert pin["upstreamArticles"] == UP_ARTICLES and pin["upstreamPaths"] == sorted(UP_PATHS) and pin["reviewed"] == R6
assert pin["previousBase"] == B and pin["intent"] == INTENT
want = rerooted()
for name, raw in want.items():
    assert work(name) == raw, name
preserved, upstream = {}, {}
for name in sorted(ours - {"manifest.json", MEMBERSHIP, LEDGER}):
    expected = git("show", R6 + ":" + name)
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
validate = (F / "b234-r6i-validate.txt").read_text("utf-8-sig").strip().splitlines()
assert validate[-1] == "0 error(s)", validate[-1]
audit = json.loads((F / "b234-r6i-audit.json").read_bytes())
assert audit["baseCommit"] == UP and audit["manifestFresh"] and audit["contentVersion"] == version
assert audit["exactBaseRuntimePreservedOutsideRecordedChanges"]
rows = {r[3:]: r[:2] for r in status_rows()}
assert rows.pop("manifest.json") in ("UU", "M ", "MM"), rows
assert rows == {MEMBERSHIP: " M", LEDGER: " M", **{w: "M " for w in upstream_paths}}, rows
receipt = F / "b234-integration-r6i-local-commit.json"
snapfile = F / "b234-review-snapshot-r6i.json"
assert not receipt.exists() and not snapfile.exists() and not text("for-each-ref", "--format=%(refname)", REF)

os.environ.update(GIT_AUTHOR_NAME=OWNER, GIT_AUTHOR_EMAIL=EMAIL, GIT_COMMITTER_NAME=OWNER, GIT_COMMITTER_EMAIL=EMAIL)
os.environ["GH_TOKEN"] = subprocess.check_output(["gh", "auth", "token", "--user", OWNER]).decode().strip()
assert subprocess.check_output(["gh", "api", "user", "--jq", ".login"]).decode().strip() == OWNER
keys = json.loads(subprocess.check_output(["gh", "api", "users/stop-cran/gpg_keys"]))
assert any(k["key_id"] == KEY[-16:] and k["can_sign"] and any(e["verified"] and e["email"] == EMAIL for e in k["emails"]) for k in keys)

git("add", "--", MEMBERSHIP, LEDGER, "manifest.json")
assert not git("diff", "--name-only", "--diff-filter=U").strip()
assert names("diff", "--cached", "--name-only", R6) == upstream_paths | {"manifest.json", MEMBERSHIP, LEDGER}
assert names("diff", "--cached", "--name-only", UP) == ours
git("diff", "--cached", "--check", "--", MEMBERSHIP, LEDGER, "manifest.json")
git("-c", "gc.auto=0", "-c", "user.signingkey=" + KEY, "commit", "--quiet", "-S",
    "-m", "Integrate newer main into closed N1 B234 review candidate",
    "-m", f"Preserve all {len(preserved)} reviewed B234 r6 runtime and evidence blobs and the {len(upstream)} upstream paths from "
          f"{UP_COMMITS[0][:8]}..{UP[:8]} (pushed directly; {', '.join('#%d' % i for i in UP_ISSUES) or 'no issue'}) exactly. Re-root "
          f"membership and ledger at {UP[:8]} while retaining selectionBase {B[:8]}; record the merge in the ledger's integration "
          "record and regenerate the combined manifest. Local post-review integration, not publication.",
    "-m", TRAILER)
head = text("rev-parse", "HEAD")
assert text("rev-list", "--parents", "-1", head).split() == [head, R6, UP]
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
    assert t == text("rev-parse", R6 + ":" + k), k
    trees[k] = t
assert sorted(names("diff", "--name-only", R6, head, "--", "kanji", "words", "strokes", "articles")) == sorted(upstream_paths)
reviewed_runtime = {}
for name in sorted(p for p in ours if p.split("/", 1)[0] in ("kanji", "words", "strokes")):
    reviewed_runtime[name] = text("rev-parse", head + ":" + name)
    assert reviewed_runtime[name] == text("rev-parse", R6 + ":" + name), name
upstream_runtime = {}
for name in sorted(upstream_paths):
    upstream_runtime[name] = text("rev-parse", head + ":" + name)
    assert upstream_runtime[name] == text("rev-parse", UP + ":" + name), name
up_manifest = json.loads(git("show", UP + ":manifest.json"))["files"]
git("update-ref", "--create-reflog", REF, head, "0" * 40)
tree = text("rev-parse", head + "^{tree}")
record = {
    "snapshot": head, "tree": tree, "parents": [R6, UP], "reviewedCandidate": R6,
    "baseCommit": UP, "previousBase": B, "selectionBase": B, "upstreamIssues": UP_ISSUES,
    "upstreamCommits": UP_COMMITS, "upstreamPushedDirectly": True, "upstreamPullRequests": [], "ref": REF,
    "contentVersion": version, "manifestSha256": sha(manifest),
    "manifestEntries": sum(len(v) for v in json.loads(manifest).values() if isinstance(v, (list, dict))),
    "reviewedContentVersion": snap["contentVersion"], "reviewedManifestSha256": snap["manifestSha256"],
    "rerootedRecords": {k: sha(v) for k, v in want.items()}, "integrationRecord": INTEG,
    "preservedReviewedBlobs": preserved, "preservedUpstreamBlobs": upstream,
    "reviewedRuntimeTreesIdentical": trees, "reviewedRuntimeBlobsIdentical": reviewed_runtime,
    "upstreamRuntimePaths": upstream_runtime,
    "limits": "Local signed post-review integration after canonical validation, N1 audit and manifest regeneration. kanji/ and "
              "strokes/ equal the reviewed 3f8ddf7c trees and every B234 runtime path keeps its reviewed blob; words/ and articles/ "
              f"differ only by the upstream body-only link edits to {len(UP_WORDS)} word cards and {len(UP_ARTICLES)} articles, "
              "with unchanged front matter, outside B234's paths. B234 review, native and render receipts stay bound to 3f8ddf7c; "
              "integrated gates and public delivery remain pending.",
    # build_manifest hashes text with CRLF normalized to LF; several upstream blobs are committed with CRLF.
    "upstreamManifestStale": sorted(p for p in upstream_paths if up_manifest.get(p) != sha(norm(git("show", UP + ":" + p)))),
    "runtimePublished": False, "pushed": False,
}
assert record["upstreamManifestStale"] == []
receipt.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
changed = sorted(names("diff", "--name-only", UP, head))
assert set(changed) == ours, set(changed) ^ ours
snapshot = {
    "candidate": head, "base": UP, "reviewed": R6, "selectionBase": B, "tree": tree, "privateLocal": head,
    "round": "r6i", "priorCandidate": R6, "previousBase": B, "manifestSha256": sha(manifest), "contentVersion": version,
    "upstreamIssues": UP_ISSUES, "upstreamCommits": UP_COMMITS, "changedPaths": changed, "publiclyPushed": False,
    "postReview": True, "reviewedRuntimeTreesIdentical": trees, "reviewedRuntimeBlobsIdentical": reviewed_runtime,
    "upstreamRuntimePaths": upstream_runtime, "upstreamPullRequests": [],
}
snapfile.write_text(json.dumps(snapshot, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({k: record[k] for k in ("snapshot", "tree", "contentVersion", "manifestSha256", "manifestEntries")}
                 | {"reviewedBlobs": len(preserved), "upstreamBlobs": len(upstream), "changedPaths": len(changed)},
                 ensure_ascii=False))
