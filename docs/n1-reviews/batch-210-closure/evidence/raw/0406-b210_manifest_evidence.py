"""Verify committed B210 runtime hashes and emit a small exact manifest delta."""
import hashlib
import io
import json
import subprocess
import tarfile
from pathlib import Path

root = Path.cwd()
files = Path(__file__).parent
head = subprocess.check_output(["git", "-c", "core.longpaths=true", "rev-parse", "HEAD"]).decode().strip()
assert not subprocess.check_output(["git", "-c", "core.longpaths=true", "status", "--porcelain"]).strip()
def blob(ref, name):
    return subprocess.check_output(["git", "-c", "core.longpaths=true", "show", f"{ref}:{name}"])

ledger = json.loads(blob(head, "docs/n1-sources/batch-210-progress.json"))
base = ledger["baseCommit"]
current = json.loads(blob(head, "manifest.json"))
previous = json.loads(blob(base, "manifest.json"))
binary = {"images", "audio", "listeningTaskAudio", "listeningTaskImages", "readingImages"}
expected = {}
for section, values in current.items():
    if isinstance(values, dict):
        for path, digest in values.items():
            assert path not in expected
            expected[path] = (digest, section in binary)
verified = set()
with tarfile.open(fileobj=io.BytesIO(subprocess.check_output(["git", "-c", "core.longpaths=true", "archive", head]))) as archive:
    for member in archive:
        if member.name not in expected:
            continue
        assert member.isfile(), member.name
        data = archive.extractfile(member).read()
        digest, raw = expected[member.name]
        if not raw:
            data = data.replace(b"\r\n", b"\n")
        assert hashlib.sha256(data).hexdigest() == digest, member.name
        verified.add(member.name)
assert verified == set(expected), sorted(set(expected) - verified)
changes = []
for section in sorted(set(current) | set(previous)):
    before, after = previous.get(section, {}), current.get(section, {})
    if not isinstance(before, dict) or not isinstance(after, dict):
        continue
    for path in sorted(set(before) | set(after)):
        if before.get(path) != after.get(path):
            changes.append({"section": section, "path": path, "before": before.get(path), "after": after.get(path)})
result = {"snapshot": head, "baseCommit": base, "baseContentVersion": previous["contentVersion"],
          "contentVersion": current["contentVersion"],
          "manifestSha256": hashlib.sha256(blob(head, "manifest.json")).hexdigest(),
          "verifiedRuntimeHashes": len(verified), "missingOrMismatchedRuntimePaths": [],
          "addedRuntimePaths": sum(row["before"] is None for row in changes),
          "modifiedRuntimePaths": sum(row["before"] is not None and row["after"] is not None for row in changes),
          "removedRuntimePaths": sum(row["after"] is None for row in changes),
          "changes": changes,
          "limits": "Exact committed local Git archive and current generator hashing rules; not the future GitHub ZIP, live loader, Android or phone acceptance. Publication has separate exact-commit CI and immutable-ZIP gates."}
out = files / ("b210-manifest-" + head[:12] + ".json")
assert not out.exists(), out
out.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", "utf-8")
print(json.dumps({key: value for key, value in result.items() if key != "changes"}))
