"""Reconcile accepted B200 delivery before staging the final five Joyo candidates."""
from pathlib import Path
import hashlib
import json
import subprocess

F, ROOT = Path(__file__).parent, Path.cwd()
BASE = "20a0dc460f0ec0c8fcc42fc3c99fa2508023edc3"
CONTENT = "c8f5e70646dfe1a6bdab4a545e7077731e171ff5"
git = lambda *a: subprocess.check_output(["git", "-c", "core.longpaths=true", *a], cwd=ROOT)
sha = lambda b: hashlib.sha256(b).hexdigest()
assert not git("status", "--porcelain").strip()
assert git("rev-parse", "HEAD").decode().strip() == git("rev-parse", "origin/main").decode().strip() == BASE
checkpoint = json.loads((F / "b200-checkpoint-20a0dc460f0e.json").read_bytes())
assert checkpoint["commit"] == BASE and checkpoint["account"] == "stop-cran"
assert checkpoint["commentId"] == 7436582701
ledger = json.loads(git("show", BASE + ":docs/n1-sources/batch-200-progress.json"))
assert ledger["runtimePublished"] and "".join(ledger["published"]) == "韻須頑頒頻顧餓駆駒騎"
assert ledger["publication"]["commit"] == CONTENT
assert not git("diff", "--name-only", CONTENT, BASE, "--", "manifest.json", "kanji",
               "words", "strokes", "articles", "tools").strip()
verification = json.loads((F / ("b200-verified-" + BASE[:12] + ".json")).read_bytes())
receipt = json.loads(Path(verification["receipt"]).read_bytes())
assert receipt["commit"] == BASE and receipt["verifiedRuntimeHashes"] == 11225
assert receipt["manifestSha256"] == sha(git("show", BASE + ":manifest.json"))
assert receipt["packages"]["verifiedPublicDownload"] and receipt["packages"]["verifiedAfterUpload"]
for revision in (CONTENT, BASE):
    identities = json.loads((F / ("b200-github-identities-" + revision[:12] + ".json")).read_bytes())
    assert all(r["verified"] and r["reason"] == "valid" and
               r["authorLogin"] == r["committerLogin"] == "stop-cran" for r in identities["commits"])

source = (F / "b176_candidates.py").read_text("utf-8").replace("b176", "b201").replace("B176", "B201")
for old, new in (
    ("2669fda9206efe12aac2e969ec122f90425c28d1", BASE),
    ("batch-175-progress", "batch-200-progress"),
    ("len(absent) == 450", "len(absent) == 200"),
    ("len(joyo) == 255", "len(joyo) == 5"),
    ('"publishedAdditions": 778', '"publishedAdditions": 1028'),
    ('"undelivered": 450', '"undelivered": 200'),
    ('"joyoRemaining": 255', '"joyoRemaining": 5'),
    ('"nextJoyoCandidates": joyo[:10]', '"nextJoyoCandidates": joyo[:5]'),
):
    assert source.count(old) == 1, old
    source = source.replace(old, new)
exec(compile(source, str(F / "b201-candidates-effective.py"), "exec"))
assert "".join(members) == "騰髄魂麗麻"
proof = {
    "baseCommit": BASE,
    "acceptedContentBoundary": CONTENT,
    "checkpoint": checkpoint["url"],
    "receiptSha256": sha(Path(verification["receipt"]).read_bytes()),
    "candidateFiles": {name: sha((F / name).read_bytes()) for name in
                       ("b201-selection-candidates.json", "b201-candidates.json", "b201-family-reuse-candidates.json")},
    "ruling": "Use a five-row final Joyo batch rather than mixing in uninspected name-use rows. This preserves source order and the bounded single-writer process.",
    "limits": "Lookup-only staging after verified publication. No draft membership, learner content, semantic coverage or review approval."
}
path = F / "b201-selection-proof.json"
assert not path.exists()
path.write_text(json.dumps(proof, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
