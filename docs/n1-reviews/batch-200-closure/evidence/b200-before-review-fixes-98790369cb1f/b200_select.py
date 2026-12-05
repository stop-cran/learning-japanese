"""Reconcile B199 plus the accepted typing-cue maintenance before lookup-only staging."""
from pathlib import Path
import hashlib
import json
import subprocess

F, ROOT = Path(__file__).parent, Path.cwd()
BASE = "07b940e6fa74080a213b242ed3933f0698a1aae4"
B199 = "73eb93f96a7ff7ba9066bd473f1abccc828e457e"
git = lambda *a: subprocess.check_output(["git", "-c", "core.longpaths=true", *a], cwd=ROOT)
sha = lambda b: hashlib.sha256(b).hexdigest()
assert not git("status", "--porcelain").strip()
assert git("rev-parse", "HEAD").decode().strip() == git("rev-parse", "origin/main").decode().strip() == BASE
checkpoint = json.loads((F / "issue73-supported-comment-60-07b940e6fa74.json").read_bytes())
assert checkpoint["head"] == BASE and checkpoint["author"] == "stop-cran"
assert checkpoint["url"].endswith("7433748465")
ledger = json.loads(git("show", BASE + ":docs/n1-sources/issue-073-spelling-cues.json"))
assert ledger["runtimePublished"] and ledger["status"] == "published and verified"
assert ledger["baseCommit"] == B199
reviewed = ledger["reviewedSnapshot"]
assert reviewed == "1a6dd734e8ab53a38d227ee36e80af6098bbb155"
assert ledger["publication"]["commit"] == "74dc8d81944ecc1fcbfccae3a4b06d00d35ae56c"
chain = git("rev-list", "--reverse", B199 + ".." + BASE).decode().splitlines()
assert chain == [reviewed, ledger["publication"]["commit"], BASE]
assert not git("diff", "--name-only", reviewed, BASE, "--", "manifest.json", "kanji",
               "words", "strokes", "articles", "tools", "docs/content-format.md").strip()
for tree in ("kanji", "strokes", "articles", "docs/n1-sources/source-index.json",
             "docs/n1-sources/baseline-word-candidates.json"):
    assert git("rev-parse", B199 + ":" + tree) == git("rev-parse", BASE + ":" + tree), tree
verification = json.loads((F / ("issue73-supported-verified-" + BASE[:12] + ".json")).read_bytes())
receipt = json.loads(Path(verification["receipt"]).read_bytes())
assert receipt["commit"] == BASE and receipt["verifiedRuntimeHashes"] == 11189
assert receipt["manifestSha256"] == ledger["manifestSha256"]
assert receipt["packages"]["verifiedPublicDownload"]
for revision in (ledger["publication"]["commit"], BASE):
    identities = json.loads((F / ("issue73-supported-github-identities-" + revision[:12] + ".json")).read_bytes())
    assert all(r["verified"] and r["reason"] == "valid" and
               r["authorLogin"] == r["committerLogin"] == "stop-cran" for r in identities["commits"])

source = (F / "b176_candidates.py").read_text("utf-8").replace("b176", "b200").replace("B176", "B200")
for old, new in (
    ("2669fda9206efe12aac2e969ec122f90425c28d1", BASE),
    ("batch-175-progress", "batch-199-progress"),
    ("len(absent) == 450", "len(absent) == 210"),
    ("len(joyo) == 255", "len(joyo) == 15"),
    ('"publishedAdditions": 778', '"publishedAdditions": 1018'),
    ('"undelivered": 450', '"undelivered": 210'),
    ('"joyoRemaining": 255', '"joyoRemaining": 15'),
):
    assert source.count(old) == 1, old
    source = source.replace(old, new)
exec(compile(source, str(F / "b200-candidates-effective.py"), "exec"))
assert "".join(members) == "韻須頑頒頻顧餓駆駒騎"
proof = {
    "baseCommit": BASE, "acceptedN1Boundary": B199, "maintenanceChain": chain,
    "checkpoint": checkpoint["url"], "maintenanceReceiptSha256": sha(Path(verification["receipt"]).read_bytes()),
    "candidateFiles": {name: sha((F / name).read_bytes()) for name in
                       ("b200-selection-candidates.json", "b200-candidates.json", "b200-family-reuse-candidates.json")},
    "limits": "Lookup-only staging after verified maintenance. No draft membership, learner content, semantic coverage or review approval."
}
path = F / "b200-selection-proof.json"
assert not path.exists()
path.write_text(json.dumps(proof, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
