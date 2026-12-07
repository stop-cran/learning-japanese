"""Extend the immutable initial B207 custody with corrections and confirmations."""
import hashlib
import json
from pathlib import Path

F, ROOT = Path(__file__).parent, Path.cwd()
sha = lambda raw: hashlib.sha256(raw).hexdigest()
encode = lambda value: (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode()
initial = F / "b207-initial-custody.json"
assert sha(initial.read_bytes()) == "4227cf5c8656618beb0e67408f87f48d7a748d33771b0ceb782dbf81a8be9892"
plan = json.loads(initial.read_bytes())
entries, raw_map = plan["files"], plan["rawInputMap"]
excluded = plan["excludedGeneratedOrPublisherPayloads"]
assert len(entries) == 777 and plan["packetFiles"] == 290
for row in entries.values():
    assert sha((F / row["source"]).read_bytes()) == row["sha256"], row["source"]
old_count = len(entries)
acceptance_path = F / "b207-acceptance-v2.json"
acceptance = json.loads(acceptance_path.read_bytes())
assert acceptance["snapshot"] == "f25e5cbbf4d61761a391f33ba0ed352b0312e817"
assert acceptance["actionableOpenFindings"] == acceptance["pendingReportClarifications"] == []


def track(path):
    source = path.resolve()
    assert source.is_relative_to(F.resolve()) and source.is_file()
    name = source.relative_to(F.resolve()).as_posix()
    payload = source.read_bytes()
    digest = sha(payload)
    generated = source.suffix in {".bin", ".jar", ".zip", ".class"} or source.name.endswith("-input.tsv")
    publisher_image = name.startswith("b207-research/visual-inputs/")
    if generated or publisher_image:
        row = {
            "sha256": digest, "bytes": len(payload),
            "disposition": (
                "Publisher illustration stays local; preserve provenance and hash only."
                if publisher_image else
                "Generated serialization/compiler/archive payload; preserve checksum, generator and source bindings."
            ),
        }
        if name in excluded:
            assert excluded[name]["sha256"] == digest
        else:
            excluded[name] = row
    elif name in raw_map:
        assert raw_map[name]["sha256"] == digest, name
    else:
        assert source.suffix in {".json", ".txt", ".py", ".kt", ".tsv", ".xml", ".md",
                                 ".log", ".html", ".png", ".svg", ".diff"} or source.name == "LICENSE", name
        target = f"evidence/raw/{len(raw_map) + 1:04d}-{source.name}"
        assert target not in entries
        entries[target] = {"source": name, "sha256": digest, "bytes": len(payload)}
        raw_map[name] = {"archive": target, "sha256": digest}


routing = {
    "phase": "B207 content-review acceptance only; publication and posting reviews are separate",
    "initialRouting": "b207-review-routing.json",
    "initialRoutingSha256": sha((F / "b207-review-routing.json").read_bytes()),
    "initialSnapshot": acceptance["initialSnapshot"],
    "learnerReviewedSnapshot": acceptance["snapshot"],
    "integratedSnapshot": acceptance["integratedSnapshot"],
    "contentVersion": acceptance["contentVersion"],
    "acceptanceSha256": sha(acceptance_path.read_bytes()),
    "reviewers": {
        facet: {
            "sessionId": json.loads((F / stages["initial"]["path"]).read_bytes())["sessionId"],
            "actualResponseAndUsageModel": acceptance["actualResponseAndUsageModels"][facet],
            "family": acceptance["modelFamilies"][facet],
            "responseCounts": acceptance["responseCounts"][facet],
            "usageCounts": acceptance["usageCounts"][facet],
            "receipts": stages, "status": "content review complete; App idle observed before closure",
        } for facet, stages in acceptance["receipts"].items()
    },
    "execution": acceptance["execution"], "runtimePublished": False,
}
routing_path = F / "b207-review-routing-final.json"
if routing_path.exists():
    assert routing_path.read_bytes() == encode(routing)
else:
    routing_path.write_bytes(encode(routing))
for folder in (
    "b207-confirmation-f25e5cbbf4d6", "b207-draft-v5", "b207-correction-checks-v1",
    "b207-native-kanji-v2/reading-review-v1", "b207-native-kanji-v2/meaning-review-v1",
    "b207-native-words-v3/reading-review-v1", "b207-native-words-v3/meaning-review-v1",
    "b207-native-type-review-v1", "b207-review-v1-preview", "b207-review-v1-render",
    "b207-freeze-gates-v2",
):
    directory = F.joinpath(*folder.split("/"))
    assert directory.is_dir(), folder
    paths = sorted(path for path in directory.rglob("*") if path.is_file())
    assert paths, folder
    for path in paths:
        track(path)
for name in (
    "b207-initial-custody.json", "b207-acceptance.json", "b207-acceptance-v2.json",
    "b207-review-routing.json", "b207-review-routing-final.json",
    "b207-writer-source-recheck.json", "b207-confirmation-packet-diagnostic.json",
    "b207-corrected-review-freeze.json", "b207-manifest-f25e5cbbf4d6.json",
    "b188_ci_run.py", "b171_manifest_evidence.py",
):
    track(F / name)
for facet, stages in acceptance["receipts"].items():
    for refs in stages.values():
        path = F / refs["path"]
        record = json.loads(path.read_bytes())
        assert sha(path.read_bytes()) == refs["sha256"]
        for key in ("delivery", "additionalDelivery"):
            if key in refs:
                assert sha((F / refs[key]).read_bytes()) == refs[key + "Sha256"]
        for number, row in enumerate(record["reports"], 1):
            assert sha((path.parent / f"report-{number}.md").read_bytes()) == row["sha256"]
for refs in acceptance["comparisonDeliverySupplements"]:
    assert sha((F / refs["path"]).read_bytes()) == refs["sha256"]
assert len(entries) == plan["packetFiles"] + len(raw_map)
destination = ROOT / "docs" / "n1-reviews" / "batch-207-closure"
longest = max(len(str(destination.joinpath(*name.split("/")))) for name in entries)
assert longest < 260
plan.update(
    learnerReviewedSnapshot=acceptance["snapshot"],
    integratedSnapshot=acceptance["integratedSnapshot"],
    initialAuthorPlanSha256=sha(initial.read_bytes()),
    acceptanceSha256=sha(acceptance_path.read_bytes()),
    payloadBytes=sum(row["bytes"] for row in entries.values()),
    longestPlannedAbsolutePath=longest,
    limits=(
        "Additive byte custody, not another linguistic review or delivery. All777 initial mapped "
        "artifacts are preserved. Original reports, six receipts and delivery supplements are "
        "copied to named report paths by the closure helper. Generated corpus inputs/binaries "
        "and publisher images are hash-recorded, not republished. Private events and full "
        "proprietary publisher pages are excluded."
    ),
)
target = F / "b207-corrected-custody.json"
payload = encode(plan)
if target.exists():
    assert target.read_bytes() == payload
else:
    target.write_bytes(payload)
print(json.dumps({"packetFiles": plan["packetFiles"], "plannedFiles": len(entries),
                  "addedFiles": len(entries) - old_count, "payloadBytes": plan["payloadBytes"],
                  "excludedPayloads": len(excluded), "longestAbsolutePath": longest,
                  "sha256": sha(payload)}))
