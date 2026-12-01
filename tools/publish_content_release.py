"""Publish one content commit's package index and archives as a GitHub Release, then verify them.

python tools/publish_content_release.py --commit SHA --assets DIR --receipt PATH [--repo OWNER/NAME]

DIR holds the #68 builder output for SHA: the package index plus every archive it names.
Requires GH_TOKEN with contents:write (the workflow's GITHUB_TOKEN).

Release assets are untrusted transport. The trust anchor is manifest.json at the commit; the
index must name that commit and manifest and every archive is checked against both. The steps:

1. Verify the local build against `git show SHA:manifest.json`.
2. Find the release tagged `content-SHA` (drafts included). A published release is never
   modified: it is downloaded and verified, and the run fails if it is invalid. A leftover draft
   from a failed run is unpublished and is deleted. A tag pointing elsewhere is refused.
3. Create a draft, upload every asset, download each one back through the API and verify the
   downloaded set. Only then publish the draft, so clients never see a partial set.
4. Check that the tag resolves to SHA, download the public assets anonymously and verify again.
   If that fails, return the release to draft (where the repository allows) and fail.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Callable

ROOT = Path(__file__).resolve().parents[1]
REPO = "stop-cran/learning-japanese"
API = "https://api.github.com"
TAG_PREFIX = "content-"
MAX_ASSET_BYTES = 256 * 1024 * 1024
RECEIPT_SCHEMA = "learning-japanese/content-release-receipt"
RECEIPT_VERSION = 1

# verify(index_bytes, archives_by_name, manifest_bytes, commit) -> summary dict; raises on failure.
Verifier = Callable[[bytes, dict, bytes, str], dict]
# names(index_bytes) -> (index asset name, archive asset names) declared by the index.
Namer = Callable[[bytes], tuple]


class PublishError(Exception):
    pass


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def tag_for(commit: str) -> str:
    if not re.fullmatch(r"[0-9a-f]{40}", commit):
        raise PublishError(f"not a full lowercase commit SHA: {commit!r}")
    return TAG_PREFIX + commit


class GitHub:
    """The few REST calls the publisher needs. Tokens never follow redirects."""

    def __init__(self, repo: str, token: str | None):
        self.repo = repo
        self.token = token

    def _request(self, method: str, url: str, data: bytes | None = None,
                 headers: dict | None = None, auth: bool = True, limit: int = 16 << 20):
        request = urllib.request.Request(url, data=data, method=method, headers={
            "Accept": "application/vnd.github+json", "User-Agent": "content-release-publisher",
            "X-GitHub-Api-Version": "2022-11-28", **(headers or {})})
        if auth and self.token:
            request.add_unredirected_header("Authorization", f"Bearer {self.token}")
        try:
            with urllib.request.urlopen(request, timeout=600) as response:
                body = response.read(limit + 1)
        except urllib.error.HTTPError as exc:
            if exc.code == 404:
                return None
            raise PublishError(f"{method} {url}: HTTP {exc.code}") from exc
        if len(body) > limit:
            raise PublishError(f"{method} {url}: response exceeds {limit} bytes")
        return body

    def _json(self, method: str, path: str, payload: dict | None = None):
        data = None if payload is None else json.dumps(payload).encode()
        body = self._request(method, f"{API}/repos/{self.repo}{path}", data,
                             {"Content-Type": "application/json"} if data else None)
        return None if body is None else json.loads(body or b"null")

    def releases(self) -> list:
        found, page = [], 1
        while True:
            batch = self._json("GET", f"/releases?per_page=100&page={page}") or []
            found += batch
            if len(batch) < 100:
                return found
            page += 1

    def release_by_tag(self, tag: str) -> dict | None:
        matches = [r for r in self.releases() if r["tag_name"] == tag]
        if len(matches) > 1:
            raise PublishError(f"{len(matches)} releases use tag {tag}")
        return matches[0] if matches else None

    def tag_commit(self, tag: str) -> str | None:
        ref = self._json("GET", f"/git/ref/tags/{tag}")
        if ref is None:
            return None
        obj = ref["object"]
        if obj["type"] == "tag":
            obj = self._json("GET", f"/git/tags/{obj['sha']}")["object"]
        return obj["sha"] if obj["type"] == "commit" else None

    def create_draft(self, tag: str, commit: str, name: str, body: str) -> dict:
        return self._json("POST", "/releases", {
            "tag_name": tag, "target_commitish": commit, "name": name, "body": body,
            "draft": True, "prerelease": False, "make_latest": "false"})

    def get_release(self, release_id: int) -> dict:
        release = self._json("GET", f"/releases/{release_id}")
        if release is None:
            raise PublishError(f"release {release_id} disappeared")
        return release

    def delete_release(self, release_id: int) -> None:
        self._request("DELETE", f"{API}/repos/{self.repo}/releases/{release_id}")

    def set_draft(self, release_id: int, draft: bool) -> dict:
        return self._json("PATCH", f"/releases/{release_id}", {"draft": draft})

    def upload(self, release: dict, name: str, data: bytes) -> dict:
        base = release["upload_url"].split("{", 1)[0]
        body = self._request("POST", f"{base}?name={urllib.parse.quote(name)}", data,
                             {"Content-Type": "application/octet-stream"})
        if body is None:
            raise PublishError(f"upload of {name} returned 404")
        return json.loads(body)

    def download_asset(self, asset: dict) -> bytes:
        body = self._request("GET", asset["url"], headers={"Accept": "application/octet-stream"},
                             limit=MAX_ASSET_BYTES)
        if body is None:
            raise PublishError(f"asset {asset['name']} not found")
        return body

    def download_public(self, url: str) -> bytes:
        body = self._request("GET", url, headers={"Accept": "application/octet-stream"},
                             auth=False, limit=MAX_ASSET_BYTES)
        if body is None:
            raise PublishError(f"public asset {url} not found")
        return body


def load_local(assets: Path) -> dict:
    return {p.name: p.read_bytes() for p in sorted(assets.iterdir()) if p.is_file()}


def check_set(assets: dict, index_name: str, manifest: bytes, commit: str,
              verify: Verifier, namer: Namer, where: str) -> dict:
    """Verify a complete asset set on its own terms: exactly the index plus what it names."""
    if index_name not in assets:
        raise PublishError(f"{where}: no {index_name}")
    try:
        declared_index, archive_names = namer(assets[index_name])
        expected = {declared_index, *archive_names}
        if declared_index != index_name or len(expected) != 1 + len(archive_names):
            raise PublishError(f"{where}: index declares an inconsistent asset list")
        if set(assets) != expected:
            raise PublishError(f"{where}: assets differ from the index: "
                               f"{sorted(set(assets) ^ expected)[:10]}")
        archives = {n: d for n, d in assets.items() if n != index_name}
        return verify(assets[index_name], archives, manifest, commit)
    except PublishError:
        raise
    except Exception as exc:
        raise PublishError(f"{where}: package verification failed: {exc}") from exc


def fetch(gh: GitHub, release: dict, public: bool) -> dict:
    found = {}
    for asset in release["assets"]:
        if asset["name"] in found:
            raise PublishError(f"duplicate release asset {asset['name']}")
        if asset.get("state", "uploaded") != "uploaded":
            raise PublishError(f"asset {asset['name']} is {asset.get('state')}")
        data = (gh.download_public(asset["browser_download_url"]) if public
                else gh.download_asset(asset))
        if len(data) != asset["size"]:
            raise PublishError(f"asset {asset['name']}: {len(data)} bytes, release says {asset['size']}")
        found[asset["name"]] = data
    return found


def identities(release: dict, data: dict) -> list:
    by_name = {a["name"]: a for a in release["assets"]}
    return [{"name": n, "sha256": sha256(d), "bytes": len(d), "assetId": by_name[n]["id"]}
            for n, d in sorted(data.items())]


def publish(gh: GitHub, commit: str, local: dict, index_name: str, manifest: bytes,
            verify: Verifier, namer: Namer, log=print) -> dict:
    tag = tag_for(commit)

    def check(assets: dict, where: str) -> dict:
        return check_set(assets, index_name, manifest, commit, verify, namer, where)

    summary = check(local, "local build")
    receipt = {
        "schema": RECEIPT_SCHEMA, "schemaVersion": RECEIPT_VERSION, "commit": commit, "tag": tag,
        "repository": gh.repo, "manifestSha256": sha256(manifest), "indexAsset": index_name,
        "indexSha256": sha256(local[index_name]), "packageSummary": summary,
    }

    tagged = gh.tag_commit(tag)
    if tagged not in (None, commit):
        raise PublishError(f"tag {tag} points at {tagged}, not {commit}")
    release = gh.release_by_tag(tag)
    if release and not release["draft"]:
        remote = fetch(gh, release, public=True)
        existing = check(remote, "existing release")
        if tagged != commit:
            raise PublishError(f"published release {tag} has no tag at {commit}")
        log(f"{tag}: already published and verified; left unchanged")
        return {**receipt, "status": "already-published-verified", "releaseId": release["id"],
                "releaseUrl": release["html_url"], "immutable": release.get("immutable"),
                "indexSha256": sha256(remote[index_name]), "packageSummary": existing,
                "bytesEqualLocalBuild": remote == local, "assets": identities(release, remote),
                "verifiedAfterUpload": True, "verifiedPublicDownload": True}
    if release:
        log(f"{tag}: deleting unpublished draft {release['id']} from an earlier run")
        gh.delete_release(release["id"])

    release = gh.create_draft(tag, commit, f"Content packages {commit[:12]}",
                              f"Content packages built from {commit}. Verify them against "
                              f"manifest.json at that commit; release assets are not trusted.")
    for name in sorted(local, key=lambda n: (n == index_name, n)):
        gh.upload(release, name, local[name])
    release = gh.get_release(release["id"])
    if not release["draft"]:
        raise PublishError("release stopped being a draft during upload")
    remote = fetch(gh, release, public=False)
    for name, data in remote.items():
        if data != local[name]:
            raise PublishError(f"uploaded {name} differs from the local build")
    if set(remote) != set(local):
        raise PublishError("draft assets differ from the local build")
    check(remote, "draft download")

    published = gh.set_draft(release["id"], False)
    try:
        if gh.tag_commit(tag) != commit:
            raise PublishError(f"published tag {tag} does not resolve to {commit}")
        published = gh.get_release(release["id"])
        public = fetch(gh, published, public=True)
        if public != local:
            raise PublishError("public assets differ from the verified upload")
        check(public, "public download")
    except Exception:
        try:
            gh.set_draft(release["id"], True)
            log(f"{tag}: post-publication check failed; returned the release to draft")
        except Exception as exc:  # e.g. an immutable release
            log(f"{tag}: post-publication check failed and could not unpublish: {exc}")
        raise
    log(f"{tag}: published and verified {len(public)} assets")
    return {**receipt, "status": "published-verified", "releaseId": published["id"],
            "releaseUrl": published["html_url"], "immutable": published.get("immutable"),
            "bytesEqualLocalBuild": True, "assets": identities(published, public),
            "verifiedAfterUpload": True, "verifiedPublicDownload": True}


def committed_manifest(commit: str) -> bytes:
    return subprocess.check_output(["git", "show", f"{commit}:manifest.json"], cwd=ROOT)


def package_api(repository: str = REPO) -> tuple[Verifier, Namer, str]:
    """Adapter to the #68 builder (tools/content_packages.py); the only place that knows its API."""
    import content_packages as cp

    def namer(index_bytes: bytes) -> tuple[str, list]:
        return cp.INDEX_FILE, [p["archive"] for p in cp.parse_index(index_bytes)["packages"]]

    def verify(index_bytes: bytes, archives: dict, manifest: bytes, commit: str) -> dict:
        def read_archive(name: str) -> bytes:
            if name not in archives:
                raise PublishError(f"archive {name} is missing")
            return archives[name]

        files = cp.verify_package_set(index_bytes, commit=commit, manifest_bytes=manifest,
                                      read_archive=read_archive, repository=repository)
        index = cp.parse_index(index_bytes)
        return {"contentVersion": index["source"]["contentVersion"],
                "packages": len(index["packages"]), "files": len(files),
                "compressedBytes": sum(p["compressedBytes"] for p in index["packages"]),
                "inflatedBytes": sum(p["inflatedBytes"] for p in index["packages"])}

    return verify, namer, cp.INDEX_FILE


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--commit", required=True)
    parser.add_argument("--assets", type=Path, required=True)
    parser.add_argument("--receipt", type=Path, required=True)
    parser.add_argument("--legacy-receipt", type=Path,
                        help="verify_legacy_zip.py receipt for the same commit; the written "
                             "receipt keeps its keys and adds a `packages` record")
    parser.add_argument("--repo", default=REPO)
    args = parser.parse_args()
    commit = subprocess.check_output(["git", "rev-parse", "--verify", f"{args.commit}^{{commit}}"],
                                     cwd=ROOT, text=True).strip()
    legacy = {}
    if args.legacy_receipt:
        legacy = json.loads(args.legacy_receipt.read_text(encoding="utf-8"))
        if legacy.get("commit") != commit:
            print("legacy ZIP receipt is for another commit", file=sys.stderr)
            return 1
    verify, namer, index_name = package_api(args.repo)
    local = load_local(args.assets)
    gh = GitHub(args.repo, os.environ.get("GH_TOKEN"))
    try:
        receipt = publish(gh, commit, local, index_name, committed_manifest(commit), verify, namer)
    except PublishError as exc:
        print(f"publication failed: {exc}", file=sys.stderr)
        return 1
    args.receipt.parent.mkdir(parents=True, exist_ok=True)
    combined = {**legacy, "packages": receipt} if legacy else receipt
    args.receipt.write_text(json.dumps(combined, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: receipt[k] for k in ("status", "tag", "indexSha256")}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
