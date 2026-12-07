"""Preserve the exact reviewed/post-confirmed B207 checkpoint without runtime edits."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

F, ROOT = Path(__file__).parent, Path.cwd()
sha = lambda raw: hashlib.sha256(raw).hexdigest()
load = lambda path: json.loads(path.read_bytes())
encode = lambda value: (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode()
assert sys.argv[1:] in (["--check"], ["--write"])
acceptance_path = F / "b207-checkpoint-review-acceptance.json"
accepted = load(acceptance_path)
receipt = load(F / "b207-issue-receipt.json")
assert accepted["approved"] and not accepted["openFindings"] and receipt["readBackConfirmed"]
assert sha(acceptance_path.read_bytes()) == receipt["reviewAcceptanceSha256"]
assert receipt["receiptCommit"] == accepted["snapshot"]
assert receipt["bodySha256"] == accepted["draftSha256"]
assert not subprocess.check_output(["git", "status", "--porcelain"]).strip()
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == accepted["snapshot"]
packet = F / ("b207-checkpoint-review-" + accepted["snapshot"][:12])
destination = ROOT / "docs" / "n1-reviews" / "batch-207-publication" / "checkpoint-review"
assert not destination.exists()
artifacts = {".gitattributes": b"** -text\n"}
origins = {}


def add(name, path, expected=None):
    raw = path.read_bytes()
    assert expected is None or sha(raw) == expected, str(path)
    assert name not in artifacts
    artifacts[name] = raw
    origins[name] = {"source": path.relative_to(F).as_posix(), "sha256": sha(raw)}


for name, row in load(packet / "inventory.json").items():
    add("packet/" + name, packet / name, row["sha256"])
add("packet/inventory.json", packet / "inventory.json")
for row in accepted["reviews"]:
    path = F / row["receipt"]
    record = load(path)
    facet = row["facet"]
    add(f"reviews/{facet}-receipt.json", path, row["receiptSha256"])
    for number, report in enumerate(record["reports"], 1):
        add(f"reviews/{facet}-report-{number}.md",
            path.parent / f"{facet}-report-{number}.md", report["sha256"])
    add(f"reviews/{facet}-boundary.json", F / f"b207-checkpoint-launch-{facet}.json",
        record["launchBoundarySha256"])
for name, source in (
    ("acceptance.json", acceptance_path),
    ("issue-comment.md", F / "b207-issue-comment.md"),
    ("issue-receipt.json", F / "b207-issue-receipt.json"),
    ("citation-verification.json", F / "b207-checkpoint-citation-verification.json"),
):
    add(name, source)
assert sha(artifacts["issue-comment.md"]) == receipt["bodySha256"]
for name in (
    "b207_make_checkpoint.py", "b207-checkpoint-preparation-effective.py",
    "b207_checkpoint_review_receipt.py", "b207_accept_checkpoint.py",
    "b207_post_checkpoint.py", "b207-post-checkpoint-effective.py",
    "b207_archive_checkpoint.py",
):
    add("author/" + name, F / name)
artifacts["provenance.json"] = encode({
    "kind": "public-checkpoint-editorial-review", "batch": 207,
    "contentSnapshot": accepted["contentCommit"], "receiptSnapshot": accepted["snapshot"],
    "postedComment": receipt["url"], "bodySha256": receipt["bodySha256"],
    "modelsAndReadCoverage": accepted["reviews"], "serialIntervals": accepted["reviewIntervals"],
    "scope": "Two editorial facets on the same unchanged final draft; no new learner-content review.",
    "optional": accepted["optional"], "citationVerification": accepted["citationVerification"],
    "reviewLimits": accepted["reviewLimits"], "origins": origins,
    "limits": "Byte custody and read-back confirmation, not comprehension. Original reports remain unchanged; the inventory line-count slip is corrected separately. No private events or hidden reasoning are archived.",
})
artifacts["inventory.json"] = encode({
    "receiptSnapshot": accepted["snapshot"], "postedComment": receipt["url"],
    "files": {name: {"sha256": sha(raw), "bytes": len(raw)} for name, raw in artifacts.items()},
    "limits": "Excludes this self-describing inventory. Contributor-only evidence; runtime is unchanged.",
})
longest = max(len(str(destination.joinpath(*name.split("/")))) for name in artifacts)
assert longest < 260
if sys.argv[1] == "--write":
    for name, raw in artifacts.items():
        path = destination.joinpath(*name.split("/"))
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(raw)
        assert path.read_bytes() == raw
print(json.dumps({"mode": sys.argv[1], "artifacts": len(artifacts),
                  "bytes": sum(map(len, artifacts.values())), "longestAbsolutePath": longest,
                  "commentUrl": receipt["url"], "runtimeChanged": False}))
