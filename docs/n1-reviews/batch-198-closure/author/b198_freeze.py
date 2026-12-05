"""Verify and bind the local signed B198 candidate and its immutable review inputs."""
import hashlib
import json
import subprocess
from pathlib import Path

files = Path(__file__).parent
snapshot = "181eda62b441b4be3b8df5c191a7a81acfed2cc5"
digest = lambda data: hashlib.sha256(data).hexdigest()


def git(*args):
    return subprocess.check_output(["git", "-c", "core.quotepath=false", *args])


assert git("rev-parse", "HEAD").decode().strip() == snapshot
assert not git("status", "--porcelain").strip()
capture = json.loads((files / "b198-author-draft-author-round-1.json").read_bytes())
assert git("rev-parse", "HEAD^").decode().strip() == capture["baseCommit"]
assert len(capture["files"]) == 54
for name, expected in capture["files"].items():
    assert digest(git("show", snapshot + ":" + name)) == expected, name
signature = git("log", "-1", "--format=%H %G? %GK %ce").decode().strip()
assert signature == snapshot + " G 9D94B9D311BD26A7 stop-cran@list.ru", signature

bound = {}
for kind in ("packet", "mechanical"):
    directory = files / f"b198-{kind}-{snapshot[:12]}"
    inventory = json.loads((directory / "inventory.json").read_bytes())
    assert set(inventory) == {p.name for p in directory.iterdir()} - {"inventory.json"}
    for name, row in inventory.items():
        raw = (directory / name).read_bytes()
        assert len(raw) == row["bytes"] and len(raw) <= 17000, name
        assert digest(raw) == row["sha256"], name
    bound[str(directory.relative_to(files) / "inventory.json")] = digest(
        (directory / "inventory.json").read_bytes())

binding = json.loads((files / "b198-evidence" / "author-final-binding.json").read_bytes())
for name, expected in binding["proofSha256"].items():
    assert digest((files / name).read_bytes()) == expected, name
    bound[name] = expected
for name in (
    "b198-author-draft-author-round-1.json",
    "b198-evidence/author-final-binding.json",
    "b198-document-round-0.json",
    "b198-document-round-1.json",
    "b198-local-draft-181eda62b441.json",
    "b198-unguarded-meaning.json",
    "b198-sickle-modeled-labels.txt",
    "b198-new-word-modeled-labels.txt",
    "b198-manifest-181eda62b441.json",
    "b198-package-check-181eda62b441.txt",
    "b198_review_receipt.py",
    "b193_review_receipt.py",
):
    bound[name] = digest((files / name).read_bytes())
for directory in ("b198-render-author-round-1", "b198-scroll-author-round-1"):
    for image in sorted((files / directory).glob("*.png")):
        bound[str(image.relative_to(files))] = digest(image.read_bytes())

score = json.loads((files / "b198-document-round-1.json").read_bytes())
scores = [row["score"] for row in score["dimensions"]]
assert len(scores) == 10 and sum(scores) / len(scores) == score["average"] == 4.5
assert min(scores) >= 4
assert score["snapshot"] == snapshot and score["contentVersion"] == capture["contentVersion"]
gates = json.loads((files / "b198-gates-author-round-1" / "results.json").read_bytes())
assert gates["lint"] == 1
assert all(value == 0 for key, value in gates.items() if key != "lint")
unguarded = json.loads((files / "b198-unguarded-meaning.json").read_bytes())
assert unguarded["snapshot"] == snapshot

receipt = {
    "snapshot": snapshot,
    "baseCommit": capture["baseCommit"],
    "contentVersion": capture["contentVersion"],
    "localSignature": signature,
    "committedCapturedFiles": 54,
    "commonPacketFiles": 110,
    "mechanicalPacketFiles": 192,
    "sha256": bound,
    "rawGates": gates,
    "authorAverage": score["average"],
    "publication": False,
    "independentReview": "Pending",
    "limits": score["limits"],
}
out = files / f"b198-freeze-{snapshot[:12]}.json"
assert not out.exists(), "Preserve the previous freeze receipt"
out.write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n", "utf-8")
print(json.dumps({
    "snapshot": snapshot, "capturedBlobsVerified": 54,
    "packetFilesVerified": 302, "boundEvidenceFiles": len(bound),
    "rawLint": gates["lint"], "independentReview": "Pending", "publication": False,
}))
