"""Extend the immutable author plan with corrected-snapshot and follow-up inputs."""
import hashlib
import json
import subprocess
from pathlib import Path

F = Path(__file__).parent
SNAPSHOT = "87919d6d087083f727bf01fd30513ef7aa9c5110"
sha = lambda raw: hashlib.sha256(raw).hexdigest()
initial = F / "b205-author-custody.json"
assert sha(initial.read_bytes()) == "a1804f82fc6dd1062c1537629e470a175ecb01b0f75292a83ead58f84e048b89"
plan = json.loads(initial.read_bytes())
entries, raw_map, excluded = plan["files"], plan["rawInputMap"], plan["excludedGeneratedBinaries"]
assert plan["snapshot"] == "1319c8e35ea327d6c9742c0a6ca7d9d3b1a875b1"
checked = {}


def track(name, expected=None):
    source = F.joinpath(*name.split("/")).resolve()
    assert source.is_relative_to(F.resolve()) and source.is_file(), name
    raw = source.read_bytes()
    digest = sha(raw)
    assert expected is None or digest == expected, name
    checked[name] = digest
    if source.suffix in {".bin", ".jar", ".zip"}:
        excluded[name] = {
            "sha256": digest, "bytes": len(raw),
            "disposition": "Generated input or compiler/archive output stays local. Preserve its hash, exact source, serialization code and execution bindings.",
        }
    elif name in raw_map:
        assert raw_map[name]["sha256"] == digest, name
    else:
        target = f"evidence/raw/{len(raw_map) + 1:03d}-{source.name}"
        assert target not in entries, target
        entries[target] = {"source": name, "sha256": digest, "bytes": len(raw)}
        raw_map[name] = {"archive": target, "sha256": digest}


checks_raw = subprocess.check_output([
    "git", "show", SNAPSHOT + ":docs/n1-sources/batch-205-review-checks.json",
])
checks = json.loads(checks_raw)
assert checks["contentVersion"] == "0f55c38aad02f21e"
for name, expected in checks["artifactBindings"].items():
    track(name, expected)
packet = F / ("b205-confirmation-" + SNAPSHOT[:12])
inventory_raw = (packet / "inventory.json").read_bytes()
assert sha(inventory_raw) == "d23c783132991e131a721b51bfadb5a0ffc7005bfa9c9f969378d7937ed199ed"
inventory = json.loads(inventory_raw)
for leaf in [*inventory, "inventory.json"]:
    source = packet / leaf
    raw = source.read_bytes()
    if leaf in inventory:
        assert sha(raw) == inventory[leaf]["sha256"], leaf
    target = "evidence/confirmation/" + leaf
    assert target not in entries
    entries[target] = {
        "source": source.relative_to(F).as_posix(), "sha256": sha(raw), "bytes": len(raw),
    }
plan["packetFiles"] += len(inventory) + 1
for folder in (
    "b205-review-context-v1",
    "b205-corrections-draft-v1",
    "b205-native-words-review-v3",
    "b205-native-reading/review-corrections-v1",
    "b205-native-meaning/review-corrections-v1",
    "b205-review-runs",
):
    paths = sorted(path for path in (F / folder).rglob("*") if path.is_file())
    assert paths, folder
    for path in paths:
        assert path.suffix in {".json", ".txt", ".tsv", ".md", ".xml", ".diff",
                               ".py", ".kt", ".jar", ".bin"}, path
        track(path.relative_to(F).as_posix())
for name in (
    "b205-review-correction-package-v2.txt",
    "b205-manifest-" + SNAPSHOT[:12] + ".json",
    "b205-review-corrections-v1-preview/cache-reuse.json",
    "b205-draft-readability-review-corrections-v1/results.json",
    "b205-review-readability-effective.py",
    "b205_confirmation_packet.py", "b205_confirmation_boundary.py",
    "b205_confirmation_receipt.py", "b205_confirmation_extra.py",
    "b205_corrected_custody.py",
    "b205_review_receipt.py", "b205_extra_review_receipt.py",
    "b193_review_receipt.py", "b200_extra_review_receipt.py",
    "b203_review_receipt.py", "b203_extra_review_receipt.py",
    "b204_review_receipt.py", "b204_extra_review_receipt.py",
    "b191_packet.py",
):
    track(name)
for row in entries.values():
    assert sha(F.joinpath(*row["source"].split("/")).read_bytes()) == row["sha256"], row["source"]
assert len(entries) == plan["packetFiles"] + len(raw_map)
destination = Path.cwd() / "docs" / "n1-reviews" / "batch-205-closure"
longest = max(len(str(destination.joinpath(*name.split("/")))) for name in entries)
assert longest < 260
try:
    track("b205_confirmation_packet.py", "0" * 64)
except AssertionError:
    negative = "Corrupt expected input hash rejected before adding a binding."
else:
    raise AssertionError("Corrupt evidence expectation accepted")
plan.update(
    correctedSnapshot=SNAPSHOT,
    previousPlanSha256=sha(initial.read_bytes()),
    correctedChecksGitSha256=sha(checks_raw),
    checkedCorrectionInputs=checked,
    negativeControl=negative,
    payloadBytes=sum(row["bytes"] for row in entries.values()),
    longestPlannedAbsolutePath=longest,
    limits="Additive custody preparation, not acceptance. Initial evidence, corrected proofs and bounded confirmation packet are included. Confirmation execution receipts, acceptance, integration and public delivery still require final bindings.",
)
out = F / "b205-corrected-custody.json"
assert not out.exists(), out
out.write_text(json.dumps(plan, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({
    "snapshot": SNAPSHOT, "packetFiles": plan["packetFiles"],
    "plannedFiles": len(entries), "rawBindings": len(raw_map),
    "excludedGeneratedBinaries": len(excluded), "payloadBytes": plan["payloadBytes"],
    "longestAbsolutePath": longest, "sha256": sha(out.read_bytes()),
}))
