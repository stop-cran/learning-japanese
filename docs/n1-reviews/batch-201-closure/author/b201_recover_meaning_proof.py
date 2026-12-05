"""Recover the initial proof only if its frozen byte hash can be reproduced exactly."""
import copy
import hashlib
import json
from pathlib import Path

F, ROOT = Path(__file__).parent, Path.cwd()
sha = lambda data: hashlib.sha256(data).hexdigest()
initial = F / "b201-meaning-regressions.json"
raw = initial.read_bytes()
assert sha(raw) == "ebe47795c56845be122d7a4031fd00ce47e39eedaa429cc60f4ced30c91598dc"
current = json.loads(raw)
assert len(current["pairs"]) == 43 and len(current["targets"]) == 86
raw_final = F / "b201-review-meaning-completed-before-wrapper-error.json"
assert not raw_final.exists()
raw_final.write_bytes(raw)

packet = F / "b201-mechanical-39c357fdff84"
inventory = json.loads((packet / "inventory.json").read_bytes())
for name, entry in inventory.items():
    assert sha((packet / name).read_bytes()) == entry["sha256"], name

compact = json.loads("".join(p.read_text("utf-8") for p in sorted(packet.glob("meaning-pairs-*.txt"))))
labels = {}
for path in sorted(packet.glob("labels-*.txt")):
    for line in path.read_text("utf-8").splitlines():
        identifier, text = line.split(" ", 1)
        word, title = text.split(" — ", 1)
        assert identifier not in labels
        labels[identifier] = {"word": word, "title": title}
assert len(labels) == 2911 and len(compact["pairs"]) == 40
vectors = {}
for path in sorted(packet.glob("target-*-01.txt")):
    prefix = path.name[:-6]
    value = json.loads("".join(p.read_text("utf-8") for p in sorted(packet.glob(prefix + "*.txt"))))
    vectors[value["target"]] = {
        key: [labels[identifier] for identifier in identifiers]
        for key, identifiers in value["vectors"].items()
    }
assert len(vectors) == 33

preserved = json.loads((F / "b201-proofs-curation" / initial.name).read_bytes())
rows = {(row["target"], row["forbidden"]): row for row in current["targets"]}
recovered = copy.deepcopy(preserved)
recovered.update(pairs=compact["pairs"], targets=[], partialPoolChecks=compact["partialPoolChecks"],
                 sampledBeforeAndAfterDraws=400 * len(compact["pairs"]),
                 nativeRevision=compact["nativeRevision"], limits=compact["limits"])
for first, second in compact["pairs"]:
    for target, forbidden in ((first, second), (second, first)):
        row = copy.deepcopy(rows[target, forbidden])
        row.update(vectors[target])
        recovered["targets"].append(row)
text = json.dumps(recovered, ensure_ascii=False, indent=2) + "\n"
expected = json.loads((F / "b201-review-freeze.json").read_bytes())["evidenceSha256"][initial.name]
variants = [text.encode("utf-8"), text.replace("\n", "\r\n").encode("utf-8")]
matches = [data for data in variants if sha(data) == expected]
assert len(matches) == 1, {
    "expected": expected,
    "candidateHashes": [sha(data) for data in variants],
    "action": "No initial proof replacement was written.",
}
initial.write_bytes(matches[0])

manifest_bytes = (ROOT / "manifest.json").read_bytes()
manifest = json.loads(manifest_bytes)
assert manifest["contentVersion"] == "53b2f55f4b9cc825"
capture_path = F / "b201-author-draft-review-final.json"
capture = json.loads(capture_path.read_bytes())
for name, digest in capture["files"].items():
    assert sha((ROOT / name).read_bytes()) == digest, name
native_source = F / "b192-native-Words.kt"
assert sha(native_source.read_bytes()) == current["nativeSourceSha256"]
current.update(
    nativeRevision="3944f78a8a812e8e1c3ec5c3825eaf05dcbacab5",
    nativeSourceSha256=sha(native_source.read_bytes()),
    baseCommit=capture["baseCommit"], observedHead=capture["observedHead"],
    uncommittedChangesIncluded=True, contentVersion=manifest["contentVersion"],
    manifestSha256=sha(manifest_bytes), captureSha256=sha(capture_path.read_bytes()),
    nativeSourceBindingSha256=sha((F / "b201-native-source-binding.json").read_bytes()),
    boundRuntimeSourceRevision="c253e650ab5bdab2ceb1d20d2f5183dd7f40aa07",
    executionNote="All 43 pair computations completed before a filename-only wrapper footer failed. The completed raw result is preserved separately. This envelope adds the intended historical port-source attribution and current immutable input bindings; it does not rerun or relabel the initial 40-pair proof.",
)
final = F / "b201-review-meaning-regressions.json"
assert not final.exists()
final.write_text(json.dumps(current, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
receipt = {
    "cause": "A nested retained wrapper generated its old output filename after the outer replacement, overwriting the initial convenience JSON before the footer failed.",
    "originalInitialSha256": expected,
    "restoredInitialSha256": sha(initial.read_bytes()),
    "restoration": "Lossless initial label vectors, pair/partial records and scalar fields reconstruct the frozen bytes exactly. Counterfactual flags from the completed run are unchanged because the fixture removes every new-word guard; the frozen SHA verifies the entire reconstruction.",
    "frozenMechanicalPayloadsRehashed": len(inventory),
    "completedFinalRawSha256": sha(raw),
    "boundFinalSha256": sha(final.read_bytes()),
    "limits": "The original raw file was not continuously preserved; this is an explicit byte-verified recovery. Frozen initial packets and all reviewer reports were untouched. No new linguistic or native/device acceptance is inferred.",
}
(F / "b201-meaning-proof-recovery.json").write_text(
    json.dumps(receipt, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps(receipt))
