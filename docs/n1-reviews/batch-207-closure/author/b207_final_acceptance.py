"""Add the bounded comparison-delivery audit without replacing original acceptance."""
import hashlib
import json
from pathlib import Path

F = Path(__file__).parent
sha = lambda raw: hashlib.sha256(raw).hexdigest()
original = F / "b207-acceptance.json"
assert sha(original.read_bytes()) == "da1fe71b021fe519bf23f73e621d386bd003a08451d8485ebfa1664814f5d42d"
record = json.loads(original.read_bytes())
proof_path = F / "b207-review-runs" / "consistency" / "initial" / "comparison-delivery.json"
proof = json.loads(proof_path.read_bytes())
assert sha(proof_path.read_bytes()) == "e2096ce3aaf68a8a1bc17efdfa09bf7e83467c83b6b6b5085087beab826a6af3"
assert proof["snapshot"] == record["initialSnapshot"]
assert proof["receiptSha256"] == record["receipts"]["consistency"]["initial"]["sha256"]
assert len(proof["completeArticles"]) == 40
record["originalAcceptance"] = {"file": original.name, "sha256": sha(original.read_bytes())}
record["auditedComparisonBodyDelivery"]["consistency"] = sorted(proof["completeArticles"])
record["comparisonDeliverySupplements"] = [{
    "path": proof_path.relative_to(F).as_posix(), "sha256": sha(proof_path.read_bytes()),
    "scope": (
        "Forty complete comparison articles exactly present in successful recorded shell results "
        "or contiguous returned view ranges. This is a lower bound, not a contradiction of the "
        "reviewer's larger reported scope, nor a claim that all97 supplied comparisons were read."
    ),
}]
record["comparisonDeliveryLimit"] = (
    "Exact complete returned text and audited direct-view ranges establish delivery lower bounds "
    "of five/forty/zero comparison articles for correctness/consistency/comprehensibility. "
    "Other read methods and blank boundary lines are not inferred. GPT's reported scope also "
    "includes three Git-read articles absent from the97-file comparison packet. "
    "These counts do not alter the separately verified complete17-article shared sample, "
    "prove comprehension or certify the unassigned comparisons."
)
raw = (json.dumps(record, ensure_ascii=False, indent=2) + "\n").encode()
target = F / "b207-acceptance-v2.json"
assert not target.exists()
target.write_bytes(raw)
print(json.dumps({"snapshot": record["snapshot"], "sha256": sha(raw),
                  "serialSegments": len(record["execution"]["reviewIntervals"]),
                  "comparisonDeliveryLowerBounds": {
                      facet: len(rows) for facet, rows in record["auditedComparisonBodyDelivery"].items()},
                  "actionableOpenFindings": record["actionableOpenFindings"]}))
