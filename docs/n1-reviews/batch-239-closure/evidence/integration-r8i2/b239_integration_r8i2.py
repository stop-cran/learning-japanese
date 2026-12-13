"""Second post-review merge (r8i2) of the closed B239 candidate r8 with newer public main (pinned at prep time). Local
only; not publication. B239 was selected, drafted and reviewed on the B238 checkpoint 552bab5e. After the initial reviews,
main moved by two signed owner commits pushed directly: ecce9e03 (the body of words/机.md) and, after the first merge r8i
638b363e was built and checked but before it was published, e96a69c3 (the bodies of kanji/忙.md, kanji/急.md and
words/忙しい.md). r8i is superseded; this merge is redone from r8. strokes/ and every B239 kanji, word and stroke blob must
equal the reviewed candidate; upstream kanji and word edits stay outside B239's paths with unchanged front matter.
Adapted from b239_integration.py (r8i).
usage: b239_integration_r8i2.py r8 prep|commit
prep: pin origin/main (MERGE_HEAD), re-root membership/ledger baseCommit at the pin, regenerate manifest, validate, audit.
commit: sign the merge [candidate, pin], write the local receipt, <round>i snapshot and ref."""
import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT, F = Path.cwd(), Path(__file__).parent
ROUND, mode = sys.argv[1:]
assert ROUND == "r8" and mode in ("prep", "commit")
RI = ROUND + "i2"

B = "552bab5ec40907b5f043731c5e25b06347e92c80"
R4 = "7319917ece33fd879383b69fce9aab3d56174344"
UP_EXPECTED = "e96a69c383048d86e2d617d1c78e46f0b80bbaf2"
UP_FIRST = "ecce9e031aec6377b1f1da7ed815e781ef941979"
R8I = "638b363ead64428e812ce599094d6847c3f9211b"
KEY = "D4C9A275A218AF747B787AFA9D94B9D311BD26A7"
OWNER, EMAIL = "stop-cran", "stop-cran@list.ru"
REPO = "stop-cran/learning-japanese"
TRAILER = "Co-authored-by: Copilot App <223556219+Copilot@users.noreply.github.com>"
MEMBERSHIP = "docs/n1-sources/batch-239-membership.json"
LEDGER = "docs/n1-sources/batch-239-progress.json"
REF = f"refs/n1-public-candidates/b239-review-{RI}"
PIN = F / f"b239-{RI}-upstream-pin.json"
INTEGRATION_KEYS = ["merged", "upstream", "previousBase", "preMergeHead", "originalReviewedCandidate", "upstreamIssues",
                    "upstreamCommits", "upstreamPaths", "upstreamPushedDirectly", "upstreamPullRequests", "intent"]
B239_WORDS = {"錯綜", "聡明", "経綸", "栄耀", "錯雑", "綜", "綸", "耀", "聡"}
sha = lambda raw: hashlib.sha256(raw).hexdigest()
git = lambda *args: subprocess.check_output(
    ["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false", "-c", "core.autocrlf=false", *args], cwd=ROOT)
text = lambda *args: git(*args).decode("utf-8").strip()
norm = lambda raw: raw.replace(b"\r\n", b"\n")
work = lambda name: ROOT.joinpath(*name.split("/")).read_bytes()
names = lambda *args: set(text(*args).splitlines()) - {""}
dump = lambda obj: (json.dumps(obj, ensure_ascii=False, indent=2) + "\n").encode()
status_rows = lambda: [r for r in subprocess.check_output(
    ["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false", "status", "--porcelain=v1", "--untracked-files=all", "-z"],
    cwd=ROOT).decode("utf-8").split("\0") if r]

snap = json.loads((F / f"b239-review-snapshot-{ROUND}.json").read_bytes())
RN = snap["candidate"]
assert snap["base"] == B and snap["round"] == ROUND and not snap["publiclyPushed"]
assert json.loads((F / "b239-review-snapshot-r4.json").read_bytes())["candidate"] == R4
assert json.loads((F / "b239-writer-adjudication-final.json").read_bytes())["snapshot"] == RN
assert text("rev-parse", "HEAD") == RN
assert text("rev-list", "--parents", "-1", RN).split() == [RN, B]

