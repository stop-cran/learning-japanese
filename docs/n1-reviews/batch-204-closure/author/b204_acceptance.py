"""Bind editorial dispositions to preserved B204 review and execution evidence."""
import hashlib
import json
import subprocess
import sys
from datetime import datetime
from pathlib import Path

F = Path(__file__).parent
BASE = "46ef1be9ba5f64e828dbd90c276537193a7894f1"
INITIAL = "33545cd8713e21c077d80b8c9db8cc82700bb4ff"
FINAL = "0633ae36089d0a86b6a6ca195966d195c9daff58"
VERSION = "53ee7b2312be6034"
sha = lambda raw: hashlib.sha256(raw).hexdigest()
load = lambda path: json.loads(path.read_bytes())
git = lambda *args: subprocess.check_output(
    ["git", "-c", "core.quotepath=false", *args]).decode("utf-8").strip()
assert sys.argv[1:] in (["--check"], ["--write"])
assert git("rev-parse", "HEAD") == FINAL and not git("status", "--porcelain")
assert git("rev-parse", FINAL + "^") == INITIAL
assert git("rev-parse", INITIAL + "^") == BASE
judgment_path = F / "b204-editorial-dispositions.json"
judgment = load(judgment_path)
assert judgment["snapshot"] == FINAL
assert judgment["actionableOpenFindings"] == judgment["pendingReportClarifications"] == []
models = {"correctness": "claude-opus-5.5", "consistency": "gpt-6.2-sol",
          "comprehensibility": "gemini-4-neon"}
assert list(judgment["verdictScopes"]) == list(models)
receipts, counts, usage, launches, intervals, calls, images = {}, {}, {}, {}, [], [], {}
cumulative_path = F / "b204-correctness-cumulative-delivery.json"
cumulative = load(cumulative_path)
assert cumulative["snapshot"] == FINAL
assert not cumulative["remainingSubstantiveDeliveryGaps"]
assert len(cumulative["requiredTextFiles"]) == 20


def reference(path):
    return {"path": path.relative_to(F).as_posix(), "sha256": sha(path.read_bytes())}


for facet, model in models.items():
    receipts[facet], counts[facet], usage[facet], launches[facet], images[facet] = {}, {}, {}, {}, {}
    stages = [
        ("initial", F / "b204-review-runs", INITIAL),
        ("confirmation", F / "b204-confirmation-runs", FINAL),
    ]
    if facet == "correctness":
        stages.append(("corrective-addendum", F / "b204-confirmation-addenda" /
                       "correctness-5b8f7bbbdb2f", FINAL))
    for stage, folder, snapshot in stages:
        path, = folder.glob(facet + "-*-receipt.json")
        record = load(path)
        digest = sha(path.read_bytes())
        assert record["snapshot"] == snapshot and record["facet"] == facet
        assert set(record["observedResponseModels"]) == {model}
        expected = {("correctness", "initial"): (3, 5),
                    ("correctness", "confirmation"): (4, 3)}.get((facet, stage), (1, 0))
        assert (record["maxCallsPerResponse"], len(record["overlappingCalls"])) == expected
        extra, = [p for p in folder.glob(facet + "-supplement-*.json")
                  if load(p)["originalReceiptSha256"] == digest]
        supplement = load(extra)
        assert supplement["responseModels"] == record["observedResponseModels"]
        assert set(supplement["usageModels"]) == {model}
        assert set(supplement["billingTokenDetailModels"]) <= {model}
        delivery = []
        if facet == "correctness" and stage != "initial":
            bound, = [r for r in cumulative["stages"] if r["sha256"] == digest]
            assert bound["usageSupplementSha256"] == sha(extra.read_bytes())
            delivery.append(reference(cumulative_path))
        else:
            assert not supplement["remainingRequiredCommonGaps"]
            assert not record.get("confirmationMissing", {})
        for number, item in enumerate(record["reports"], 1):
            report = folder / f"{facet}-report-{number}.md"
            assert sha(report.read_bytes()) == item["sha256"]
        receipts[facet][stage] = {
            **reference(path), "supplement": extra.relative_to(F).as_posix(),
            "supplementSha256": sha(extra.read_bytes()), "deliverySupplements": delivery,
        }
        counts[facet][stage] = record["observedResponseModels"][model]
        usage[facet][stage] = supplement["usageModels"][model]
        launches[facet][stage] = {
            "requested": record["requestedModel"], "selected": record["selectedModel"],
            "responseAndUsage": model,
            "labelsAgree": record["requestedModel"] == record["selectedModel"] == model,
        }
        intervals += [(datetime.fromisoformat(r["start"]), datetime.fromisoformat(r["end"]),
                       record["sessionId"]) for r in supplement["activeTurnIntervals"]]
        calls += [(datetime.fromisoformat(r["start"]), datetime.fromisoformat(r["end"]),
                   record["sessionId"]) for r in record["timings"]]
        rows = [r for r in record["views"] if r.get("image") or r.get("imageRequest")]
        images[facet][stage] = [r["source"] for r in rows]
        render = "b204-six-author-v2" if stage == "initial" else "b204-review-v1"
        for row in rows:
            zone, name = row["source"].split("/", 1)
            directory = {"render": render + "-render", "scroll": render + "-table-edges"}[zone]
            assert sha((F / directory / name).read_bytes()) == row["sha256"]

