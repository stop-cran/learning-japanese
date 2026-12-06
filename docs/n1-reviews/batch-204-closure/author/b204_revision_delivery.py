"""Verify the immutable revised runtime and its indexed package budgets."""
from pathlib import Path
import hashlib
import io
import json
import subprocess
import sys
import tarfile

ROOT, F = Path.cwd(), Path(__file__).parent
SNAPSHOT = "0633ae36089d0a86b6a6ca195966d195c9daff58"
INITIAL = "33545cd8713e21c077d80b8c9db8cc82700bb4ff"
BASE = "46ef1be9ba5f64e828dbd90c276537193a7894f1"
sha = lambda raw: hashlib.sha256(raw).hexdigest()
git = lambda *args: subprocess.check_output(
    ["git", "-c", "core.quotepath=false", *args], cwd=ROOT
)
assert git("rev-parse", "HEAD").decode().strip() == SNAPSHOT
assert not git("status", "--porcelain").strip()
out = F / ("b204-manifest-" + SNAPSHOT[:12] + ".json")
package_prefix = "b204-confirm-packages-" + SNAPSHOT[:12]
assert not out.exists() and not (F / (package_prefix + "-command.json")).exists()
manifest_raw = git("show", SNAPSHOT + ":manifest.json")
manifest = json.loads(manifest_raw)
assert manifest["contentVersion"] == "53ee7b2312be6034"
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
prior = flatten(json.loads(git("show", INITIAL + ":manifest.json")))
after = flatten(manifest)
added = after.keys() - before.keys()
removed = before.keys() - after.keys()
modified = [key for key in before.keys() & after.keys() if before[key] != after[key]]
revision_modified = [key for key in prior if prior[key] != after[key]]
assert checked == 11290 and len(names) == 11298
assert len(added) == 18 and len(modified) == 6 and not removed
assert prior.keys() == after.keys() and len(revision_modified) == 12
record = {
    "snapshot": SNAPSHOT, "baseCommit": BASE, "initialReview": INITIAL,
    "archiveSha256": sha(archive_raw),
    "archiveOptions": ["-c", "core.autocrlf=false", "archive", "--format=tar"],
    "manifestSha256": sha(manifest_raw), "contentVersion": manifest["contentVersion"],
    "manifestFilesMap": len(manifest["files"]), "verifiedRuntimeHashes": checked,
    "exportedRegularFiles": len(names), "addedRuntimePaths": len(added),
    "modifiedRuntimePaths": len(modified), "removedRuntimePaths": len(removed),
    "changedSinceInitialReview": [name for _, name in sorted(revision_modified)],
    "limits": "Local immutable Git archive, not the post-publication GitHub ZIP or anonymous indexed-package download. No delivery credit.",
}
out.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n",
               "utf-8", newline="\n")
command = [sys.executable, "-X", "utf8", "-B", r"tools\content_packages.py",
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
print(json.dumps(record, ensure_ascii=False))
print(result.stdout.decode("utf-8"), end="")
