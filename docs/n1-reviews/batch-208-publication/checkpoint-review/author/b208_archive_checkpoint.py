"""Archive the exact reviewed and read-back-confirmed B208 checkpoint."""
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
acceptance_path = F / "b208-checkpoint-review-acceptance.json"
accepted = load(acceptance_path)
receipt = load(F / "b208-issue-receipt.json")
assert accepted["approved"] and not accepted["openFindings"] and receipt["readBackConfirmed"]
assert sha(acceptance_path.read_bytes()) == receipt["reviewAcceptanceSha256"]
assert receipt["receiptCommit"] == accepted["snapshot"]
assert receipt["bodySha256"] == accepted["draftSha256"]
assert not subprocess.check_output(["git", "status", "--porcelain"]).strip()
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == accepted["snapshot"]
destination = ROOT / "docs" / "n1-reviews" / "batch-208-publication" / "checkpoint-review"
assert not destination.exists()
artifacts, origins = {".gitattributes": b"** -text\n"}, {}


def add(name, path, expected=None):
    raw = path.read_bytes()
    assert expected is None or sha(raw) == expected, str(path)
    assert name not in artifacts
    artifacts[name] = raw
    origins[name] = {"source": path.relative_to(F).as_posix(), "sha256": sha(raw)}


for label, name in (
    ("packet-original", "b208-checkpoint-review-" + accepted["snapshot"][:12]),
    ("packet-v2", "b208-checkpoint-review-" + accepted["snapshot"][:12] + "-v2"),
    ("packet-final", "b208-checkpoint-review-" + accepted["snapshot"][:12] + "-v3"),
    ("packet-confirmation", "b208-checkpoint-correction-" + accepted["snapshot"][:12]),
    ("packet-clarity-confirmation", "b208-checkpoint-clarity-correction-" + accepted["snapshot"][:12]),
):
    packet = F / name
    for item, row in load(packet / "inventory.json").items():
        add(label + "/" + item, packet / item, row["sha256"])
    add(label + "/inventory.json", packet / "inventory.json")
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
    ("issue-comment.md", F / "b208-issue-comment.md"),
    ("issue-receipt.json", F / "b208-issue-receipt.json"),
    ("correction.json", F / "b208-checkpoint-correction.json"),
    ("clarity-implementation.json", F / "b208-checkpoint-clarity-implementation.json"),
    ("clarity-correction.json", F / "b208-checkpoint-clarity-correction.json"),
    ("document-original.json", F / "b208-checkpoint-document-scorecard.json"),
    ("document-v2.json", F / "b208-checkpoint-document-scorecard-v2.json"),
    ("document-final.json", F / "b208-checkpoint-document-scorecard-v3.json"),
    ("readability-original.txt", F / "b208-checkpoint-readability.txt"),
    ("readability-v2.txt", F / "b208-checkpoint-readability-v2.txt"),
    ("readability-final.txt", F / "b208-checkpoint-readability-v3.txt"),
):
    add(name, source)
assert sha(artifacts["issue-comment.md"]) == receipt["bodySha256"]
for label, folder in (("render-original", "b208-checkpoint-render"),
                      ("render-v2", "b208-checkpoint-render-v2"),
                      ("render-final", "b208-checkpoint-render-v3")):
    for path in sorted((F / folder).iterdir()):
        assert path.is_file()
        add(label + "/" + path.name, path)
for name in (
    "b208_make_checkpoint.py", "b208_revise_checkpoint.py", "b208_clarify_checkpoint.py",
    "b208_checkpoint_review_receipt.py", "b208_checkpoint_confirm_receipt.py",
    "b208_checkpoint_c3_receipt.py", "b208_checkpoint_clarity_receipt.py", "b208_accept_checkpoint.py",
    "b208_checkpoint_render.py", "b208_checkpoint_render_v2.py",
    "b208-checkpoint-render-v2-effective.py", "b208_checkpoint_score.py",
    "b208_checkpoint_render_v3.py", "b208-checkpoint-render-v3-effective.py",
    "b208_checkpoint_score_v2.py", "b208_checkpoint_score_v3.py", "b208_post_checkpoint.py",
    "b208-post-checkpoint-effective.py", "b208_archive_checkpoint.py",
    "b208_publish_checkpoint_archive.py",
):
    add("author/" + name, F / name)
artifacts["provenance.json"] = encode({
    "kind": "public-checkpoint-editorial-review", "batch": 208,
    "contentSnapshot": accepted["contentCommit"], "receiptSnapshot": accepted["snapshot"],
    "postedComment": receipt["url"], "bodySha256": receipt["bodySha256"],
    "modelsAndReadCoverage": accepted["reviews"], "reviewStages": accepted["reviewStages"],
    "serialIntervals": accepted["reviewIntervals"], "scope": accepted["reviewLimits"],
    "findings": accepted["findings"], "optional": accepted["optional"], "origins": origins,
    "limits": "Byte custody and read-back confirmation, not comprehension. Original reports and drafts remain unchanged. No private events or hidden reasoning are archived.",
})
artifacts["inventory.json"] = encode({
    "receiptSnapshot": accepted["snapshot"], "postedComment": receipt["url"],
    "files": {name: {"sha256": sha(raw), "bytes": len(raw)} for name, raw in artifacts.items()},
    "limits": "Excludes this self-describing inventory. Contributor-only evidence; runtime unchanged.",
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
