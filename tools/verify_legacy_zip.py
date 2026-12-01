"""Download and verify GitHub's legacy zipball of a pushed commit against the local runtime.

python tools/verify_legacy_zip.py <commit> <out-dir> [--repo OWNER/NAME]

This is the maintained copy of docs/n1-reviews/batch-112-publication/verify-zip.py, which stays
unchanged as historical evidence. The checks and receipt keys are the same; the receipt also
names this verifier. The working tree must be at <commit>. GH_TOKEN, when present, is sent only
to api.github.com (never to the redirect target) and is never printed or stored.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import stat
import subprocess
import sys
import urllib.request
import zipfile
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
REPO = "stop-cran/learning-japanese"
EXPORT_IGNORED = {"docs", "tools", ".github"}
VERIFIER = "tools/verify_legacy_zip.py"
BINARY_SECTIONS = {"images", "audio", "listeningTaskAudio", "listeningTaskImages", "readingImages"}


def download(repo: str, commit: str, dest: Path) -> str:
    url = f"https://api.github.com/repos/{repo}/zipball/{commit}"
    request = urllib.request.Request(
        url, headers={"Accept": "application/vnd.github+json", "User-Agent": "legacy-zip-verify"})
    token = os.environ.get("GH_TOKEN")
    if token:
        request.add_unredirected_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(request, timeout=600) as response, dest.open("wb") as out:
        while chunk := response.read(1 << 20):
            out.write(chunk)
    return url


def git(root: Path, *args: str) -> bytes:
    return subprocess.check_output(["git", *args], cwd=root)


def verify_archive(root: Path, commit: str, archive_path: Path, expected: dict) -> dict:
    """Check an already-downloaded zipball; raise AssertionError on any failed hard check.

    The aggregate single-archive guards protect only pre-indexed APKs and the commit-ZIP fallback,
    so exceeding them is recorded in ``legacyZipWarnings`` instead of failing publication.
    """
    from check_content_budget import (
        CONTENT_FOLDERS, MAX_COMPRESSED, MAX_ENTRIES, MAX_INFLATED, MAX_RETAINED, MAX_TASK_MEDIA)

    warnings = []
    if archive_path.stat().st_size > MAX_COMPRESSED:
        warnings.append("compressed archive exceeds the guard")
    tree = git(root, "ls-tree", "-r", "-z", "--name-only", commit).decode("utf-8")
    tree_names = {n for n in tree.split("\0") if n and n.split("/")[0] not in EXPORT_IGNORED}

    with zipfile.ZipFile(archive_path) as archive:
        rows = archive.infolist()
        names = [row.filename for row in rows]
        assert len(names) == len(set(names)), "duplicate archive entries"
        if len(names) > MAX_ENTRIES:
            warnings.append("archive exceeds the entry guard")
        roots = {name.split("/")[0] for name in names}
        assert len(roots) == 1, roots
        prefix = roots.pop() + "/"
        assert prefix.endswith(commit[:7] + "/"), prefix
        payload: dict[str, bytes] = {}
        inflated = retained = task_media = 0
        for row in rows:
            parts = PurePosixPath(row.filename).parts
            assert not row.filename.startswith(("/", "\\")) and "\\" not in row.filename
            assert all(p not in {".", ".."} and ":" not in p for p in parts)
            assert not stat.S_ISLNK(row.external_attr >> 16)
            assert not row.flag_bits & 1
            assert row.filename.startswith(prefix)
            if row.is_dir():
                assert row.file_size == 0
                continue
            name = row.filename[len(prefix):]
            assert name and name.split("/")[0] not in EXPORT_IGNORED, name
            data = archive.read(row)
            assert len(data) == row.file_size
            inflated += len(data)
            payload[name] = data
            pieces = name.split("/")
            wanted = name == "manifest.json" or len(pieces) == 2 and (
                pieces[0] in CONTENT_FOLDERS or pieces[0] == "images" and name.endswith(".webp"))
            if wanted:
                retained += len(data)
                limit = (150 * 1024 if pieces[0] in {"images", "task-images"} else
                         512 * 1024 if pieces[0] in {"audio", "task-audio"} else 2 * 1024 * 1024)
                assert len(data) <= limit, name
                if pieces[0] in {"task-audio", "task-images"}:
                    task_media += len(data)
            assert task_media <= MAX_TASK_MEDIA, "archive exceeds the task-media guard"
        assert set(payload) == tree_names, (
            sorted(set(payload) ^ tree_names)[:10], len(set(payload) ^ tree_names))
        if inflated > MAX_INFLATED:
            warnings.append("archive exceeds the inflated guard")
        if retained > MAX_RETAINED:
            warnings.append("archive exceeds the retained guard")
        manifest_bytes = payload["manifest.json"]
        assert json.loads(manifest_bytes) == expected, "archive manifest differs from the rebuild"
        verified = 0
        for section, entries in expected.items():
            if not isinstance(entries, dict):
                continue
            for name, digest in entries.items():
                data = payload[name]
                if section not in BINARY_SECTIONS:
                    data = data.replace(b"\r\n", b"\n")
                assert hashlib.sha256(data).hexdigest() == digest, name
                verified += 1
    return {
        "commit": commit,
        "sha256": hashlib.sha256(archive_path.read_bytes()).hexdigest(),
        "manifestEqual": True,
        "contentVersion": expected["contentVersion"],
        "manifestSha256": hashlib.sha256(manifest_bytes).hexdigest(),
        "verifiedRuntimeHashes": verified,
        "zipEntries": len(rows),
        "zipFiles": len(payload),
        "compressedBytes": archive_path.stat().st_size,
        "inflatedBytes": inflated,
        "retainedBytes": retained,
        "listeningTaskMediaBytes": task_media,
        "zipNamesEqualExportedTree": True,
        "allPublishingBudgetsPassed": True,
        "legacyZipWithinOldClientLimits": not warnings,
        "legacyZipWarnings": warnings,
        "contributorEvidenceExcluded": True,
        "perFileLimitsAndSafePathsPassed": True,
    }


def verify(root: Path, commit: str, out_dir: Path, repo: str = REPO) -> dict:
    sys.path.insert(0, str(root / "tools"))
    from build_manifest import build_manifest

    head = git(root, "rev-parse", "HEAD").decode().strip()
    assert head == commit, ("working tree is not at the commit", head, commit)
    # Same call as tools/build_manifest.py main(), which writes the published manifest.
    expected = build_manifest(root, publish_reading=True)
    assert expected == json.loads((root / "manifest.json").read_text(encoding="utf-8"))

    out_dir.mkdir(parents=True, exist_ok=False)
    archive_path = out_dir / f"zipball-{commit[:12]}.zip"
    url = download(repo, commit, archive_path)
    receipt = {"verifier": VERIFIER, "url": url, **verify_archive(root, commit, archive_path, expected)}
    (out_dir / "receipt.json").write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
    return receipt


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("commit")
    parser.add_argument("out_dir", type=Path)
    parser.add_argument("--repo", default=REPO)
    args = parser.parse_args()
    print(json.dumps(verify(ROOT, args.commit, args.out_dir, args.repo), indent=2))


if __name__ == "__main__":
    main()
