"""Archive only the approved, read-back-confirmed B209 checkpoint evidence."""
from pathlib import Path
import hashlib
import json
import subprocess
import sys

F, ROOT = Path(__file__).parent, Path.cwd()
sha = lambda raw: hashlib.sha256(raw).hexdigest()
load = lambda path: json.loads(path.read_bytes())
encode = lambda value: (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode()
assert sys.argv[1:] in (["--check"], ["--write"])
acceptance_path = F / "b209-checkpoint-review-acceptance.json"
accepted = load(acceptance_path)
receipt = load(F / "b209-issue-receipt.json")
assert accepted["approved"] and not accepted["openFindings"] and receipt["readBackConfirmed"]
assert sha(acceptance_path.read_bytes()) == receipt["reviewAcceptanceSha256"]
assert receipt["receiptCommit"] == accepted["snapshot"]
assert receipt["bodySha256"] == accepted["draftSha256"]
assert not subprocess.check_output(["git", "status", "--porcelain"]).strip()
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == accepted["snapshot"]
destination = ROOT / "docs" / "n1-reviews" / "batch-209-publication" / "checkpoint-review"
assert not destination.exists()
artifacts, origins = {".gitattributes": b"** -text\n"}, {}


def add(name, path, expected=None):
    raw = path.read_bytes()
    assert expected is None or sha(raw) == expected, str(path)
    assert name not in artifacts
    artifacts[name] = raw
    origins[name] = {"source": path.relative_to(F).as_posix(), "sha256": sha(raw)}


for row in accepted["packets"]:
    packet = F / row["folder"]
    assert sha((packet / "inventory.json").read_bytes()) == row["inventorySha256"]
    for item, entry in load(packet / "inventory.json").items():
        add(row["label"] + "/" + item, packet / item, entry["sha256"])
    add(row["label"] + "/inventory.json", packet / "inventory.json")
for row in accepted["reviewStages"]:
    path = F / row["receipt"]
    record = load(path)
    prefix = "reviews/" + row["stage"]
    add(prefix + "/receipt.json", path, row["receiptSha256"])
    for number, report in enumerate(record["reports"], 1):
        add(prefix + f"/report-{number}.md",
            path.parent / f"{row['facet']}-report-{number}.md", report["sha256"])
    add(prefix + "/boundary.json", F / row["boundary"], record["launchBoundarySha256"])
for name, source in (
    ("acceptance.json", acceptance_path),
    ("issue-comment.md", F / "b209-issue-comment.md"),
    ("issue-receipt.json", F / "b209-issue-receipt.json"),
    ("writer-adjudication.json", F / "b209-checkpoint-adjudication.json"),
    ("document-scorecard.json", F / "b209-checkpoint-document-scorecard.json"),
    ("readability.txt", F / "b209-checkpoint-readability.txt"),
):
    add(name, source)
assert sha(artifacts["issue-comment.md"]) == receipt["bodySha256"]
for path in sorted((F / "b209-checkpoint-render").iterdir()):
    assert path.is_file()
    add("render/" + path.name, path)
for name in (
    "b209_make_checkpoint.py", "b209_checkpoint_review_receipt.py",
    "b209_accept_checkpoint.py", "b209_checkpoint_render.py",
    "b209-checkpoint-render-effective.py", "b209_checkpoint_score.py",
    "b209_post_checkpoint.py", "b209-post-checkpoint-effective.py",
    "b209_archive_checkpoint.py", "b209_publish_checkpoint_archive.py",
):
    add("author/" + name, F / name)
artifacts["provenance.json"] = encode({
    "kind": "public-checkpoint-editorial-review", "batch": 209,
    "contentSnapshot": accepted["contentCommit"], "receiptSnapshot": accepted["snapshot"],
    "postedComment": receipt["url"], "bodySha256": receipt["bodySha256"],
    "modelsAndReadCoverage": accepted["reviews"], "reviewStages": accepted["reviewStages"],
    "serialIntervals": accepted["reviewIntervals"], "scope": accepted["reviewLimits"],
    "findings": accepted["findings"], "optional": accepted["optional"], "origins": origins,
    "limits": "Byte custody/read-back are not comprehension. Original reports and draft remain unchanged. "
              "Private events, hidden reasoning and credentials are not archived.",
})
artifacts["inventory.json"] = encode({
    "receiptSnapshot": accepted["snapshot"], "postedComment": receipt["url"],
    "files": {name: {"sha256": sha(raw), "bytes": len(raw)} for name, raw in artifacts.items()},
    "limits": "Excludes this inventory. Contributor-only evidence; runtime unchanged.",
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
