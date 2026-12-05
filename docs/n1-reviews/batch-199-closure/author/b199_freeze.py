"""Freeze the signed B199 candidate, including explicit failed-diagnostic limits."""
import hashlib
import json
import subprocess
from pathlib import Path

files = Path(__file__).parent
snapshot = "a889f372d60b56792c7d8e768c6448e7d799aaf5"
digest = lambda data: hashlib.sha256(data).hexdigest()


def git(*args):
    return subprocess.check_output(["git", "-c", "core.quotepath=false", *args])


assert git("rev-parse", "HEAD").decode().strip() == snapshot
assert not git("status", "--porcelain").strip()
capture = json.loads((files / "b199-author-draft-overlap-corrected.json").read_bytes())
assert git("rev-parse", "HEAD^").decode().strip() == capture["baseCommit"]
assert len(capture["files"]) == 55
for name, expected in capture["files"].items():
    assert digest(git("show", snapshot + ":" + name)) == expected, name
signature = git("log", "-1", "--format=%H %G? %GK %ce").decode().strip()
assert signature == snapshot + " G 9D94B9D311BD26A7 stop-cran@list.ru", signature

bound, counts = {}, {}
for kind in ("packet", "mechanical"):
    directory = files / f"b199-{kind}-{snapshot[:12]}"
    inventory = json.loads((directory / "inventory.json").read_bytes())
    assert set(inventory) == {path.name for path in directory.iterdir()} - {"inventory.json"}
    for name, row in inventory.items():
        raw = (directory / name).read_bytes()
        assert len(raw) == row["bytes"] and len(raw) <= 17000, name
        assert digest(raw) == row["sha256"], name
    counts[kind] = len(inventory)
    bound[(directory / "inventory.json").relative_to(files).as_posix()] = digest(
        (directory / "inventory.json").read_bytes())
assert counts == {"packet": 113, "mechanical": 177}
binding = json.loads((files / "b199-evidence/author-final-binding.json").read_bytes())
assert binding["snapshot"] == snapshot
for name, expected in binding["proofSha256"].items():
    assert digest((files / name).read_bytes()) == expected, name
    bound[name] = expected
for name in (
    "b199-author-draft-overlap-corrected.json", "b199-evidence/author-final-binding.json",
    "b199-document-round-0.json", "b199-document-round-1.json", "b199-document-round-2.json",
    "b199-local-draft-a889f372d60b.json", "b199-label-delta/inventory.json",
    "b199-proofs-author-final/b199-meaning-regressions.json",
    "b199_review_receipt.py", "b198_review_receipt.py", "b193_review_receipt.py",
):
    bound[name] = digest((files / name).read_bytes())
for name in ("b199-render-author-final", "b199-scroll-author-final"):
    for image in sorted((files / name).glob("*.png")):
        bound[image.relative_to(files).as_posix()] = digest(image.read_bytes())
score = json.loads((files / "b199-document-round-2.json").read_bytes())
scores = [row["score"] for row in score["dimensions"]]
assert len(scores) == 10 and sum(scores) / len(scores) == score["average"] == 4.55
assert min(scores) >= 4
assert score["snapshot"] == snapshot and score["contentVersion"] == capture["contentVersion"]
gates = json.loads((files / "b199-gates-candidate/results.json").read_bytes())
assert gates["lint"] == gates["reading_options"] == 1
assert all(value == 0 for key, value in gates.items() if key not in {"lint", "reading_options"})
assert json.loads((files / "b199-unguarded-meaning.json").read_bytes())["snapshot"] == snapshot
receipt = {
    "snapshot": snapshot, "baseCommit": capture["baseCommit"],
    "contentVersion": capture["contentVersion"], "localSignature": signature,
    "committedCapturedFiles": 55, "commonPacketFiles": counts["packet"],
    "mechanicalPacketFiles": counts["mechanical"], "sha256": bound,
    "rawGates": gates, "authorAverage": score["average"],
    "publication": False, "independentReview": "Pending",
    "limits": score["unresolved"] + score["unverifiedClaims"],
}
out = files / f"b199-freeze-{snapshot[:12]}.json"
assert not out.exists(), "Preserve the previous freeze receipt"
out.write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n", "utf-8")
print(json.dumps({
    "snapshot": snapshot, "capturedBlobsVerified": 55,
    "packetFilesVerified": sum(counts.values()), "boundEvidenceFiles": len(bound),
    "rawReadingOptions": gates["reading_options"], "rawLint": gates["lint"],
    "independentReview": "Pending", "publication": False,
}))