if mode == "prep":
    assert not PIN.exists()
    UP = text("rev-parse", "MERGE_HEAD")
    assert UP == text("rev-parse", "origin/main") == UP_EXPECTED
else:
    pin = json.loads(PIN.read_bytes())
    UP = pin["upstream"]
    assert text("rev-parse", "MERGE_HEAD") == UP == UP_EXPECTED
UP_COMMITS = text("rev-list", "--reverse", "--topo-order", B + ".." + UP).split()
assert subprocess.run(["git", "merge-base", "--is-ancestor", B, UP], cwd=ROOT).returncode == 0
assert B not in UP_COMMITS and UP == text("rev-list", "-1", UP)
assert text("merge-base", RN, UP) == B

os.environ["GH_TOKEN"] = subprocess.check_output(["gh", "auth", "token", "--user", OWNER]).decode().strip()
direct, signatures = [], {}
first_parent = text("rev-list", "--first-parent", B + ".." + UP).split()
for c in UP_COMMITS:
    s = text("show", "-s", "--format=%G?%x00%ae%x00%ce%x00%P%x00%GF", c).split("\0")
    assert s[0] == "G" and s[1:3] == [EMAIL, EMAIL] and len(s[3].split()) == 1 and s[4] == KEY, (c, s)
    v = json.loads(subprocess.check_output(["gh", "api", f"repos/{REPO}/commits/{c}", "--jq", ".commit.verification"]))
    assert v["verified"] is True and v["reason"] == "valid", (c, v)
    signatures[c] = "local-good; github-verified-valid"
    assert c in first_parent
    assert json.loads(subprocess.check_output(["gh", "api", f"repos/{REPO}/commits/{c}/pulls"])) == [], c
    direct.append(c)
assert direct == UP_COMMITS == [UP_FIRST, UP_EXPECTED], UP_COMMITS
prs = []
UP_ISSUES = []
for c in UP_COMMITS:
    for n in re.findall(r"(?<![\w/.&-])#(\d+)", text("log", "-1", "--format=%B", c)):
        n = int(n)
        code = subprocess.run(["gh", "api", f"repos/{REPO}/issues/{n}", "--silent"], capture_output=True).returncode
        if code == 0 and n not in UP_ISSUES:
            UP_ISSUES.append(n)
assert UP_ISSUES == [], UP_ISSUES
ours = set(snap["changedPaths"])
assert ours == names("diff", "--name-only", B, RN)
UP_PATHS = names("diff", "--name-only", B, UP)
assert UP_PATHS == {"manifest.json", "words/机.md", "kanji/忙.md", "kanji/急.md", "words/忙しい.md"}, UP_PATHS
assert ours & UP_PATHS == {"manifest.json"}
assert {MEMBERSHIP, LEDGER} <= ours
upstream_paths = UP_PATHS - {"manifest.json"}
UP_WORDS = sorted(p for p in upstream_paths if p.startswith("words/"))
UP_KANJI = sorted(p for p in upstream_paths if p.startswith("kanji/"))
UP_RUNTIME = sorted(UP_WORDS + UP_KANJI)
assert set(UP_RUNTIME) == upstream_paths and len(UP_WORDS) == len(UP_KANJI) == 2
assert not names("diff", "--name-only", "--diff-filter=ADRCT", B, UP)


def front(raw):
    t = norm(raw).decode("utf-8")
    assert t.startswith("---\n")
    return t[:t.index("\n---\n", 4)]


for p in sorted(upstream_paths):
    old, new = git("show", B + ":" + p), git("show", UP + ":" + p)
    assert git("show", RN + ":" + p) == old and old != new, p
    assert front(old) == front(new), p
    assert not any(w in norm(new).decode("utf-8") for w in B239_WORDS), p
