"""Retain the unread duplicate checklist as a limit, not fabricated review coverage."""
import hashlib
import json
import subprocess
from pathlib import Path

root = Path.cwd()
files = Path(__file__).parent
state = json.loads((files / "b188-panel-state.json").read_bytes())
packet = Path(state["packet"])
runs = files / "b188-review-runs"
previous = json.loads((runs / "gpt-followup-trace.json").read_bytes())
attempt = json.loads((runs / "gpt-coverage-trace.json").read_bytes())
head = subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip()
assert head == previous["snapshot"] == attempt["snapshot"]
assert not subprocess.check_output(["git", "status", "--porcelain"]).strip()
missing = "confirm-ledger-requiredReciprocalPairs.txt"
assert previous["confirmationFilesWithoutExactFullReturn"] == [missing]
assert len(previous["confirmationFilesVerified"]) == 72
assert previous["maxConcurrentToolCalls"] == previous["maxToolRequestsPerResponse"] == 1
assert not attempt["reads"] and not attempt["confirmationFilesVerified"]
assert attempt["confirmationFilesWithoutExactFullReturn"] == [missing]
assert attempt["maxConcurrentToolCalls"] == attempt["maxToolRequestsPerResponse"] == 0
assert previous["sessionId"] == attempt["sessionId"]
assert previous["lastEvent"] < attempt["firstCall"] <= attempt["lastEvent"]
for trace in (previous, attempt):
    assert trace["requestedModel"] == "gpt-6.2-sol"
    assert trace["dispatchModels"] == trace["responseModels"] == ["gpt-6.2-sol"]
inventory = json.loads((packet / "confirmation-inventory.json").read_bytes())
assert inventory["snapshot"] == head
assert set(previous["confirmationFilesVerified"]) | {missing} == set(inventory["files"])
ledger = json.loads((root / "docs/n1-sources/batch-188-progress.json").read_bytes())
rows = []
reviewed_sources = {}
for field in ("supportMappings", "supplementaryMappings"):
    name = "confirm-ledger-" + field + ".txt"
    assert name in previous["confirmationFilesVerified"]
    payload = (packet / name).read_bytes()
    assert hashlib.sha256(payload).hexdigest() == inventory["files"][name]["sha256"]
    assert json.loads(payload) == ledger[field]
    rows.extend(ledger[field])
    reviewed_sources[name] = inventory["files"][name]["sha256"]
actual = {(row["kanji"], row["article"]) for row in rows}
required = {tuple(row) for row in ledger["requiredReciprocalPairs"]}
assert len(rows) == len(actual) == len(required) == len(ledger["requiredReciprocalPairs"]) == 39
assert actual == required
audit_path = files / "b188-coverage-author-audit.json"
audit = json.loads(audit_path.read_bytes())
assert audit["batch"] == "188" and audit["manifestFresh"]
assert audit["requiredReciprocalPairs"] == 39 and audit["dictionaryFamilies"] == 244
record = {
    "snapshot": head, "sessionId": previous["sessionId"],
    "maxConcurrentToolCalls": 1, "maxToolRequestsPerResponse": 1,
    "confirmationFilesVerified": previous["confirmationFilesVerified"],
    "confirmationFilesWithoutExactFullReturn": [missing],
    "stageCounts": {"followup": 72, "coverage": 0},
    "firstCall": previous["firstCall"], "lastEvent": attempt["lastEvent"],
    "traces": {stage: hashlib.sha256((runs / f"gpt-{stage}-trace.json").read_bytes()).hexdigest()
               for stage in ("followup", "coverage")},
    "reviewedMappingSources": reviewed_sources, "sourceMappings": len(rows),
    "authorVerifiedExactPairSetEquality": True,
    "authorAuditSha256": hashlib.sha256(audit_path.read_bytes()).hexdigest(),
    "gateDisposition": "bounded-redundant-extract-limit",
    "rationale": (
        "The missing file is a derived pair checklist, not an unread learner article, dictionary "
        "family or distinct source claim. Both complete mapping lists and all49 learner articles "
        "were returned; the current author audit independently verifies every required reciprocal "
        "pair and exact set equality. GPT's substantive verdict remains CLEAN with the missing "
        "extract explicitly limited. Do not retry the denied request, manufacture a completed "
        "read, or count this author equality check as independent linguistic review."
    ),
    "limits": (
        "The strict73-file delivery gate remains failed:72 files were returned. The bounded "
        "completion attempt made zero tool calls and added no evidence. Its report and trace "
        "remain preserved. This disposition permits the remaining independent facet review; "
        "it is not final batch acceptance or publication."
    ),
}
path = runs / "gpt-confirmation-coverage.json"
assert not path.exists()
path.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"snapshot": head, "returnedFiles": 72, "unreadDerivedExtracts": 1,
                  "authorVerifiedMappingPairs": 39, "retryPlanned": False}))
