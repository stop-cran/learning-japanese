"""Rehash the retained exact-pin source without claiming another retrieval."""
import hashlib
import json
from pathlib import Path

F, ROOT = Path(__file__).parent, Path.cwd()
old_path = F / "b200-native-source-binding.json"
old = json.loads(old_path.read_bytes())
old_directory = Path(old["sourceDirectory"])
out = F / "b201-native-source-c253e650"
out.mkdir(exist_ok=False)
sha = lambda value: hashlib.sha256(value).hexdigest()
for row in old["sourceFiles"]:
    raw = (old_directory / row["file"]).read_bytes()
    assert sha(raw) == row["sha256"]
    assert hashlib.sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest() == row["gitBlob"]
    (out / row["file"]).write_bytes(raw)
    row["previousRetrievalDescription"] = row["retrieval"]
    row["retrieval"] = "Rehashed retained immutable c253e650 bytes; no new network retrieval in B201."
for name, digest in old["retrievalReceipts"].items():
    raw = (old_directory / name).read_bytes()
    assert sha(raw) == digest
    (out / name).write_bytes(raw)
for name, digest in old["identicalSelectorInputs"].items():
    assert sha((F / name).read_bytes()) == digest
manifest = json.loads((ROOT / "manifest.json").read_bytes())
record = {
    **old,
    "contentSnapshot": None,
    "contentVersion": manifest["contentVersion"],
    "uncommittedChangesIncluded": True,
    "baseCommit": "20a0dc460f0ec0c8fcc42fc3c99fa2508023edc3",
    "sourceDirectory": str(out),
    "inheritedBindingSha256": sha(old_path.read_bytes()),
    "limits": [
        "All eleven sources and the retained retrieval receipts were rehashed, not freshly retrieved. Original retrieval descriptions are retained separately.",
        "Source identity is not native execution, semantic port-equivalence proof or installed-device evidence.",
        "Python proof metadata retains its older revision labels. The three exact selector input hashes match the c253e650 source bytes.",
        "The B201 forty-pair JVM witness is separate; its actual parser/entity/WordQuizBuilder extraction retains documented stand-ins, not Room/Compose/device execution.",
    ],
}
destination = F / "b201-native-source-binding.json"
assert not destination.exists()
destination.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8")
print(json.dumps({"sourceFiles": len(record["sourceFiles"]), "selectorInputs": 3,
                  "androidSnapshot": record["androidSnapshot"],
                  "contentVersion": manifest["contentVersion"]}))