FM_CHANGES = {}
INTENT = (f"Selected, researched and drafted at the B238 checkpoint {B[:8]}; the blind reviews, delta rechecks and closure "
          f"bound that base. After the initial reviews, main moved by two signed owner commits pushed directly: {UP_FIRST[:8]} "
          "edits the body of words/机.md (desk and low-table usage, with Kotobank links), and "
          f"{UP[:8]} edits the bodies of kanji/忙.md, kanji/急.md and words/忙しい.md (the せわしい reading, links to the "
          "急に, 急行 and 至急 cards, the origin from 急ぐ and a business set phrase); each updates the manifest and leaves "
          "front matter unchanged. A first merge with ecce9e03 was superseded unpublished when main moved again. These paths "
          "lie outside B239's paths and name no B239 kanji or word. Merge the closed candidate with that main, preserve every "
          "reviewed and upstream blob exactly and regenerate the combined manifest. selectionBase keeps the snapshot the batch "
          "was selected from.")
OLD_INTEG = json.loads(git("show", RN + ":" + LEDGER))["integration"]
assert OLD_INTEG["merged"] is False and OLD_INTEG["upstream"] == OLD_INTEG["previousBase"] == B
assert OLD_INTEG["upstreamCommits"] == OLD_INTEG["upstreamPaths"] == OLD_INTEG["upstreamPullRequests"] == []
INTEG = {"merged": True, "upstream": UP, "previousBase": B, "preMergeHead": RN, "originalReviewedCandidate": R4,
         "upstreamIssues": UP_ISSUES, "upstreamCommits": UP_COMMITS, "upstreamPaths": sorted(UP_PATHS),
         "upstreamPushedDirectly": bool(direct), "upstreamPullRequests": prs, "intent": INTENT}
assert list(INTEG) == INTEGRATION_KEYS


def rerooted():
    m = json.loads(git("show", RN + ":" + MEMBERSHIP))
    assert m["baseCommit"] == B and m["selectionBase"] == B
    m["baseCommit"] = UP
    old = json.loads(git("show", RN + ":" + LEDGER))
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
        raw = git("show", RN + ":" + name)
        assert dump(json.loads(raw)) == raw
    for name, raw in rerooted().items():
        ROOT.joinpath(*name.split("/")).write_bytes(raw)
    subprocess.check_call(py + ["tools/build_manifest.py"], cwd=ROOT)
    v = subprocess.run(py + ["tools/validate.py"], cwd=ROOT, capture_output=True)
    with (F / f"b239-{RI}-validate.txt").open("xb") as h:
        h.write(v.stdout)
    tail = v.stdout.decode("utf-8-sig").strip().splitlines()[-1]
    assert v.returncode == 0 and tail == "0 error(s)", (v.returncode, tail)
    a = subprocess.run(py + ["tools/audit_n1_batch.py", "--batch", "239"], cwd=ROOT, capture_output=True)
    with (F / f"b239-{RI}-audit.json").open("xb") as h:
        h.write(a.stdout)
    with (F / f"b239-{RI}-audit.err").open("xb") as h:
        h.write(a.stderr)
    assert a.returncode == 0, a.stderr.decode("utf-8", "replace")
    audit = json.loads(a.stdout)
    version = json.loads(work("manifest.json"))["contentVersion"]
    assert audit["baseCommit"] == UP and audit["manifestFresh"] and audit["contentVersion"] == version
    assert audit["exactBaseRuntimePreservedOutsideRecordedChanges"]
    with PIN.open("xb") as h:
        h.write(dump({"upstream": UP, "upstreamCommits": UP_COMMITS, "upstreamIssues": UP_ISSUES, "upstreamWords": UP_WORDS,
                      "upstreamKanji": UP_KANJI, "upstreamRuntime": UP_RUNTIME, "supersededIntegration": R8I,
                      "upstreamAdded": [], "upstreamPaths": sorted(UP_PATHS), "directCommits": direct,
                      "pullRequests": prs, "signatures": signatures, "reviewed": RN, "previousBase": B, "frontMatterChanges": FM_CHANGES,
                      "selectionBase": B, "intent": INTENT}))
    print(json.dumps({"upstream": UP, "commits": len(UP_COMMITS), "direct": len(direct), "prs": prs, "validate": tail,
                      "contentVersion": version}, ensure_ascii=False, indent=2))
    sys.exit(0)

