"""Check additive custody now; seal only after actual final review acceptance."""
from pathlib import Path
import hashlib
import json
import subprocess
import sys

F, ROOT = Path(__file__).parent, Path.cwd()
sha = lambda raw: hashlib.sha256(raw).hexdigest()
encode = lambda value: (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode()
assert sys.argv[1:] in (["--check"], ["--seal"])
sealing = sys.argv[1] == "--seal"
initial_path = F / "b209-initial-custody.json"
assert sha(initial_path.read_bytes()) == "c426e33972acde1bc4e49f46757c94f906729ea56311c3b2e959da745b4e6aad"
plan = json.loads(initial_path.read_bytes())
entries, raw_map = plan["files"], plan["rawInputMap"]
excluded = plan["excludedGeneratedOrPublisherPayloads"]
assert len(entries) == 891 and plan["packetFiles"] == 345 and len(raw_map) == 546
for row in entries.values():
    assert sha((F / row["source"]).read_bytes()) == row["sha256"], row["source"]
head = subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip()
assert not subprocess.check_output(["git", "status", "--porcelain"]).strip()
acceptance_path = F / "b209-acceptance.json"
if sealing:
    acceptance = json.loads(acceptance_path.read_bytes())
    assert acceptance["snapshot"] == acceptance["integratedSnapshot"] == head
    assert acceptance["actionableOpenFindings"] == acceptance["pendingReportClarifications"] == []
    assert acceptance["reviewsAccepted"] == ["correctness", "consistency", "comprehensibility"]
    assert acceptance["codeIntegrationVerdict"] == "CLEAN"
    routing = {
        "phase": "Content-review acceptance; publication and public checkpoint review remain separate.",
        "initialSnapshot": acceptance["initialSnapshot"],
        "learnerReviewedSnapshot": acceptance["learnerReviewedSnapshot"],
        "codeReviewedSnapshot": head,
        "contentVersion": acceptance["contentVersion"], "acceptanceSha256": sha(acceptance_path.read_bytes()),
        "reviewers": {
            facet: {
                "sessionId": json.loads((F / stages["initial"]["path"]).read_bytes())["sessionId"],
                "actualResponseAndUsageModel": acceptance["actualResponseAndUsageModels"][facet],
                "family": acceptance["modelFamilies"][facet], "receipts": stages,
                "responseCounts": acceptance["responseCounts"][facet],
                "usageCounts": acceptance["usageCounts"][facet],
                "status": "Original reviewer finished the assigned confirmation stages; App idle observed.",
            } for facet, stages in acceptance["receipts"].items()
        },
        "execution": acceptance["execution"], "runtimePublished": False,
    }
    routing_path = F / "b209-review-routing-final.json"
    if routing_path.exists():
        assert routing_path.read_bytes() == encode(routing)
    else:
        routing_path.write_bytes(encode(routing))


def track(path):
    path = path.resolve()
    assert path.is_relative_to(F.resolve()) and path.is_file()
    name = path.relative_to(F.resolve()).as_posix()
    raw = path.read_bytes()
    digest = sha(raw)
    generated = path.suffix in {".bin", ".jar", ".zip", ".class"} or path.name.endswith("-input.tsv")
    publisher_image = name.startswith("b209-publisher-glyph/")
    if generated or publisher_image:
        if name in excluded:
            assert excluded[name]["sha256"] == digest, name
        else:
            excluded[name] = {
                "sha256": digest, "bytes": len(raw),
                "disposition": "Publisher image stays local." if publisher_image else
                "Generated payload omitted; its checksum, generator and source bindings are retained.",
            }
    elif name in raw_map:
        assert raw_map[name]["sha256"] == digest, name
    else:
        assert path.suffix in {".json", ".txt", ".py", ".kt", ".tsv", ".xml", ".md",
                               ".log", ".html", ".png", ".svg", ".diff"} or path.name == "LICENSE", name
        target = f"evidence/raw/{len(raw_map) + 1:04d}-{path.name}"
        assert target not in entries
        entries[target] = {"source": name, "sha256": digest, "bytes": len(raw)}
        raw_map[name] = {"archive": target, "sha256": digest}


folders = {"b209-guard-counterexamples", "b209-kei-guard-counterexamples"}
for pattern in ("b209-confirmation-*", "b209-code-confirmation-*", "b209-native-*", "b209-review-*",
                "b209-draft-*", "b209-author-checks-*", "b209-gates-*"):
    folders.update(path.name for path in F.glob(pattern)
                   if path.is_dir() and path.name != "b209-review-runs")
for name in sorted(folders):
    folder = F / name
    assert folder.is_dir(), name
    for path in sorted(path for path in folder.rglob("*") if path.is_file()):
        track(path)
for pattern in ("b209*.json", "b209*.txt", "b209*.py", "b209*.kt"):
    for path in sorted(F.glob(pattern)):
        if path.name != "b209-corrected-custody.json":
            track(path)
for name in ("b188_ci_run.py", "b171_manifest_evidence.py"):
    track(F / name)
if sealing:
    for facet, stages in acceptance["receipts"].items():
        for refs in stages.values():
            path = F / refs["path"]
            assert sha(path.read_bytes()) == refs["sha256"]
            record = json.loads(path.read_bytes())
            for number, row in enumerate(record["reports"], 1):
                assert sha((path.parent / f"report-{number}.md").read_bytes()) == row["sha256"]
assert len(entries) == plan["packetFiles"] + len(raw_map)
destination = ROOT / "docs" / "n1-reviews" / "batch-209-closure"
longest = max(len(str(destination.joinpath(*name.split("/")))) for name in entries)
assert longest < 260
if sealing:
    plan.update(
        initialSnapshot=plan["snapshot"], initialContentVersion=plan["contentVersion"],
        snapshot=head, contentVersion=acceptance["contentVersion"],
        learnerReviewedSnapshot=acceptance["learnerReviewedSnapshot"],
        integratedSnapshot=acceptance["integratedSnapshot"],
        initialAuthorPlanSha256=sha(initial_path.read_bytes()), acceptanceSha256=sha(acceptance_path.read_bytes()),
        payloadBytes=sum(row["bytes"] for row in entries.values()), longestPlannedAbsolutePath=longest,
        limits="Additive custody preserves all891 initial artifacts, the actual corrections, original failed witnesses and superseded author rulings. Original reviews are copied separately to named report paths. Generated binaries and proprietary publisher images stay local. No private transcript, hidden reasoning or full proprietary publisher page is included. Custody is not comprehension, another review or delivery.",
    )
    target = F / "b209-corrected-custody.json"
    assert not target.exists()
    target.write_bytes(encode(plan))
print(json.dumps({"mode": sys.argv[1], "head": head, "plannedFiles": len(entries),
                  "addedFiles": len(entries) - 891, "packetFiles": plan["packetFiles"],
                  "excludedPayloads": len(excluded),
                  "payloadBytes": sum(row["bytes"] for row in entries.values()),
                  "longestAbsolutePath": longest, "sealed": sealing}))
