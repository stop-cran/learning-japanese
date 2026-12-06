"""Verify exact integrated Git exports and the existing indexed-package limits."""
import hashlib
import io
import json
import subprocess
import sys
import tarfile
from pathlib import Path

ROOT, F = Path.cwd(), Path(__file__).parent
SNAPSHOT = "e89a4bad066755c911e20b73a579fd5e21396e9d"
REVIEWED = "0633ae36089d0a86b6a6ca195966d195c9daff58"
BASE = "455662043a617ef047ef35e0768751acd1770fbe"
sha = lambda raw: hashlib.sha256(raw).hexdigest()
git = lambda *args: subprocess.check_output(
    ["git", "-c", "core.quotepath=false", *args], cwd=ROOT)
assert git("rev-parse", "HEAD").decode().strip() == SNAPSHOT
assert git("rev-parse", "HEAD^1").decode().strip() == REVIEWED
assert git("rev-parse", "HEAD^2").decode().strip() == BASE
assert not git("status", "--porcelain").strip()
out = F / ("b204-manifest-" + SNAPSHOT[:12] + ".json")
package_prefix = "b204-integrated-packages-" + SNAPSHOT[:12]
assert not out.exists() and not (F / (package_prefix + "-command.json")).exists()
manifest_raw = git("show", SNAPSHOT + ":manifest.json")
manifest = json.loads(manifest_raw)
assert manifest["contentVersion"] == "24866b2b421921ee"
assert (ROOT / "manifest.json").read_bytes() == manifest_raw
archive_raw = git("-c", "core.autocrlf=false", "archive", "--format=tar", SNAPSHOT)
with tarfile.open(fileobj=io.BytesIO(archive_raw), mode="r:") as archive:
    names = [m.name for m in archive.getmembers() if m.isfile()]
    assert len(names) == len(set(names))
    assert not any(n.startswith(("docs/", "tools/", ".github/")) for n in names)
    binary_sections = {"images", "audio", "listeningTaskAudio",
                       "listeningTaskImages", "readingImages"}
    checked = 0
    for section, mapping in manifest.items():
        if not isinstance(mapping, dict):
            continue
        for name, digest in mapping.items():
            raw = archive.extractfile(name).read()
            if section not in binary_sections:
                raw = raw.replace(b"\r\n", b"\n")
            assert sha(raw) == digest, (section, name)
            checked += 1
    assert archive.extractfile("manifest.json").read() == manifest_raw


def flatten(value):
    return {(section, name): digest for section, rows in value.items()
            if isinstance(rows, dict) for name, digest in rows.items()}


before = flatten(json.loads(git("show", BASE + ":manifest.json")))
prior = flatten(json.loads(git("show", REVIEWED + ":manifest.json")))
after = flatten(manifest)
added = after.keys() - before.keys()
removed = before.keys() - after.keys()
modified = [key for key in before.keys() & after.keys() if before[key] != after[key]]
integration_changed = [key for key in prior if prior[key] != after[key]]
assert checked == 11290 and len(names) == 11298
assert len(added) == 18 and len(modified) == 6 and not removed
assert prior.keys() == after.keys()
assert {name for _, name in integration_changed} == {"words/ちょっと.md", "words/少し.md"}
record = {
    "snapshot": SNAPSHOT, "baseCommit": BASE, "learnerReviewedSnapshot": REVIEWED,
    "archiveSha256": sha(archive_raw),
    "archiveOptions": ["-c", "core.autocrlf=false", "archive", "--format=tar"],
    "manifestSha256": sha(manifest_raw), "contentVersion": manifest["contentVersion"],
    "manifestFilesMap": len(manifest["files"]), "verifiedRuntimeHashes": checked,
    "exportedRegularFiles": len(names), "addedRuntimePaths": len(added),
    "modifiedRuntimePaths": len(modified), "removedRuntimePaths": len(removed),
    "changedSinceLearnerReview": [name for _, name in sorted(integration_changed)],
    "limits": "Local immutable integrated Git archive, not the public GitHub ZIP or anonymous indexed-package download. B204 learner blobs are unchanged; upstream's two word changes are retained. No delivery credit.",
}
command = [sys.executable, "-B", "-X", "utf8", r"tools\content_packages.py",
           "check", "--commit", SNAPSHOT]
result = subprocess.run(command, cwd=ROOT, capture_output=True)
(F / (package_prefix + ".txt")).write_bytes(result.stdout + result.stderr)
(F / (package_prefix + "-command.json")).write_text(
    json.dumps({"command": command, "exitCode": result.returncode}, indent=2) + "\n",
    "utf-8", newline="\n")
assert result.returncode == 0, (result.stdout + result.stderr).decode("utf-8")
assert SNAPSHOT in result.stdout.decode("utf-8")
assert "total 11291 files" in result.stdout.decode("utf-8")
assert not git("status", "--porcelain").strip()
out.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps(record, ensure_ascii=False))
print(result.stdout.decode("utf-8"), end="")