assert pin["upstreamCommits"] == UP_COMMITS and pin["upstreamIssues"] == UP_ISSUES and pin["upstreamWords"] == UP_WORDS
assert pin["upstreamKanji"] == UP_KANJI and pin["upstreamRuntime"] == UP_RUNTIME and pin["supersededIntegration"] == R8I
assert pin["upstreamPaths"] == sorted(UP_PATHS) and pin["reviewed"] == RN
assert pin["frontMatterChanges"] == FM_CHANGES and pin["previousBase"] == B and pin["intent"] == INTENT and pin["directCommits"] == direct and pin["pullRequests"] == prs
want = rerooted()
for name, raw in want.items():
    assert work(name) == raw, name
preserved, upstream = {}, {}
for name in sorted(ours - {"manifest.json", MEMBERSHIP, LEDGER}):
    expected = git("show", RN + ":" + name)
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
validate = (F / f"b239-{RI}-validate.txt").read_text("utf-8-sig").strip().splitlines()
assert validate[-1] == "0 error(s)", validate[-1]
audit = json.loads((F / f"b239-{RI}-audit.json").read_bytes())
assert audit["baseCommit"] == UP and audit["manifestFresh"] and audit["contentVersion"] == version
assert audit["exactBaseRuntimePreservedOutsideRecordedChanges"]
rows = {r[3:]: r[:2] for r in status_rows()}
assert rows.pop("manifest.json") in ("UU", "M ", "MM"), rows
assert rows == {MEMBERSHIP: " M", LEDGER: " M", **{w: "M " for w in upstream_paths}}, rows
receipt = F / f"b239-integration-{RI}-local-commit.json"
snapfile = F / f"b239-review-snapshot-{RI}.json"
assert not receipt.exists() and not snapfile.exists() and not text("for-each-ref", "--format=%(refname)", REF)

os.environ.update(GIT_AUTHOR_NAME=OWNER, GIT_AUTHOR_EMAIL=EMAIL, GIT_COMMITTER_NAME=OWNER, GIT_COMMITTER_EMAIL=EMAIL)
assert subprocess.check_output(["gh", "api", "user", "--jq", ".login"]).decode().strip() == OWNER
keys = json.loads(subprocess.check_output(["gh", "api", "users/stop-cran/gpg_keys"]))
assert any(k["key_id"] == KEY[-16:] and k["can_sign"] and any(e["verified"] and e["email"] == EMAIL for e in k["emails"]) for k in keys)

git("add", "--", MEMBERSHIP, LEDGER, "manifest.json")
assert not git("diff", "--name-only", "--diff-filter=U").strip()
assert names("diff", "--cached", "--name-only", RN) == upstream_paths | {"manifest.json", MEMBERSHIP, LEDGER}
assert names("diff", "--cached", "--name-only", UP) == ours
git("diff", "--cached", "--check", "--", MEMBERSHIP, LEDGER, "manifest.json")
git("-c", "gc.auto=0", "-c", "user.signingkey=" + KEY, "commit", "--quiet", "-S",
    "-m", "Integrate newer main into closed N1 B239 review candidate",
    "-m", f"Preserve all {len(preserved)} reviewed B239 {ROUND} runtime and evidence blobs and the {len(upstream)} upstream paths "
          f"from {UP_FIRST[:8]} and {UP[:8]} (two signed owner commits pushed directly) exactly. This redoes the superseded, "
          f"unpublished merge {R8I[:8]}. Re-root membership and ledger at {UP[:8]} while "
          f"retaining selectionBase {B[:8]}; record the merge in the ledger's integration record and regenerate the combined "
          "manifest. Local post-review integration, not publication.",
    "-m", TRAILER)
head = text("rev-parse", "HEAD")
assert text("rev-list", "--parents", "-1", head).split() == [head, RN, UP]
s = text("show", "-s", "--format=%G?%x00%GF%x00%an%x00%ae%x00%cn%x00%ce", head).split("\0")
assert s == ["G", KEY, OWNER, EMAIL, OWNER, EMAIL], s
assert text("log", "-1", "--format=%B", head).endswith(TRAILER)
git("verify-commit", head)
assert git("show", head + ":manifest.json") == manifest
for name, raw in want.items():
    assert git("show", head + ":" + name) == raw
assert not status_rows(), status_rows()
trees = {}
for k in ("strokes",):
    t = text("rev-parse", head + ":" + k)
    assert t == text("rev-parse", RN + ":" + k), k
    trees[k] = t
