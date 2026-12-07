"""Extend the initial evidence without replacing failed or superseded B208 stages."""
from pathlib import Path
import hashlib
import json

F, ROOT = Path(__file__).parent, Path.cwd()
sha = lambda raw: hashlib.sha256(raw).hexdigest()
encode = lambda value: (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode()
initial_path = F / "b208-initial-custody.json"
assert sha(initial_path.read_bytes()) == "7332601f6e1dfb942ba2d162a6d22831ba35377c3fcea191ccb16004448c3917"
plan = json.loads(initial_path.read_bytes())
entries, raw_map = plan["files"], plan["rawInputMap"]
excluded = plan["excludedGeneratedOrPublisherPayloads"]
assert len(entries) == 1258 and plan["packetFiles"] == 306 and len(raw_map) == 952
for row in entries.values():
    assert sha((F / row["source"]).read_bytes()) == row["sha256"], row["source"]
acceptance_path = F / "b208-acceptance.json"
acceptance = json.loads(acceptance_path.read_bytes())
assert acceptance["snapshot"] == "905d3f665706fcb7c2172ce1d04af9e6022f32f0"
assert acceptance["actionableOpenFindings"] == acceptance["pendingReportClarifications"] == []


def track(path):
    path = path.resolve()
    assert path.is_relative_to(F.resolve()) and path.is_file()
    name = path.relative_to(F.resolve()).as_posix()
    raw = path.read_bytes()
    digest = sha(raw)
    generated = path.suffix in {".bin", ".jar", ".zip", ".class"} or path.name.endswith("-input.tsv")
    publisher_image = name.startswith("b208-publisher-glyph/")
    if generated or publisher_image:
        if name in excluded:
            assert excluded[name]["sha256"] == digest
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


routing = {
    "phase": "Content-review acceptance; publication and public checkpoint review remain separate.",
    "initialSnapshot": acceptance["initialSnapshot"], "learnerReviewedSnapshot": acceptance["snapshot"],
    "contentVersion": acceptance["contentVersion"], "acceptanceSha256": sha(acceptance_path.read_bytes()),
    "reviewers": {
        facet: {
            "sessionId": json.loads((F / stages["initial"]["path"]).read_bytes())["sessionId"],
            "actualResponseAndUsageModel": acceptance["actualResponseAndUsageModels"][facet],
            "family": acceptance["modelFamilies"][facet], "receipts": stages,
            "responseCounts": acceptance["responseCounts"][facet],
            "usageCounts": acceptance["usageCounts"][facet],
            "status": "Original reviewer finished final content confirmation; App idle observed.",
        } for facet, stages in acceptance["receipts"].items()
    },
    "execution": acceptance["execution"], "runtimePublished": False,
}
routing_path = F / "b208-review-routing-final.json"
if routing_path.exists():
    assert routing_path.read_bytes() == encode(routing)
else:
    routing_path.write_bytes(encode(routing))
folders = {
    "b208-confirmation-1c4b43ec20bf", "b208-confirmation-905d3f665706",
    "b208-draft-v5", "b208-draft-v6", "b208-freeze-gates-corrected-v1",
    "b208-freeze-gates-glyph-v1", "b208-gates-review-v5", "b208-gates-glyph-v1",
}
for pattern in ("b208-native-*", "b208-review-*", "b208-glyph-*"):
    folders.update(p.name for p in F.glob(pattern) if p.is_dir() and p.name != "b208-review-runs")
for name in sorted(folders):
    folder = F / name
    assert folder.is_dir(), name
    for path in sorted(p for p in folder.rglob("*") if p.is_file()):
        track(path)
for pattern in ("b208*.json", "b208*.txt", "b208*.py", "b208*.kt"):
    for path in sorted(F.glob(pattern)):
        if path.name != "b208-corrected-custody.json":
            track(path)
for name in ("b188_ci_run.py", "b171_manifest_evidence.py"):
    track(F / name)
for facet, stages in acceptance["receipts"].items():
    for refs in stages.values():
        path = F / refs["path"]
        assert sha(path.read_bytes()) == refs["sha256"]
        record = json.loads(path.read_bytes())
        for number, row in enumerate(record["reports"], 1):
            assert sha((path.parent / f"report-{number}.md").read_bytes()) == row["sha256"]
assert len(entries) == plan["packetFiles"] + len(raw_map)
destination = ROOT / "docs" / "n1-reviews" / "batch-208-closure"
longest = max(len(str(destination.joinpath(*name.split("/")))) for name in entries)
assert longest < 260
plan.update(
    learnerReviewedSnapshot=acceptance["snapshot"], integratedSnapshot=acceptance["integratedSnapshot"],
    initialAuthorPlanSha256=sha(initial_path.read_bytes()), acceptanceSha256=sha(acceptance_path.read_bytes()),
    payloadBytes=sum(row["bytes"] for row in entries.values()), longestPlannedAbsolutePath=longest,
    limits="Additive custody preserves all1258 initial artifacts, both correction rounds, failed witnesses and superseded glyph evidence. Original review reports are copied separately to named report paths. Generated binaries and the proprietary publisher image stay local; the narrowly cropped official Joyo glyph and browser captures are retained. No private transcript, hidden reasoning or full proprietary publisher page is included. Custody is not comprehension, another review, or delivery.",
)
target = F / "b208-corrected-custody.json"
payload = encode(plan)
if target.exists():
    assert target.read_bytes() == payload
else:
    target.write_bytes(payload)
print(json.dumps({"plannedFiles": len(entries), "addedFiles": len(entries) - 1258,
                  "packetFiles": plan["packetFiles"], "excludedPayloads": len(excluded),
                  "payloadBytes": plan["payloadBytes"], "longestAbsolutePath": longest,
                  "sha256": sha(payload)}))
