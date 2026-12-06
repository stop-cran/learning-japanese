"""Reconcile complementary confirmation reads without relabeling either stage."""
import hashlib
import json
from pathlib import Path

F = Path(__file__).parent
SNAPSHOT = "0633ae36089d0a86b6a6ca195966d195c9daff58"
sha = lambda raw: hashlib.sha256(raw).hexdigest()
common = F / ("b204-packet-" + SNAPSHOT[:12])
supplement = F / ("b204-confirmation-" + SNAPSHOT[:12])
common_inventory = json.loads((common / "inventory.json").read_bytes())
supplement_inventory = json.loads((supplement / "inventory.json").read_bytes())
required = {
    **{"sources/" + name: common / name for name in common_inventory
       if name.startswith(("common-", "reused-"))},
    **{"supplement/" + name: supplement / name for name in supplement_inventory
       if name == "snapshot.txt" or name.startswith("review-diff-")
       or (name.startswith("prose-comparison-") and "-index-" not in name)},
}
rechecked = [
    "source-record-02.txt", "external-01.txt", "pin-01.txt", "stroke-evidence-01.txt",
]
required.update({"sources/" + name: common / name for name in rechecked})
paths = [
    F / "b204-confirmation-runs" / "correctness-012d2520dee6-receipt.json",
    F / "b204-confirmation-addenda" / "correctness-5b8f7bbbdb2f" /
    "correctness-5b8f7bbbdb2f-receipt.json",
]
seen = {name: set() for name in required}
stages = []
for index, path in enumerate(paths):
    raw = path.read_bytes()
    receipt = json.loads(raw)
    assert receipt["snapshot"] == SNAPSHOT and receipt["facet"] == "correctness"
    events = (F.parent.parent / receipt["sessionId"] / "events.jsonl").read_bytes()
    offset = receipt["initialEventPrefixBytes"]
    assert sha(events[:offset]) == receipt["initialEventPrefixSha256"]
    assert sha(events[offset:offset + receipt["eventBytes"]]) == receipt["eventSha256"]
    extra_path, = [
        item for item in path.parent.glob("correctness-supplement-*.json")
        if json.loads(item.read_bytes())["originalReceiptSha256"] == sha(raw)
    ]
    extra = json.loads(extra_path.read_bytes())
    assert set(receipt["observedResponseModels"]) == set(extra["usageModels"]) == {"claude-opus-5.5"}
    local_seen = {name: set() for name in required}
    for row in receipt["views"]:
        name = row["source"]
        if name not in required or row.get("imageRequest"):
            continue
        assert receipt["sourceSha256"][name] == sha(required[name].read_bytes()), name
        returned = set(range(row["first"], row["first"] + row["matched"]))
        local_seen[name].update(returned)
        seen[name].update(returned)
    if index == 1:
        assert receipt["maxCallsPerResponse"] == 1 and not receipt["overlappingCalls"]
        for name in rechecked:
            label = "sources/" + name
            expected = set(range(1, len(required[label].read_text("utf-8").splitlines()) + 1))
            assert expected <= local_seen[label], name
    stages.append({
        "receipt": path.relative_to(F).as_posix(), "sha256": sha(raw),
        "usageSupplement": extra_path.relative_to(F).as_posix(),
        "usageSupplementSha256": sha(extra_path.read_bytes()),
        "responseModels": receipt["observedResponseModels"], "usageModels": extra["usageModels"],
        "maxCallsPerResponse": receipt["maxCallsPerResponse"],
        "overlappingCalls": len(receipt["overlappingCalls"]),
    })
missing = {}
for name, path in required.items():
    expected = set(range(1, len(path.read_text("utf-8").splitlines()) + 1))
    absent = sorted(expected - seen[name])
    if absent:
        missing[name] = absent
assert not missing, {key: len(value) for key, value in missing.items()}
record = {
    "snapshot": SNAPSHOT, "facet": "correctness", "stages": stages,
    "requiredTextFiles": {name: sha(path.read_bytes()) for name, path in required.items()},
    "remainingSubstantiveDeliveryGaps": missing,
    "coverage": "All18 current learner texts, exact initial-to-revision diff, confirmation snapshot, all51 actual body-linked comparison articles and the four corrective source reads.",
    "process": "Initial max3/5overlaps and first-confirmation max4/3overlaps remain separately recorded. Only the corrective addendum has max1 and zero overlaps; the four affected confirmation sources were fully reread there.",
    "limits": "Cumulative observable text delivery, not fresh exposure in every stage, comprehension, independent linguistic verification or retroactive seriality. Original receipts and reports are unchanged.",
}
out = F / "b204-correctness-cumulative-delivery.json"
assert not out.exists()
out.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"snapshot": SNAPSHOT, "requiredFiles": len(required), "remainingGaps": 0,
                  "stages": stages, "sha256": sha(out.read_bytes())}))
