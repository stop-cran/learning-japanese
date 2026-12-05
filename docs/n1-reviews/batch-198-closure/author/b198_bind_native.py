"""Bind retained Android source blobs without claiming a fresh retrieval or native run."""
import hashlib
import json
from pathlib import Path

files = Path(__file__).parent
directory = files / "b197-pool-callers-3944f78a8a81"
sha = lambda data: hashlib.sha256(data).hexdigest()
initial = json.loads((directory / "receipt.json").read_bytes())
rows = list(initial["files"])
receipts = ["receipt.json", "mapping-receipt.json", "padding-receipt.json",
            "stack-mapping-receipt.json"]
for name in receipts[1:]:
    value = json.loads((directory / name).read_bytes())
    records = value if isinstance(value, list) else [value]
    assert all(row["snapshot"] == initial["snapshot"] for row in records)
    rows.extend(records)
assert len(rows) == 10 and len({row["path"] for row in rows}) == 10
for row in rows:
    data = (directory / Path(row["path"]).name).read_bytes()
    assert sha(data) == row["sha256"], row["path"]
    assert len(data.decode("utf-8").splitlines()) == row["lines"], row["path"]
models = {}
for name in ("Words", "KanjiReadings"):
    model_source = files / ("b192-native-" + name + ".kt")
    assert model_source.read_bytes() == (directory / (name + ".kt")).read_bytes()
    models[model_source.name] = sha(model_source.read_bytes())
record = {
    "contentSnapshot": "181eda62b441b4be3b8df5c191a7a81acfed2cc5",
    "repository": initial["repository"],
    "androidSnapshot": initial["snapshot"],
    "sourceDirectory": str(directory),
    "sourceFiles": rows,
    "retrievalReceipts": {name: sha((directory / name).read_bytes()) for name in receipts},
    "identicalSelectorInputs": models,
    "limits": [
        "Rehashed retained immutable source, not a new network retrieval.",
        "Contains source and retrieval receipts only; no previous review findings are supplied.",
        "Source identity is not a native execution, a semantic port-equivalence proof or installed-device evidence.",
    ],
}
out = files / "b198-native-source-binding.json"
assert not out.exists()
out.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8")
print(json.dumps({"androidSnapshot": initial["snapshot"], "verifiedFiles": len(rows),
                  "identicalSelectorSources": len(models)}))