for rows in (intervals, calls):
    active = []
    for start, end, session in sorted(rows):
        assert end >= start
        active = [r for r in active if r[1] > start]
        assert all(r[2] == session for r in active), ("Cross-reviewer overlap", session)
        active.append((start, end, session))

changes = git("diff", "--name-status", BASE, FINAL, "--", "kanji", "words", "articles").splitlines()
verdicts = {}
for line in changes:
    status, path = line.split("\t")
    assert status in {"A", "M"} and path.endswith(".md")
    verdicts[path] = {
        "correctness": "CLEAN", "consistencyAndQuizSafety": "CLEAN",
        "scopedCoverage": "CLEAN", "comprehensibility": "CLEAN",
        "scope": "Complete new article" if status == "A" else
                 "B204 edits and relevant interactions, not all inherited content",
    }
assert len(verdicts) == 18 and sum(line.startswith("A\t") for line in changes) == 12
assert load(Path("manifest.json"))["contentVersion"] == VERSION
packets = {}
for directory, expected in (
    ("b204-packet-0633ae36089d", "eff001857987d16b934f4f67bf14a62355a94d5257139dd7b5b7d5b81f0afcfb"),
    ("b204-confirmation-0633ae36089d", "37326e0d7aa7a630b78d21aacda4ea69918068a45d2f3858fd0aec2a43ce6b6a"),
):
    path = F / directory / "inventory.json"
    assert sha(path.read_bytes()) == expected
    for name, row in load(path).items():
        assert sha((path.parent / name).read_bytes()) == row["sha256"], name
    packets[directory] = reference(path)

record = {
    **judgment,
    "schemaVersion": 1, "batch": 204, "baseCommit": BASE, "selectionBase": BASE,
    "initialSnapshot": INITIAL, "learnerReviewedSnapshot": FINAL, "snapshot": FINAL,
    "contentVersion": VERSION, "reviewsAccepted": list(models), "receipts": receipts,
    "responseCounts": counts, "usageCounts": usage, "launchAndActualModels": launches,
    "articleVerdicts": verdicts, "packetInventories": packets,
    "execution": {
        "initialReviewsBlind": True, "reviewerProcessesSerial": True,
        "crossReviewerToolOverlap": False, "crossReviewerActiveTurnOverlap": False,
        "initialCorrectnessMaxCallsPerResponse": 3, "initialCorrectnessOverlappingCalls": 5,
        "confirmationCorrectnessMaxCallsPerResponse": 4,
        "confirmationCorrectnessOverlappingCalls": 3,
        "initialCorrectnessException": reference(F / "b204-correctness-process-exception.json"),
        "confirmationCorrectnessException": reference(F / "b204-correctness-confirmation-process-exception.json"),
        "correctiveAddendumMaxCalls": 1, "correctiveAddendumOverlaps": 0,
        "otherReviewerMaxCalls": 1, "otherReviewerOverlaps": 0,
        "responseAndUsageFamiliesAgree": True, "separateDispatchModelExposed": False,
        "processDisposition": judgment["processDisposition"],
        "sourceDelivery": reference(cumulative_path),
    },
    "observedImageRequests": images,
    "integrationPendingAtAcceptance": {
        "observedOriginMain": git("rev-parse", "origin/main"),
        "method": "Acceptance is of the frozen0633 learner revision. Later integration needs its own base, manifest, input bindings and checks.",
    },
    "runtimePublished": False, "overallN1TaskComplete": False,
}
target = F / "b204-acceptance.json"
assert not target.exists()
if sys.argv[1] == "--write":
    target.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({
    "mode": sys.argv[1], "snapshot": FINAL, "responseCounts": counts,
    "usageCounts": usage, "articles": len(verdicts), "actionableOpenFindings": 0,
    "runtimePublished": False,
}))
