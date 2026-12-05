"""Extend the accepted B200 pair inventory without treating reused pairs as new."""
import hashlib
import json
import subprocess
from pathlib import Path

F = Path(__file__).parent
source = Path(r"C:\Users\romanko\.copilot\session-state\08539ac5-45ce-40ef-908f-2cd9a0b6eda3\files\b200-combined-pair-inventory-20a0dc46.json")
sha = lambda raw: hashlib.sha256(raw).hexdigest()
raw = source.read_bytes()
assert sha(raw) == "4dffb27d99c2abfe65d42ae301867521987ff25dc5503e3dca4a77c3b7e44d08"
accepted = json.loads(raw)
snapshot = "39c357fdff8467546d66eb18c2460b8c25e2408a"
base = "20a0dc460f0ec0c8fcc42fc3c99fa2508023edc3"
assert accepted["revision"] == base
ledger_raw = subprocess.check_output([
    "git", "show", snapshot + ":docs/n1-sources/batch-201-progress.json"
])
ledger = json.loads(ledger_raw)
assert ledger["baseCommit"] == ledger["selectionBase"] == base
before = {tuple(pair) for pair in accepted["requiredPairs"]}
batch = {tuple(pair) for pair in ledger["requiredReciprocalPairs"]}
assert len(before) == accepted["afterPairs"] == 2078
assert len(batch) == len(ledger["requiredReciprocalPairs"]) == 20
assert all(len(pair) == 2 and pair[1].startswith("words/") for pair in before | batch)
record = {
    "base": base, "candidate": snapshot, "acceptedBaseInventorySha256": sha(raw),
    "candidateLedgerSha256": sha(ledger_raw),
    "beforePairs": len(before), "candidatePairs": len(before | batch),
    "batchRows": len(batch), "newDistinctPairs": sorted(batch - before),
    "alreadyRequiredPairs": sorted(batch & before),
    "requiredPairs": sorted(before | batch),
    "runtimePublished": False,
    "limits": [
        "Exact set extension of the coordinator's accepted B200 inventory, not an independent reconstruction of all historical ledgers.",
        "This counts distinct required kanji-word pairs, not articles, source rows or incidental mentions.",
        "The candidate is unpublished; accepted global delivery remains at the B200 boundary.",
        "Pair membership alone is not proof of correct readings, lexical allocation or reciprocal links; the batch auditor and linguistic reviews have separate scopes."
    ],
}
out = F / ("b201-reciprocal-boundary-" + snapshot[:12] + ".json")
encoded = (json.dumps(record, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
if out.exists():
    assert out.read_bytes() == encoded
else:
    out.write_bytes(encoded)
print(json.dumps({
    "acceptedPairs": len(before), "candidatePairs": len(before | batch),
    "newDistinctPairs": len(batch - before), "alreadyRequiredPairs": sorted(batch & before),
    "recordSha256": sha(encoded),
}, ensure_ascii=False))
