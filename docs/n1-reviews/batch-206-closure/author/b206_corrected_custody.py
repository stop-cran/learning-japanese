"""Extend the immutable initial custody with corrections, confirmations and failures."""
import hashlib
import json
from pathlib import Path

F = Path(__file__).parent
sha = lambda raw: hashlib.sha256(raw).hexdigest()
encode = lambda value: (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode()
initial = F / "b206-author-custody.json"
assert sha(initial.read_bytes()) == "4dc4b638f9ad34068ea08189f6d6f38b6d8a17048c8ca9200f0e51772f3b3ea7"
plan = json.loads(initial.read_bytes())
entries, raw_map, excluded = plan["files"], plan["rawInputMap"], plan["excludedGeneratedBinaries"]
for row in entries.values():
    assert sha((F / row["source"]).read_bytes()) == row["sha256"], row["source"]
old_count = len(entries)
acceptance_path = F / "b206-acceptance.json"
assert sha(acceptance_path.read_bytes()) == "6f028c3c722256c3f9734bde194aea3ccd5549208691c438b6b98ae3872903fc"
acceptance = json.loads(acceptance_path.read_bytes())


def track(path):
    source = path.resolve()
    assert source.is_relative_to(F.resolve()) and source.is_file()
    name = source.relative_to(F.resolve()).as_posix()
    payload = source.read_bytes()
    digest = sha(payload)
    if source.suffix in {".bin", ".jar", ".zip", ".class"}:
        excluded[name] = {
            "sha256": digest, "bytes": len(payload),
            "disposition": "Generated input/compiler/archive payload; code, sources, checksums and execution bindings are retained instead.",
        }
    elif name in raw_map:
        assert raw_map[name]["sha256"] == digest, name
    else:
        assert source.suffix in {".json", ".txt", ".py", ".kt", ".tsv", ".xml", ".md", ".log", ".html", ".png", ".diff"} or source.name == "LICENSE", name
        target = f"evidence/raw/{len(raw_map) + 1:03d}-{source.name}"
        assert target not in entries
        entries[target] = {"source": name, "sha256": digest, "bytes": len(payload)}
        raw_map[name] = {"archive": target, "sha256": digest}


routing = {
    "phase": "completed B206 content-review acceptance, not future publication or posting review",
    "initialRouting": "b206-review-routing.json",
    "initialRoutingSha256": sha((F / "b206-review-routing.json").read_bytes()),
    "initialSnapshot": acceptance["initialSnapshot"], "learnerReviewedSnapshot": acceptance["snapshot"],
    "integratedSnapshot": acceptance["integratedSnapshot"], "contentVersion": acceptance["contentVersion"],
    "acceptanceSha256": sha(acceptance_path.read_bytes()),
    "reviewers": {
        facet: {
            "sessionId": json.loads((F / stages["initial"]["path"]).read_bytes())["sessionId"],
            "actualResponseAndUsageModel": acceptance["actualResponseAndUsageModels"][facet],
            "family": acceptance["modelFamilies"][facet],
            "responseCounts": acceptance["responseCounts"][facet],
            "usageCounts": acceptance["usageCounts"][facet],
            "receipts": stages, "status": "content review complete; idle observed before closure",
        } for facet, stages in acceptance["receipts"].items()
    },
    "execution": acceptance["execution"], "runtimePublished": False,
}
routing_path = F / "b206-review-routing-final.json"
if routing_path.exists():
    assert routing_path.read_bytes() == encode(routing)
else:
    routing_path.write_bytes(encode(routing))
for folder in (
    "b206-confirm-b53d172f397d", "b206-ledger-confirm-426eef6f49fa",
    "b206-native-words-review", "b206-review-checks", "b206-gates-review-confirmation",
    "b206-ledger-fix-checks", "b206-review-v1-preview", "b206-review-v1-render",
    "b206-carried-reverse-word-review-v2",
    "b206-final-package-426eef6f49fa",
):
    directory = F / folder
    assert directory.is_dir(), folder
    paths = sorted(path for path in directory.rglob("*") if path.is_file())
    assert paths, folder
    for path in paths:
        track(path)
for name in (
    "b206-author-custody.json", "b206-review-routing.json", "b206-review-routing-final.json",
    "b206-correctness-initial-delivery.json", "b206-correctness-model-provenance.json",
    "b206-consistency-model-provenance.json", "b206-comprehensibility-model-provenance.json",
    "b206-comprehensibility-image-delivery.json", "b206-comprehensibility-image-clarification.json",
    "b206-review-native-source-binding.json", "b206-native-words-review-adapter.json",
    "b206-word-cases-review.json", "b206-bakudai-jmdict.xml", "b206-review-render-binding.json",
    "b206-review-reverse-binding-diagnostic.json", "b206-confirmation-delivery-directory-diagnostic.json",
    "b206-manifest-426eef6f49fa.json",
    "b193_review_receipt.py", "b203_review_receipt.py", "b171_manifest_evidence.py",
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
                track(F / refs[key])
        for number, item in enumerate(record["reports"], 1):
            report = path.parent / f"{facet}-report-{number}.md"
            assert sha(report.read_bytes()) == item["sha256"]
assert len(entries) == plan["packetFiles"] + len(raw_map)
assert not (F / "b206-carried-reverse-word-review").exists()
destination = Path.cwd() / "docs" / "n1-reviews" / "batch-206-closure"
longest = max(len(str(destination.joinpath(*name.split("/")))) for name in entries)
assert longest < 260
plan.update(
    learnerReviewedSnapshot=acceptance["snapshot"], integratedSnapshot=acceptance["integratedSnapshot"],
    initialAuthorPlanSha256=sha(initial.read_bytes()), acceptanceSha256=sha(acceptance_path.read_bytes()),
    payloadBytes=sum(row["bytes"] for row in entries.values()), longestPlannedAbsolutePath=longest,
    absentFailedAttemptOutputs=[{
        "directory": "b206-carried-reverse-word-review",
        "reason": "The preserved first helper fails its raw changed-path assertion before OUT.mkdir. No output directory was created; its code and b206-review-reverse-binding-diagnostic.json are retained instead.",
    }],
    limits="Additive byte custody, not another linguistic review or public delivery. Original and corrected artifacts remain separate. Reports/receipts are archived in named report paths by the closure script. Generated binaries are hash-recorded, not committed; private events and full proprietary publisher pages are excluded.",
)
target = F / "b206-corrected-custody.json"
payload = encode(plan)
if target.exists():
    assert target.read_bytes() == payload
else:
    target.write_bytes(payload)
print(json.dumps({"packetFiles": plan["packetFiles"], "plannedFiles": len(entries),
                  "addedFiles": len(entries) - old_count, "payloadBytes": plan["payloadBytes"],
                  "excludedGeneratedBinaries": len(excluded), "longestAbsolutePath": longest,
                  "sha256": sha(payload)}))
