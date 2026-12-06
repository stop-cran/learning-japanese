"""Bind the coordinator's qualified source comparison to B205's existing replay."""
from pathlib import Path
import hashlib
import json
import subprocess
import yaml

F = Path(__file__).parent
C = F.parent.parent / "08539ac5-45ce-40ef-908f-2cd9a0b6eda3" / "files"
SNAPSHOT = "1319c8e35ea327d6c9742c0a6ca7d9d3b1a875b1"
names = ("n1-native-upstream-rebind-fb79ecd8.json", "n1-native-upstream-rebind-fb79ecd8-followup.json")
raw = {name: (C / name).read_bytes() for name in names}
data, followup = (json.loads(raw[name]) for name in names)
sha = lambda value: hashlib.sha256(value).hexdigest()
assert followup["qualifies"] == names[0]
assert sha(raw[names[0]]) == followup["qualifiedSha256"]
assert len(followup["comparison"]["changedPaths"]) == followup["correction"]["actualFileCount"] == 28
assert followup["correction"]["previousFileCount"] == 29
assert not any(p.endswith("/KanjiReadings.kt") for p in followup["comparison"]["changedPaths"])
native_dir = F / "b205-native-source-preselection-v1"
native_raw = (native_dir / "receipt.json").read_bytes()
native = json.loads(native_raw)
assert native["observedMain"] == data["androidAfter"] == "fb79ecd86659cbb8f6e458aee1acbe6e85cc4f20"
for name, row in native["bindings"].items():
    assert sha((native_dir / name).read_bytes()) == row["sha256"]
assert data["wordSelectorSource"]["afterSha256"] == native["bindings"]["Words.kt"]["sha256"]
assert data["wordSelectorSource"]["beforeSha256"] == native["bindings"]["Words.kt"]["retainedSha256"]
assert followup["contentRevision"] == data["contentRevision"] == "03ab49d3433cd84540495b3de317877f33a68f0f"
bindings = {}
for word, row in followup["existingTypingAlternativeBindings"].items():
    blob = subprocess.check_output(["git", "show", SNAPSHOT + ":" + row["path"]])
    assert sha(blob) == row["sha256"]
    meta = yaml.safe_load(blob.decode("utf-8").split("---", 2)[1])
    assert {k: meta[k] for k in ("word", "reading", "typing_alternatives")} == {
        k: row[k] for k in ("word", "reading", "typing_alternatives")
    }
    bindings[word] = row
assert set(bindings) == {"ちょっと", "少し"}
assert bindings["ちょっと"]["typing_alternatives"] == [bindings["少し"]["word"]]
assert bindings["少し"]["typing_alternatives"] == [bindings["ちょっと"]["word"]]
out = F / "b205-native-upstream-custody"
assert not out.exists()
out.mkdir()
for name, value in raw.items():
    (out / name).write_bytes(value)
record = {
    "snapshot": SNAPSHOT,
    "coordinatorRecords": {name: {"sha256": sha(value), "bytes": len(value)} for name, value in raw.items()},
    "writerNativeBinding": {"path": "b205-native-source-preselection-v1/receipt.json", "sha256": sha(native_raw)},
    "boundCurrentSourceHashes": {name: row["sha256"] for name, row in native["bindings"].items()},
    "exactCurrentPrimaryBindings": bindings,
    "comparisonCorrection": "Original 29-file numeral is preserved and qualified by the 28-path followup; all three comparison commits remain in that followup.",
    "limits": [
        "Mechanical custody and exact current Git/source binding, not another native run or independent content review.",
        "The coordinator's before/after comparison is carried evidence; the writer's existing four native witnesses use their separately recorded current sources.",
        "No ContentParser whole-file equality, parser/import/entity/database execution, typed-answer grading, UI or physical-device certification is claimed.",
        "This Type-only change is not a resolution of the separate alternate Reading-choice issue."
    ],
}
(out / "binding.json").write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"snapshot": SNAPSHOT, "coordinatorRecords": record["coordinatorRecords"],
                  "primaryBindings": len(bindings), "bindingSha256": sha((out / "binding.json").read_bytes())}))
