"""Condense repeated draw matrices without changing the frozen confirmation packet."""
import hashlib
import json
from pathlib import Path

F = Path(__file__).parent
sha = lambda b: hashlib.sha256(b).hexdigest()
load = lambda name: json.loads((F / name).read_bytes())
final = "1130763336f5cbbfbf25dd0e549e160672cb5e23"
out = F / ("b198-confirm-supplement-" + final[:12])
assert not out.exists()
out.mkdir()
artifacts = {}
before, after = load("b198-review-pairs-before.json"), load("b198-review-pairs-committed.json")
assert after["gitHead"] == final and after["successful"]
assert after["headerSha256"] == load("b198-review-pairs-fixes.json")["headerSha256"]
count = lambda value: len(value) if isinstance(value, list) else value
compact = {}
for phase, record in (("before", before), ("corrected", after)):
    compact[phase] = {
        key: record[key] for key in ("gitHead", "contentVersion", "poolCounts",
                                     "headerSha256", "successful", "testsRun", "failures", "errors")}
    compact[phase]["cases"] = {}
    for name, row in record["cases"].items():
        compact[phase]["cases"][name] = {
            "kind": row["kind"], "pair": row["pair"], "guarded": row["guarded"],
            "partial": [{"target": item["target"], "draws": count(item["draws"]),
                         "pairCoPresenceDraws": item["pairCoPresenceDraws"],
                         "firstDraw": item["draws"][0] if isinstance(item["draws"], list) else None}
                        for item in row["partial"]],
            "full": [{"target": item["target"], "samples": item["samples"],
                      "pairCoPresenceSeeds": item["pairCoPresenceSeeds"],
                      "distinctLabels": len(item["labels"])} for item in row["full"]],
        }
compact["rawEvidence"] = {
    name: sha((F / name).read_bytes())
    for name in ("b198-review-pairs-before.json", "b198-review-pairs-committed.json")}
compact["limits"] = after["limits"]
artifacts["pair-regression-compact.json"] = compact


def target_sets(data, field):
    result = {}
    for row in data["targets"]:
        result.setdefault(row["target"], set()).update(
            (item["word"], item["title"]) for item in row[field])
    return result


old, new = load("b198-meaning-regressions.json"), load("b198-review-checks/b198-meaning-regressions.json")
comparisons = {}
for field in ("currentModeledTier", "sampledOutsidePrintedTier"):
    a, b = target_sets(old, field), target_sets(new, field)
    comparisons[field] = {
        "sharedTargets": len(a.keys() & b.keys()), "newTargetIds": sorted(b.keys() - a.keys()),
        "newlyReportedLabelsOnSharedTargets": {
            key: sorted(values - a[key]) for key, values in b.items() if key in a and values - a[key]},
    }
    assert not comparisons[field]["newlyReportedLabelsOnSharedTargets"]
artifacts["label-and-input-binding.json"] = {
    "snapshot": final, "contentVersion": after["contentVersion"],
    "correctedWorkingTreeAndCommittedHeaderDigests": after["headerSha256"],
    "pairProofSources": {
        name: sha((F / name).read_bytes()) for name in
        ("b198-meaning-regressions.json", "b198-review-checks/b198-meaning-regressions.json")},
    "comparisons": comparisons,
    "actualTwoEdgeDelta": {
        "artifact": "b198-review-checks/b198-word-meaning-delta.json",
        "sha256": sha((F / "b198-review-checks/b198-word-meaning-delta.json").read_bytes()),
        "newModeledOrSampledLabels": {
            row["target"]: {"modeled": row["newAtPrintedCutoff"], "sampled": row["newSampledLabels"],
                            "outside": row["sampledOutsidePrintedTier"]}
            for row in load("b198-review-checks/b198-word-meaning-delta.json")["targets"]},
    },
    "limits": "The two-edge delta is a fresh initial-commit versus corrected-commit comparison. All-pair comparisons report only their modeled tiers and sampled outside-tier labels, not identical draw sequences or exhaustive reachability. Header equality binds the corrected pre-commit regression fixture to the commit; no new per-process telemetry is invented for the earlier whole-pool runs.",
}
artifacts["execution-notes.json"] = {
    "snapshot": final,
    "retainedFailures": [
        {"stage": "corrected-tree source audit", "failure": "Quiz labels differ: 鎮",
         "cause": "The ledger's duplicated fixed label had not yet followed the learner metadata.",
         "resolution": "Synchronize quizAudit and retain the separate successful official audit. The original gate results remain unchanged."},
        {"stage": "first committed word-delta launch", "failure": "ModuleNotFoundError: No module named 'n1lib'",
         "cause": "Called the retained port without its existing source-context wrapper.",
         "resolution": "Run with b171_legacy_check.py and the unchanged pinned inputs/cache; both delta and sickle checks succeeded. No package installation or learner edit."},
        {"stage": "first confirmation packet assembly", "failure": "Committed article/archive comparison assertion",
         "cause": "Default Windows git archive converted LF blobs to CRLF under core.autocrlf.",
         "resolution": "Use per-command core.autocrlf=false, as the prior confirmation builder did. Preserve the incomplete attempt in b198-confirm-aborted-crlf-1130763336f5; no Git configuration or content change."},
    ],
    "limits": "Execution bookkeeping, not a linguistic review. The incomplete packet was never dispatched.",
}
for name, record in artifacts.items():
    data = (json.dumps(record, ensure_ascii=False, indent=2) + "\n").encode()
    assert len(data) <= 16500, (name, len(data))
    (out / name).write_bytes(data)
inventory = {name: {"sha256": sha((out / name).read_bytes()),
                    "bytes": (out / name).stat().st_size,
                    "lines": len((out / name).read_text("utf-8").splitlines())}
             for name in artifacts}
(out / "inventory.json").write_text(json.dumps(inventory, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"supplement": str(out), "files": inventory}))