assert text("rev-parse", head + ":kanji") != text("rev-parse", RN + ":kanji")
assert sorted(names("diff", "--name-only", RN, head, "--", "kanji", "words", "strokes", "articles")) == UP_RUNTIME
reviewed_runtime = {}
for name in sorted(p for p in ours if p.split("/", 1)[0] in ("kanji", "words", "strokes")):
    reviewed_runtime[name] = text("rev-parse", head + ":" + name)
    assert reviewed_runtime[name] == text("rev-parse", RN + ":" + name), name
upstream_runtime = {}
for name in UP_RUNTIME:
    upstream_runtime[name] = text("rev-parse", head + ":" + name)
    assert upstream_runtime[name] == text("rev-parse", UP + ":" + name), name
up_manifest = json.loads(git("show", UP + ":manifest.json"))["files"]
git("update-ref", "--create-reflog", REF, head, "0" * 40)
tree = text("rev-parse", head + "^{tree}")
record = {
    "snapshot": head, "tree": tree, "parents": [RN, UP], "reviewedCandidate": RN, "originalReviewedCandidate": R4,
    "baseCommit": UP, "previousBase": B, "selectionBase": B, "upstreamIssues": UP_ISSUES,
    "upstreamCommits": UP_COMMITS, "upstreamDirectCommits": direct, "upstreamPushedDirectly": bool(direct),
    "upstreamPullRequests": prs, "upstreamSignatures": signatures, "ref": REF,
    "contentVersion": version, "manifestSha256": sha(manifest),
    "manifestEntries": sum(len(v) for v in json.loads(manifest).values() if isinstance(v, (list, dict))),
    "reviewedContentVersion": snap["contentVersion"], "reviewedManifestSha256": snap["manifestSha256"],
    "rerootedRecords": {k: sha(v) for k, v in want.items()}, "integrationRecord": INTEG,
    "preservedReviewedBlobs": preserved, "preservedUpstreamBlobs": upstream,
    "reviewedRuntimeTreesIdentical": trees, "reviewedRuntimeBlobsIdentical": reviewed_runtime,
    "upstreamRuntimePaths": upstream_runtime, "upstreamFrontMatterChanges": FM_CHANGES,
    "limits": f"Local signed post-review integration after canonical validation, N1 audit and manifest regeneration. strokes/ "
              f"equals the reviewed {RN[:8]} tree and every B239 runtime path keeps its reviewed blob; kanji/ and words/ differ "
              f"only by the upstream body edits to {', '.join(UP_RUNTIME)}, outside B239's paths, with unchanged front matter "
              f"and naming no B239 kanji or word. It supersedes the unpublished first merge {R8I[:8]}. B239 review, native and "
              f"render receipts stay bound to {RN[:8]}; integrated gates and public delivery remain pending.",
    "supersededIntegration": R8I,
    "upstreamManifestStale": sorted(p for p in UP_RUNTIME if up_manifest.get(p) != sha(norm(git("show", UP + ":" + p)))),
    "runtimePublished": False, "pushed": False,
}
assert record["upstreamManifestStale"] == []
receipt.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
changed = sorted(names("diff", "--name-only", UP, head))
assert set(changed) == ours, set(changed) ^ ours
snapshot = {
    "candidate": head, "base": UP, "reviewed": RN, "selectionBase": B, "tree": tree, "privateLocal": head,
    "round": RI, "priorCandidate": RN, "previousBase": B, "manifestSha256": sha(manifest), "contentVersion": version,
    "upstreamIssues": UP_ISSUES, "upstreamCommits": UP_COMMITS, "changedPaths": changed, "publiclyPushed": False,
    "postReview": True, "reviewedRuntimeTreesIdentical": trees, "reviewedRuntimeBlobsIdentical": reviewed_runtime,
    "upstreamRuntimePaths": upstream_runtime, "upstreamPullRequests": prs, "supersededIntegration": R8I,
}
snapfile.write_text(json.dumps(snapshot, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({k: record[k] for k in ("snapshot", "tree", "contentVersion", "manifestSha256", "manifestEntries")}
                 | {"reviewedBlobs": len(preserved), "upstreamBlobs": len(upstream), "changedPaths": len(changed)},
                 ensure_ascii=False))
