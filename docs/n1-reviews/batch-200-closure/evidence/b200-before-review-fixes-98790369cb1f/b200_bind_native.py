"""Bind the retained and newly retrieved caller sources to the accepted Android pin."""
import base64
import datetime
import difflib
import hashlib
import json
import subprocess
from pathlib import Path

files = Path(__file__).parent
old = files / "b197-pool-callers-3944f78a8a81"
cached = files / "issue73-supported-native-c253e650"
revision = "c253e650ab5bdab2ceb1d20d2f5183dd7f40aa07"
out = files / "b200-native-source-c253e650"
out.mkdir()
sha = lambda raw: hashlib.sha256(raw).hexdigest()
initial = json.loads((old / "receipt.json").read_bytes())
rows = list(initial["files"])
for name in ("mapping-receipt.json", "padding-receipt.json", "stack-mapping-receipt.json"):
    value = json.loads((old / name).read_bytes())
    rows.extend(value if isinstance(value, list) else [value])
assert len(rows) == len({row["path"] for row in rows}) == 10
retained = {
    row["path"]: row
    for name in ("retrieval.json", "retrieval-02.json")
    for row in json.loads((cached / name).read_bytes())["files"]
}
records, changes = [], []
for row in rows:
    path = row["path"]
    basename = path.rsplit("/", 1)[-1]
    original = (old / basename).read_bytes()
    assert sha(original) == row["sha256"], path
    if path in retained:
        prior = retained[path]
        raw = cached.joinpath(*path.split("/")).read_bytes()
        assert sha(raw) == prior["sha256"]
        blob = prior["blob"]
        origin = "Rehashed retained immutable c253e650 retrieval; no new network request."
    else:
        value = json.loads(subprocess.check_output([
            "gh", "api", f"repos/stop-cran/kanji-cards-android/contents/{path}?ref={revision}",
        ]))
        assert value["path"] == path and value["encoding"] == "base64"
        raw = base64.b64decode(value["content"])
        blob = value["sha"]
        origin = "Fresh serial REST retrieval at the exact pinned revision."
    assert hashlib.sha1(f"blob {len(raw)}".encode() + b"\0" + raw).hexdigest() == blob
    (out / basename).write_bytes(raw)
    records.append({
        "path": path, "file": basename, "gitBlob": blob, "sha256": sha(raw),
        "bytes": len(raw), "lines": len(raw.decode("utf-8").splitlines()),
        "retrieval": origin, "identicalToPriorPin": raw == original,
    })
    if raw != original:
        changes.extend(difflib.unified_diff(
            original.decode("utf-8").splitlines(keepends=True),
            raw.decode("utf-8").splitlines(keepends=True),
            fromfile=initial["snapshot"] + ":" + path, tofile=revision + ":" + path,
        ))
for name in ("Words", "KanjiReadings"):
    assert (out / (name + ".kt")).read_bytes() == (files / ("b192-native-" + name + ".kt")).read_bytes()
(out / "changes.diff").write_text("".join(changes), "utf-8", newline="\n")
record = {
    "androidSnapshot": revision, "priorAndroidSnapshot": initial["snapshot"],
    "repository": initial["repository"], "observedAt": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "files": records, "diffSha256": sha((out / "changes.diff").read_bytes()),
    "limits": [
        "Exact pinned-source identity/caller comparison, not native execution or installed-device evidence.",
        "The current default-branch head is not asserted; c253e650 is the accepted #73 implementation pin.",
        "Changed caller passages require inspection before concluding that selector pool construction is unchanged.",
    ],
}
(out / "receipt.json").write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n",
                                "utf-8", newline="\n")
print(json.dumps({
    "files": len(records), "identical": sum(row["identicalToPriorPin"] for row in records),
    "changed": [row["path"] for row in records if not row["identicalToPriorPin"]],
    "retained": sum(row["retrieval"].startswith("Rehashed") for row in records),
}, ensure_ascii=False))
