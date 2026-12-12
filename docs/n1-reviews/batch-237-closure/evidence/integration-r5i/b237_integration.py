"""Post-review merge (<round>i) of the closed B237 candidate with newer public main (pinned at prep time). Local only;
not publication. B237 was selected, drafted and reviewed on the B236 checkpoint 86a3ef21. After it was selected, main
moved through three signed owner commits pushed directly (weekday-name cards and ゆっくり) and four pull requests merged
by GitHub (#88 reviewer prompts and coordination rules; #89 README cleanup; #91 quiz exclusions for near-identical word
titles and a validator rule for them; #92 link-fragment validation). kanji/ and strokes/ must equal the reviewed
candidate; upstream word edits stay outside B237's paths and may change front matter only by adding quiz_exclusions that
name no B237 word. Adapted from the B234 r6i
and B231 r3i integrations: GitHub-made merge commits carry GitHub's own signature (%G? E locally) and are accepted only
when GitHub's commit verification reports verified/valid and the author is the owner.
usage: b237_integration.py <round> prep|commit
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
assert re.fullmatch(r"r[4-9]", ROUND) and mode in ("prep", "commit")
RI = ROUND + "i"

B = "86a3ef21951c9f328b0e12f0c709a650251b3510"
R3 = "2cd5ba6373e4eeb83ff27cb14a1cd77578eaa492"
KEY = "D4C9A275A218AF747B787AFA9D94B9D311BD26A7"
OWNER, EMAIL = "stop-cran", "stop-cran@list.ru"
REPO = "stop-cran/learning-japanese"
TRAILER = "Co-authored-by: Copilot App <223556219+Copilot@users.noreply.github.com>"
MEMBERSHIP = "docs/n1-sources/batch-237-membership.json"
LEDGER = "docs/n1-sources/batch-237-progress.json"
REF = f"refs/n1-public-candidates/b237-review-{RI}"
PIN = F / f"b237-{RI}-upstream-pin.json"
INTEGRATION_KEYS = ["merged", "upstream", "previousBase", "preMergeHead", "originalReviewedCandidate", "upstreamIssues",
                    "upstreamCommits", "upstreamPaths", "upstreamPushedDirectly", "upstreamPullRequests", "intent"]
UP_TOP = {".github", "README.md", "docs", "tools", "words"}
B237_WORDS = {"颯爽", "馨香", "優駿", "首魁", "麿"}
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

snap = json.loads((F / f"b237-review-snapshot-{ROUND}.json").read_bytes())
RN = snap["candidate"]
assert snap["base"] == B and snap["round"] == ROUND and not snap["publiclyPushed"]
assert json.loads((F / "b237-review-snapshot-r3.json").read_bytes())["candidate"] == R3
assert json.loads((F / "b237-writer-adjudication-final.json").read_bytes())["snapshot"] == RN
assert text("rev-parse", "HEAD") == RN
assert text("rev-list", "--parents", "-1", RN).split() == [RN, B]

if mode == "prep":
    assert not PIN.exists()
    UP = text("rev-parse", "MERGE_HEAD")
    assert UP == text("rev-parse", "origin/main")
else:
    pin = json.loads(PIN.read_bytes())
    UP = pin["upstream"]
    assert text("rev-parse", "MERGE_HEAD") == UP
UP_COMMITS = text("rev-list", "--reverse", "--topo-order", B + ".." + UP).split()
assert subprocess.run(["git", "merge-base", "--is-ancestor", B, UP], cwd=ROOT).returncode == 0
assert B not in UP_COMMITS and UP == text("rev-list", "-1", UP)
assert text("merge-base", RN, UP) == B

os.environ["GH_TOKEN"] = subprocess.check_output(["gh", "auth", "token", "--user", OWNER]).decode().strip()
direct, prs, signatures = [], [], {}
first_parent = text("rev-list", "--first-parent", B + ".." + UP).split()
for c in UP_COMMITS:
    s = text("show", "-s", "--format=%G?%x00%ae%x00%ce%x00%P%x00%s", c).split("\0")
    if s[0] == "G":
        assert s[1:3] == [EMAIL, EMAIL], (c, s)
        signatures[c] = "local-good"
    else:
        assert s[0] == "E" and s[1] == EMAIL and s[2] == "noreply@github.com" and len(s[3].split()) == 2, (c, s)
        m = re.fullmatch(r"Merge pull request #(\d+) from stop-cran/\S+", s[4])
        assert m, (c, s[4])
        v = json.loads(subprocess.check_output(["gh", "api", f"repos/{REPO}/commits/{c}", "--jq", ".commit.verification"]))
        assert v["verified"] is True and v["reason"] == "valid", (c, v)
        p = json.loads(subprocess.check_output(["gh", "api", f"repos/{REPO}/pulls/{m[1]}"]))
        assert p["merged"] and p["merge_commit_sha"] == c and p["base"]["ref"] == "main", (c, m[1])
        prs.append(int(m[1]))
        signatures[c] = "github-verified-valid"
    if c in first_parent and len(s[3].split()) == 1:
        direct.append(c)
assert prs == [88, 89, 91, 92], prs
UP_ISSUES = []
for c in UP_COMMITS:
    # "&#35;" in #92's message is an HTML entity, not an issue reference.
    for n in re.findall(r"(?<![\w/.&-])#(\d+)", text("log", "-1", "--format=%B", c)):
        n = int(n)
        if n in prs:
            continue
        code = subprocess.run(["gh", "api", f"repos/{REPO}/issues/{n}", "--silent"], capture_output=True).returncode
        if code == 0 and n not in UP_ISSUES:
            UP_ISSUES.append(n)
assert UP_ISSUES == [90], UP_ISSUES
ours = set(snap["changedPaths"])
assert ours == names("diff", "--name-only", B, RN)
UP_PATHS = names("diff", "--name-only", B, UP)
assert ours & UP_PATHS == {"manifest.json"}
assert {MEMBERSHIP, LEDGER} <= ours
upstream_paths = UP_PATHS - {"manifest.json"}
assert {p.split("/", 1)[0] for p in upstream_paths} == UP_TOP, upstream_paths
UP_WORDS = sorted(p for p in upstream_paths if p.startswith("words/"))
UP_ADDED = sorted(names("diff", "--name-only", "--diff-filter=A", B, UP))
assert UP_ADDED and all(p.startswith("docs/") for p in UP_ADDED), UP_ADDED
assert not names("diff", "--name-only", "--diff-filter=DRCT", B, UP)


def front(raw):
    t = norm(raw).decode("utf-8")
    assert t.startswith("---\n")
    return t[:t.index("\n---\n", 4)]


FM_CHANGES = {}
for p in sorted(upstream_paths):
    new = git("show", UP + ":" + p)
    if p in UP_ADDED:
        assert not text("ls-tree", RN, "--", p), p
        continue
    old = git("show", B + ":" + p)
    assert git("show", RN + ":" + p) == old and old != new, p
    if p.startswith("words/"):
        fo, fn = front(old).split("\n"), front(new).split("\n")
        gone, added = [l for l in fo if l not in fn], [l for l in fn if l not in fo]
        if gone or added:
            assert all(l.startswith("quiz_exclusions: [") for l in gone + added) and len(added) == 1 and len(gone) <= 1, (p, gone, added)
            new_ex = set(added[0][len("quiz_exclusions: ["):-1].split(", "))
            old_ex = set(gone[0][len("quiz_exclusions: ["):-1].split(", ")) if gone else set()
            assert old_ex < new_ex and not (new_ex & B237_WORDS), (p, old_ex, new_ex)
            FM_CHANGES[p] = sorted(new_ex - old_ex)
FM_WORDS = sorted(FM_CHANGES)
BODY_WORDS = [p for p in UP_WORDS if p not in FM_CHANGES]
INTENT = (f"Selected, researched and drafted at the B236 checkpoint {B[:8]}; the blind reviews, delta rechecks and closure "
          f"bound that base. Meanwhile main moved through {len(UP_COMMITS)} commits {UP_COMMITS[0][:8]}..{UP[:8]}: "
          f"{len(direct)} signed owner commits pushed directly ({', '.join(c[:8] for c in direct)}), which edit the bodies of "
          f"{len(BODY_WORDS)} word cards (ゆっくり and the eight weekday names) with unchanged front matter, and pull requests "
          f"{', '.join('#%d' % n for n in prs)}, merged by GitHub with GitHub-verified signatures, which change reviewer agents, "
          "repository instructions, README and contributor docs (adding " + ", ".join(UP_ADDED) + "), add tools/validate.py "
          "rules for near-identical word titles (fixing issue #90) and for link fragments, and add quiz_exclusions to "
          f"{len(FM_WORDS)} everyday word cards (" + ", ".join(p[6:-3] for p in FM_WORDS) + "), none naming a B237 word. The README commit's "
          "#200 and #201 refer to stop-cran/kanji-cards-android, not to issues here. All upstream paths lie outside B237's "
          "paths. Merge the closed candidate with that main, preserve every reviewed and upstream blob exactly and regenerate "
          "the combined manifest. selectionBase keeps the snapshot the batch was selected from.")
OLD_INTEG = json.loads(git("show", RN + ":" + LEDGER))["integration"]
assert OLD_INTEG["merged"] is False and OLD_INTEG["upstream"] == OLD_INTEG["previousBase"] == B
assert OLD_INTEG["upstreamCommits"] == OLD_INTEG["upstreamPaths"] == OLD_INTEG["upstreamPullRequests"] == []
INTEG = {"merged": True, "upstream": UP, "previousBase": B, "preMergeHead": RN, "originalReviewedCandidate": R3,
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
    with (F / f"b237-{RI}-validate.txt").open("xb") as h:
        h.write(v.stdout)
    tail = v.stdout.decode("utf-8-sig").strip().splitlines()[-1]
    assert v.returncode == 0 and tail == "0 error(s)", (v.returncode, tail)
    a = subprocess.run(py + ["tools/audit_n1_batch.py", "--batch", "237"], cwd=ROOT, capture_output=True)
    with (F / f"b237-{RI}-audit.json").open("xb") as h:
        h.write(a.stdout)
    with (F / f"b237-{RI}-audit.err").open("xb") as h:
        h.write(a.stderr)
    assert a.returncode == 0, a.stderr.decode("utf-8", "replace")
    audit = json.loads(a.stdout)
    version = json.loads(work("manifest.json"))["contentVersion"]
    assert audit["baseCommit"] == UP and audit["manifestFresh"] and audit["contentVersion"] == version
    assert audit["exactBaseRuntimePreservedOutsideRecordedChanges"]
    with PIN.open("xb") as h:
        h.write(dump({"upstream": UP, "upstreamCommits": UP_COMMITS, "upstreamIssues": UP_ISSUES, "upstreamWords": UP_WORDS,
                      "upstreamAdded": UP_ADDED, "upstreamPaths": sorted(UP_PATHS), "directCommits": direct,
                      "pullRequests": prs, "signatures": signatures, "reviewed": RN, "previousBase": B, "frontMatterChanges": FM_CHANGES,
                      "selectionBase": B, "intent": INTENT}))
    print(json.dumps({"upstream": UP, "commits": len(UP_COMMITS), "direct": len(direct), "prs": prs, "validate": tail,
                      "contentVersion": version}, ensure_ascii=False, indent=2))
    sys.exit(0)

assert pin["upstreamCommits"] == UP_COMMITS and pin["upstreamIssues"] == UP_ISSUES and pin["upstreamWords"] == UP_WORDS
assert pin["upstreamAdded"] == UP_ADDED and pin["upstreamPaths"] == sorted(UP_PATHS) and pin["reviewed"] == RN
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
validate = (F / f"b237-{RI}-validate.txt").read_text("utf-8-sig").strip().splitlines()
assert validate[-1] == "0 error(s)", validate[-1]
audit = json.loads((F / f"b237-{RI}-audit.json").read_bytes())
assert audit["baseCommit"] == UP and audit["manifestFresh"] and audit["contentVersion"] == version
assert audit["exactBaseRuntimePreservedOutsideRecordedChanges"]
rows = {r[3:]: r[:2] for r in status_rows()}
assert rows.pop("manifest.json") in ("UU", "M ", "MM"), rows
assert rows == {MEMBERSHIP: " M", LEDGER: " M", **{w: ("A " if w in UP_ADDED else "M ") for w in upstream_paths}}, rows
receipt = F / f"b237-integration-{RI}-local-commit.json"
snapfile = F / f"b237-review-snapshot-{RI}.json"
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
    "-m", "Integrate newer main into closed N1 B237 review candidate",
    "-m", f"Preserve all {len(preserved)} reviewed B237 {ROUND} runtime and evidence blobs and the {len(upstream)} upstream paths "
          f"from {UP_COMMITS[0][:8]}..{UP[:8]} ({len(direct)} commits pushed directly; pull requests "
          f"{', '.join('#%d' % n for n in prs)}) exactly. Re-root membership and ledger at {UP[:8]} while retaining "
          f"selectionBase {B[:8]}; record the merge in the ledger's integration record and regenerate the combined manifest. "
          "Local post-review integration, not publication.",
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
for k in ("kanji", "strokes"):
    t = text("rev-parse", head + ":" + k)
    assert t == text("rev-parse", RN + ":" + k), k
    trees[k] = t
assert sorted(names("diff", "--name-only", RN, head, "--", "kanji", "words", "strokes", "articles")) == UP_WORDS
reviewed_runtime = {}
for name in sorted(p for p in ours if p.split("/", 1)[0] in ("kanji", "words", "strokes")):
    reviewed_runtime[name] = text("rev-parse", head + ":" + name)
    assert reviewed_runtime[name] == text("rev-parse", RN + ":" + name), name
upstream_runtime = {}
for name in UP_WORDS:
    upstream_runtime[name] = text("rev-parse", head + ":" + name)
    assert upstream_runtime[name] == text("rev-parse", UP + ":" + name), name
up_manifest = json.loads(git("show", UP + ":manifest.json"))["files"]
git("update-ref", "--create-reflog", REF, head, "0" * 40)
tree = text("rev-parse", head + "^{tree}")
record = {
    "snapshot": head, "tree": tree, "parents": [RN, UP], "reviewedCandidate": RN, "originalReviewedCandidate": R3,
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
    "limits": f"Local signed post-review integration after canonical validation, N1 audit and manifest regeneration. kanji/ and "
              f"strokes/ equal the reviewed {RN[:8]} trees and every B237 runtime path keeps its reviewed blob; words/ differs "
              f"only by the upstream edits to {len(UP_WORDS)} word cards outside B237's paths ({len(BODY_WORDS)} body edits with "
              f"unchanged front matter; {len(FM_WORDS)} added quiz_exclusions naming no B237 word); the other upstream paths are "
              "repository instructions, reviewer agents, README, contributor docs, the CI workflow and validator tools, none of them "
              f"hashed into the manifest. B237 review, native and render receipts stay bound to {RN[:8]}; integrated gates and "
              "public delivery remain pending.",
    "upstreamManifestStale": sorted(p for p in UP_WORDS if up_manifest.get(p) != sha(norm(git("show", UP + ":" + p)))),
    "runtimePublished": False, "pushed": False,
}
assert record["upstreamManifestStale"] == []
assert not [p for p in upstream_paths - set(UP_WORDS) if p in up_manifest]
receipt.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
changed = sorted(names("diff", "--name-only", UP, head))
assert set(changed) == ours, set(changed) ^ ours
snapshot = {
    "candidate": head, "base": UP, "reviewed": RN, "selectionBase": B, "tree": tree, "privateLocal": head,
    "round": RI, "priorCandidate": RN, "previousBase": B, "manifestSha256": sha(manifest), "contentVersion": version,
    "upstreamIssues": UP_ISSUES, "upstreamCommits": UP_COMMITS, "changedPaths": changed, "publiclyPushed": False,
    "postReview": True, "reviewedRuntimeTreesIdentical": trees, "reviewedRuntimeBlobsIdentical": reviewed_runtime,
    "upstreamRuntimePaths": upstream_runtime, "upstreamPullRequests": prs,
}
snapfile.write_text(json.dumps(snapshot, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({k: record[k] for k in ("snapshot", "tree", "contentVersion", "manifestSha256", "manifestEntries")}
                 | {"reviewedBlobs": len(preserved), "upstreamBlobs": len(upstream), "changedPaths": len(changed)},
                 ensure_ascii=False))
