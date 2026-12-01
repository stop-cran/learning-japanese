#!/usr/bin/env python3
"""Build and verify commit-bound content packages (index version 1).

The contract is documented in docs/content-packages.md. In short: the trusted source is manifest.json at one
exact commit; the package index and archives are untrusted transport that a consumer accepts only after every
file matches that manifest and the packages cover it exactly.

Usage:
  python tools/content_packages.py build [--commit REV] [--repository OWNER/NAME] --out DIR
  python tools/content_packages.py verify --dir DIR [--commit REV] [--repository OWNER/NAME]
  python tools/content_packages.py check [--commit REV]   # build twice, compare bytes, verify, print sizes
"""
from __future__ import annotations

import argparse
import hashlib
import io
import json
import re
import subprocess
import sys
import tempfile
import unicodedata
import zipfile
import zlib
from pathlib import Path
from typing import Callable

FORMAT = "learning-japanese-content-packages"
INDEX_VERSION = 1
GENERATOR_NAME = "tools/content_packages.py"
GENERATOR_VERSION = 1
DEFAULT_REPOSITORY = "stop-cran/learning-japanese"
INDEX_FILE = "index.json"
MANIFEST_PATH = "manifest.json"
KINDS = ("core", "images", "audio")

KiB = 1024
MiB = 1024 * KiB
# Consumer hard limits for index version 1; the builder never produces anything above them.
# Sized for SET_MAX_ENTRIES at up to ~250 index bytes and ~167 manifest bytes per entry (about 150 and 93 in 2026-12).
MAX_INDEX_BYTES = 24 * MiB
MAX_MANIFEST_BYTES = 16 * MiB
MAX_PACKAGES = 64
MAX_PACKAGES_PER_KIND = 99
PACKAGE_MAX_ENTRIES = 8_000
PACKAGE_MAX_INFLATED = 40 * MiB
PACKAGE_MAX_COMPRESSED = 40 * MiB
SET_MAX_ENTRIES = 100_000
SET_MAX_INFLATED = 512 * MiB
SET_MAX_COMPRESSED = 512 * MiB
FILE_MAX_BYTES = {"core": 2 * MiB, "images": 150 * KiB, "audio": 512 * KiB}
MAX_PATH_BYTES = 255


def file_limit(kind: str, path: str) -> int:
    """Per-file byte limit; manifest.json (always in core) has its own limit instead of the core one."""
    return MAX_MANIFEST_BYTES if kind == "core" and path == MANIFEST_PATH else FILE_MAX_BYTES[kind]

# Manifest section -> (package kind, manifest hash rule, folder). "lf" hashes bytes with CRLF replaced by LF,
# "raw" hashes the exact bytes; both mirror tools/build_manifest.py.
SECTIONS = {
    "files": ("core", "lf", ("kanji", "words", "articles", "strokes", "counters", "grammar")),
    "scenes": ("core", "lf", ("scenes",)),
    "listening": ("core", "lf", ("listening",)),
    "curriculum": ("core", "lf", ("curriculum",)),
    "listeningTasks": ("core", "lf", ("listening-tasks",)),
    "reading": ("core", "lf", ("reading",)),
    "images": ("images", "raw", ("images",)),
    "listeningTaskImages": ("images", "raw", ("task-images",)),
    "readingImages": ("images", "raw", ("reading-images",)),
    "audio": ("audio", "raw", ("audio",)),
    "listeningTaskAudio": ("audio", "raw", ("task-audio",)),
}
# Media is already compressed; storing it keeps those archives independent of the zlib build.
COMPRESSION = {"core": zipfile.ZIP_DEFLATED, "images": zipfile.ZIP_STORED, "audio": zipfile.ZIP_STORED}
DEFLATE_LEVEL = 9
ZIP_DATE = (1980, 1, 1, 0, 0, 0)

HEX64 = re.compile(r"[0-9a-f]{64}")
COMMIT = re.compile(r"[0-9a-f]{40}")
REPOSITORY = re.compile(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+")
PACKAGE_ID = re.compile(r"(core|images|audio)-(\d{2})")
FOLDER = re.compile(r"[a-z][a-z0-9-]*")


class PackageError(ValueError):
    """The index, an archive or the source tree violates the package contract."""


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def manifest_hash(data: bytes, rule: str) -> str:
    return sha256(data.replace(b"\r\n", b"\n") if rule == "lf" else data)


def check_path(path: object) -> str:
    """Reject anything but `manifest.json` or one `folder/name` path that is safe on every target filesystem."""
    if not isinstance(path, str) or not path:
        raise PackageError(f"invalid path {path!r}")
    if path == MANIFEST_PATH:
        return path
    parts = path.split("/")
    if len(parts) != 2 or not FOLDER.fullmatch(parts[0]):
        raise PackageError(f"{path!r}: expected manifest.json or folder/name")
    name = parts[1]
    if (name in {"", ".", ".."} or name != name.strip() or name.endswith(".")
            or any(ord(c) < 0x20 or c in '\\:*?"<>|\x7f' for c in name)):
        raise PackageError(f"{path!r}: unsafe file name")
    if unicodedata.normalize("NFC", path) != path:
        raise PackageError(f"{path!r}: path is not NFC-normalized")
    if len(path.encode("utf-8")) > MAX_PATH_BYTES:
        raise PackageError(f"{path!r}: path exceeds {MAX_PATH_BYTES} UTF-8 bytes")
    return path


def _collision_key(path: str) -> str:
    return unicodedata.normalize("NFC", path).casefold()


def _unique_object(pairs: list[tuple[str, object]]) -> dict:
    result = {}
    for key, value in pairs:
        if key in result:
            raise PackageError(f"duplicate JSON field {key!r}")
        result[key] = value
    return result


def _reject_constant(value: str) -> object:
    raise PackageError(f"non-standard JSON constant {value}")


def _strict_json(data: bytes, what: str) -> object:
    try:
        return json.loads(data.decode("utf-8"), object_pairs_hook=_unique_object, parse_constant=_reject_constant)
    except PackageError:
        raise
    except (UnicodeDecodeError, json.JSONDecodeError, RecursionError) as exc:
        raise PackageError(f"{what}: invalid JSON: {exc}") from exc


def manifest_entries(manifest: dict) -> dict[str, tuple[str | None, str | None, str]]:
    """Map every manifested path to (kind, hash rule, manifest hash); kind/rule are None for unknown sections."""
    entries: dict[str, tuple[str | None, str | None, str]] = {}
    seen: dict[str, str] = {}
    for section, value in manifest.items():
        if not isinstance(value, dict):
            continue
        kind, rule, folders = SECTIONS.get(section, (None, None, ()))
        for path, digest in value.items():
            check_path(path)
            if path == MANIFEST_PATH or not isinstance(digest, str) or not HEX64.fullmatch(digest):
                raise PackageError(f"manifest {section}: invalid entry {path!r}")
            if folders and path.split("/")[0] not in folders:
                raise PackageError(f"manifest {section}: {path} is outside {', '.join(folders)}")
            key = _collision_key(path)
            if key in seen:
                raise PackageError(f"manifest lists {path} and {seen[key]}, which collide")
            seen[key] = path
            entries[path] = (kind, rule, digest)
    return entries


def parse_manifest(manifest_bytes: bytes) -> dict:
    if len(manifest_bytes) > MAX_MANIFEST_BYTES:
        raise PackageError("manifest.json exceeds the size limit")
    manifest = _strict_json(manifest_bytes, MANIFEST_PATH)
    if not isinstance(manifest, dict) or not isinstance(manifest.get("contentVersion"), str):
        raise PackageError("manifest.json: missing contentVersion")
    return manifest


# ----------------------------------------------------------------------------------------------- building


def _git(root: Path, *args: str, data: bytes | None = None) -> bytes:
    return subprocess.run(["git", *args], cwd=root, input=data, capture_output=True, check=True).stdout


def _read_commit(root: Path, rev: str) -> tuple[str, dict[str, bytes]]:
    commit = _git(root, "rev-parse", "--verify", "--end-of-options", f"{rev}^{{commit}}").decode().strip()
    tree: dict[str, tuple[str, str]] = {}
    for record in _git(root, "ls-tree", "-r", "-z", "--full-tree", commit).split(b"\0"):
        if record:
            meta, path = record.split(b"\t", 1)
            mode, kind, oid = meta.decode().split()
            tree[path.decode("utf-8")] = (mode, oid if kind == "blob" else "")
    if MANIFEST_PATH not in tree:
        raise PackageError(f"{commit}: manifest.json is not committed")
    manifest = parse_manifest(_blobs(root, [tree[MANIFEST_PATH][1]])[0])
    paths = [MANIFEST_PATH, *sorted(manifest_entries(manifest))]
    for path in paths:
        mode, oid = tree.get(path, ("", ""))
        if mode not in {"100644", "100755"} or not oid:
            raise PackageError(f"{commit}: {path} is not a committed regular file")
    return commit, dict(zip(paths, _blobs(root, [tree[p][1] for p in paths])))


def _blobs(root: Path, oids: list[str]) -> list[bytes]:
    output = _git(root, "cat-file", "--batch", data="".join(f"{oid}\n" for oid in oids).encode())
    blobs, offset = [], 0
    for oid in oids:
        end = output.index(b"\n", offset)
        header = output[offset:end].decode().split()
        if header[:2] != [oid, "blob"]:
            raise PackageError(f"unexpected git object {header}")
        size = int(header[2])
        blobs.append(output[end + 1:end + 1 + size])
        offset = end + 2 + size
    return blobs


def _archive(kind: str, files: list[tuple[str, bytes]]) -> bytes:
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w") as archive:
        for path, data in files:
            info = zipfile.ZipInfo(path, date_time=ZIP_DATE)
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            info.compress_type = COMPRESSION[kind]
            archive.writestr(info, data, compresslevel=DEFLATE_LEVEL if info.compress_type else None)
    return buffer.getvalue()


def _entry_overhead(path: str) -> int:
    return 30 + 46 + 2 * len(path.encode("utf-8"))


def _shards(files: list[tuple[str, bytes]]) -> list[list[tuple[str, bytes]]]:
    shards: list[list[tuple[str, bytes]]] = []
    current: list[tuple[str, bytes]] = []
    inflated = estimated = 0
    for path, data in files:
        cost = len(data) + len(data) // 16_000 * 5 + 5 + _entry_overhead(path)
        if current and (len(current) + 1 > PACKAGE_MAX_ENTRIES or inflated + len(data) > PACKAGE_MAX_INFLATED
                        or estimated + cost + 22 > PACKAGE_MAX_COMPRESSED):
            shards.append(current)
            current, inflated, estimated = [], 0, 0
        current.append((path, data))
        inflated += len(data)
        estimated += cost
    if current:
        shards.append(current)
    return shards


def build_packages(files: dict[str, bytes], *, commit: str, repository: str = DEFAULT_REPOSITORY
                   ) -> tuple[dict, dict[str, bytes]]:
    """Partition a commit's manifested files into archives; return (index, {archive name: bytes})."""
    if not COMMIT.fullmatch(commit) or not REPOSITORY.fullmatch(repository):
        raise PackageError("commit must be 40 lowercase hex digits and repository OWNER/NAME")
    manifest_bytes = files.get(MANIFEST_PATH)
    if manifest_bytes is None:
        raise PackageError("manifest.json is missing")
    manifest = parse_manifest(manifest_bytes)
    entries = manifest_entries(manifest)
    if set(files) != set(entries) | {MANIFEST_PATH}:
        raise PackageError("supplied files do not equal manifest.json and its entries")
    by_kind: dict[str, list[tuple[str, bytes]]] = {kind: [] for kind in KINDS}
    if len(manifest_bytes) > file_limit("core", MANIFEST_PATH):
        raise PackageError(f"{MANIFEST_PATH}: exceeds its per-file limit {file_limit('core', MANIFEST_PATH)}")
    by_kind["core"].append((MANIFEST_PATH, manifest_bytes))
    for path in sorted(entries):
        kind, rule, digest = entries[path]
        if kind is None:
            raise PackageError(f"{path}: manifest section is unknown to generator {GENERATOR_VERSION}; classify it")
        data = files[path]
        if manifest_hash(data, rule) != digest:
            raise PackageError(f"{path}: committed bytes do not match manifest.json (stale manifest?)")
        if len(data) > FILE_MAX_BYTES[kind]:
            raise PackageError(f"{path}: {len(data)} bytes exceed the {kind} per-file limit {FILE_MAX_BYTES[kind]}")
        by_kind[kind].append((path, data))
    packages, archives = [], {}
    for kind in KINDS:
        by_kind[kind].sort(key=lambda item: item[0])
        shards = _shards(by_kind[kind])
        if len(shards) > MAX_PACKAGES_PER_KIND:
            raise PackageError(f"{kind}: too many packages")
        for number, shard in enumerate(shards, 1):
            data = _archive(kind, shard)
            digest = sha256(data)
            package_id = f"{kind}-{number:02d}"
            name = f"{package_id}-{digest[:16]}.zip"
            inflated = sum(len(b) for _, b in shard)
            if len(data) > PACKAGE_MAX_COMPRESSED or inflated > PACKAGE_MAX_INFLATED:
                raise PackageError(f"{package_id}: exceeds package byte limits")
            archives[name] = data
            packages.append({
                "id": package_id, "kind": kind, "archive": name, "sha256": digest,
                "compressedBytes": len(data), "inflatedBytes": inflated, "entryCount": len(shard),
                "files": [{"path": p, "sha256": sha256(b), "bytes": len(b)} for p, b in shard],
            })
    if (len(packages) > MAX_PACKAGES or len(files) > SET_MAX_ENTRIES
            or sum(p["inflatedBytes"] for p in packages) > SET_MAX_INFLATED
            or sum(p["compressedBytes"] for p in packages) > SET_MAX_COMPRESSED):
        raise PackageError("package set exceeds set limits")
    index = {
        "format": FORMAT,
        "indexVersion": INDEX_VERSION,
        "generator": {"name": GENERATOR_NAME, "version": GENERATOR_VERSION, "zlib": zlib.ZLIB_RUNTIME_VERSION},
        "source": {
            "repository": repository, "commit": commit, "contentVersion": manifest["contentVersion"],
            "manifestSha256": sha256(manifest_bytes), "manifestBytes": len(manifest_bytes),
        },
        "packages": packages,
    }
    return index, archives


def encode_index(index: dict) -> bytes:
    data = (json.dumps(index, ensure_ascii=False, indent=1, sort_keys=True) + "\n").encode("utf-8")
    if len(data) > MAX_INDEX_BYTES:
        raise PackageError("index exceeds the size limit")
    return data


def build_from_git(root: Path, rev: str, repository: str = DEFAULT_REPOSITORY) -> tuple[dict, dict[str, bytes]]:
    commit, files = _read_commit(root, rev)
    return build_packages(files, commit=commit, repository=repository)


def write_output(out: Path, index: dict, archives: dict[str, bytes]) -> None:
    out.mkdir(parents=True, exist_ok=True)
    if any(out.iterdir()):
        raise PackageError(f"{out}: output directory must be empty")
    for name, data in archives.items():
        (out / name).write_bytes(data)
    (out / INDEX_FILE).write_bytes(encode_index(index))


# ----------------------------------------------------------------------------------------------- verifying

_INDEX_KEYS = {"format", "indexVersion", "generator", "source", "packages"}
_SOURCE_KEYS = {"repository", "commit", "contentVersion", "manifestSha256", "manifestBytes"}
_PACKAGE_KEYS = {"id", "kind", "archive", "sha256", "compressedBytes", "inflatedBytes", "entryCount", "files"}
_FILE_KEYS = {"path", "sha256", "bytes"}


def _count(value: object, limit: int, what: str) -> int:
    if type(value) is not int or not 0 <= value <= limit:
        raise PackageError(f"{what}: expected an integer from 0 to {limit}")
    return value


def _keys(value: object, keys: set[str], what: str) -> dict:
    if not isinstance(value, dict) or set(value) != keys:
        raise PackageError(f"{what}: expected exactly the fields {', '.join(sorted(keys))}")
    return value


def parse_index(index_bytes: bytes) -> dict:
    """Structurally validate an untrusted index without trusting any of its values."""
    if len(index_bytes) > MAX_INDEX_BYTES:
        raise PackageError("index exceeds the size limit")
    index = _strict_json(index_bytes, "index")
    if not isinstance(index, dict) or index.get("format") != FORMAT:
        raise PackageError("not a content package index")
    if index.get("indexVersion") != INDEX_VERSION or type(index.get("indexVersion")) is not int:
        raise PackageError(f"unsupported indexVersion {index.get('indexVersion')!r}")
    _keys(index, _INDEX_KEYS, "index")
    generator = index["generator"]
    if (not isinstance(generator, dict) or not isinstance(generator.get("name"), str)
            or type(generator.get("version")) is not int):
        raise PackageError("index generator: expected name and integer version")
    source = _keys(index["source"], _SOURCE_KEYS, "index source")
    if not isinstance(source["repository"], str) or not REPOSITORY.fullmatch(source["repository"]):
        raise PackageError("index source: invalid repository")
    if not isinstance(source["commit"], str) or not COMMIT.fullmatch(source["commit"]):
        raise PackageError("index source: commit must be 40 lowercase hex digits")
    if not isinstance(source["manifestSha256"], str) or not HEX64.fullmatch(source["manifestSha256"]):
        raise PackageError("index source: invalid manifestSha256")
    if not isinstance(source["contentVersion"], str):
        raise PackageError("index source: invalid contentVersion")
    _count(source["manifestBytes"], MAX_MANIFEST_BYTES, "index source manifestBytes")
    packages = index["packages"]
    if not isinstance(packages, list) or not 1 <= len(packages) <= MAX_PACKAGES:
        raise PackageError(f"index packages: expected 1 to {MAX_PACKAGES} packages")
    ids, archives, paths = set(), set(), {}
    for package in packages:
        _keys(package, _PACKAGE_KEYS, "package")
        match = PACKAGE_ID.fullmatch(package["id"]) if isinstance(package["id"], str) else None
        if not match or match.group(1) != package["kind"] or match.group(2) == "00" or package["id"] in ids:
            raise PackageError(f"package {package['id']!r}: invalid or duplicate id/kind")
        ids.add(package["id"])
        if not isinstance(package["sha256"], str) or not HEX64.fullmatch(package["sha256"]):
            raise PackageError(f"package {package['id']}: invalid sha256")
        if package["archive"] != f"{package['id']}-{package['sha256'][:16]}.zip" or package["archive"] in archives:
            raise PackageError(f"package {package['id']}: archive name must be <id>-<sha256[:16]>.zip")
        archives.add(package["archive"])
        _count(package["compressedBytes"], PACKAGE_MAX_COMPRESSED, f"package {package['id']} compressedBytes")
        inflated = _count(package["inflatedBytes"], PACKAGE_MAX_INFLATED, f"package {package['id']} inflatedBytes")
        files = package["files"]
        if not isinstance(files, list) or not 1 <= len(files) <= PACKAGE_MAX_ENTRIES:
            raise PackageError(f"package {package['id']}: expected 1 to {PACKAGE_MAX_ENTRIES} files")
        if _count(package["entryCount"], PACKAGE_MAX_ENTRIES, "entryCount") != len(files):
            raise PackageError(f"package {package['id']}: entryCount does not match files")
        total = 0
        for item in files:
            _keys(item, _FILE_KEYS, f"package {package['id']} file")
            path = check_path(item["path"])
            key = _collision_key(path)
            if key in paths:
                raise PackageError(f"{path}: listed more than once (also {paths[key]})")
            paths[key] = path
            if not isinstance(item["sha256"], str) or not HEX64.fullmatch(item["sha256"]):
                raise PackageError(f"{path}: invalid sha256")
            total += _count(item["bytes"], file_limit(package["kind"], path), f"{path} bytes")
        if total != inflated:
            raise PackageError(f"package {package['id']}: inflatedBytes does not match its files")
    if len(paths) > SET_MAX_ENTRIES or sum(p["inflatedBytes"] for p in packages) > SET_MAX_INFLATED \
            or sum(p["compressedBytes"] for p in packages) > SET_MAX_COMPRESSED:
        raise PackageError("index exceeds set limits")
    return index


def verify_archive(package: dict, data: bytes) -> dict[str, bytes]:
    """Check one downloaded archive against its (parsed) index entry; return its files. No manifest check."""
    name = package["id"]
    if len(data) > PACKAGE_MAX_COMPRESSED or len(data) != package["compressedBytes"]:
        raise PackageError(f"{name}: archive size {len(data)} does not match the index")
    if sha256(data) != package["sha256"]:
        raise PackageError(f"{name}: archive sha256 does not match the index")
    expected = {item["path"]: item for item in package["files"]}
    try:
        archive = zipfile.ZipFile(io.BytesIO(data))
    except zipfile.BadZipFile as exc:
        raise PackageError(f"{name}: not a ZIP archive: {exc}") from exc
    with archive:
        infos = archive.infolist()
        if len(infos) > PACKAGE_MAX_ENTRIES or len(infos) != len(expected):
            raise PackageError(f"{name}: archive has {len(infos)} entries, index lists {len(expected)}")
        result: dict[str, bytes] = {}
        total = 0
        for info in infos:
            path = check_path(info.filename)
            item = expected.get(path)
            if item is None or path in result:
                raise PackageError(f"{name}: unexpected or duplicate entry {path}")
            if info.flag_bits & 0x1 or info.compress_type not in (zipfile.ZIP_STORED, zipfile.ZIP_DEFLATED):
                raise PackageError(f"{name}: {path} uses unsupported encryption/compression")
            limit = min(item["bytes"], file_limit(package["kind"], path))
            if info.file_size != item["bytes"]:
                raise PackageError(f"{name}: {path} declares {info.file_size} bytes, index lists {item['bytes']}")
            try:
                with archive.open(info) as stream:
                    content = stream.read(limit + 1)
            except (zipfile.BadZipFile, zlib.error, EOFError) as exc:
                raise PackageError(f"{name}: {path} is corrupt: {exc}") from exc
            total += len(content)
            if len(content) != item["bytes"] or total > PACKAGE_MAX_INFLATED:
                raise PackageError(f"{name}: {path} size does not match the index")
            if sha256(content) != item["sha256"]:
                raise PackageError(f"{name}: {path} sha256 does not match the index")
            result[path] = content
    return result


def verify_package_set(index_bytes: bytes, *, commit: str, manifest_bytes: bytes,
                       read_archive: Callable[[str], bytes],
                       repository: str = DEFAULT_REPOSITORY) -> dict[str, bytes]:
    """Reference consumer: accept the whole package set or raise. `commit` and `manifest_bytes` are trusted
    (the commit the client resolved and manifest.json fetched from that commit); everything else is not."""
    index = parse_index(index_bytes)
    source = index["source"]
    if source["repository"] != repository or source["commit"] != commit:
        raise PackageError("index is for a different repository or commit")
    if len(manifest_bytes) != source["manifestBytes"] or sha256(manifest_bytes) != source["manifestSha256"]:
        raise PackageError("index was built from a different manifest.json")
    manifest = parse_manifest(manifest_bytes)
    if manifest["contentVersion"] != source["contentVersion"]:
        raise PackageError("index contentVersion does not match manifest.json")
    entries = manifest_entries(manifest)
    listed = {item["path"]: package["kind"] for package in index["packages"] for item in package["files"]}
    required = set(entries) | {MANIFEST_PATH}
    if set(listed) != required:
        missing, extra = sorted(required - set(listed)), sorted(set(listed) - required)
        raise PackageError(f"packages do not cover manifest.json exactly: missing {missing[:5]}, extra {extra[:5]}")
    for path, kind in listed.items():
        expected = "core" if path == MANIFEST_PATH else entries[path][0]
        if expected is not None and kind != expected:
            raise PackageError(f"{path}: belongs in a {expected} package, not {kind}")
    files: dict[str, bytes] = {}
    for package in index["packages"]:
        files.update(verify_archive(package, read_archive(package["archive"])))
    if files[MANIFEST_PATH] != manifest_bytes:
        raise PackageError("packaged manifest.json differs from the commit's manifest.json")
    for path, (_kind, rule, digest) in entries.items():
        data = files[path]
        # Unknown sections must match exactly; known text sections follow the manifest's LF rule.
        if manifest_hash(data, rule or "raw") != digest:
            raise PackageError(f"{path}: content does not match manifest.json")
    return files


# ----------------------------------------------------------------------------------------------- CLI


def _root() -> Path:
    return Path(__file__).resolve().parent.parent


def _summary(index: dict) -> str:
    lines = [f"commit {index['source']['commit']} contentVersion {index['source']['contentVersion']}"]
    for p in index["packages"]:
        lines.append(f"  {p['archive']}: {p['entryCount']} files, {p['inflatedBytes']} inflated, "
                     f"{p['compressedBytes']} compressed")
    total = sum(p["compressedBytes"] for p in index["packages"])
    lines.append(f"  total {sum(p['entryCount'] for p in index['packages'])} files, {total} compressed")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    for name in ("build", "verify", "check"):
        command = sub.add_parser(name)
        command.add_argument("--commit", default="HEAD")
        command.add_argument("--repository", default=DEFAULT_REPOSITORY)
        if name == "build":
            command.add_argument("--out", type=Path, required=True)
        if name == "verify":
            command.add_argument("--dir", type=Path, required=True)
    args = parser.parse_args(argv)
    root = _root()
    try:
        if args.command == "build":
            index, archives = build_from_git(root, args.commit, args.repository)
            write_output(args.out, index, archives)
            print(_summary(index))
        elif args.command == "verify":
            commit, files = _read_commit(root, args.commit)
            directory = args.dir
            files_ = verify_package_set((directory / INDEX_FILE).read_bytes(), commit=commit,
                                        manifest_bytes=files[MANIFEST_PATH],
                                        read_archive=lambda name: (directory / name).read_bytes(),
                                        repository=args.repository)
            print(f"verified {len(files_)} files for {commit}")
        else:
            index, archives = build_from_git(root, args.commit, args.repository)
            again, archives_again = build_from_git(root, args.commit, args.repository)
            if encode_index(index) != encode_index(again) or archives != archives_again:
                raise PackageError("rebuilding the same commit produced different bytes")
            with tempfile.TemporaryDirectory() as tmp:
                write_output(Path(tmp), index, archives)
                commit, files = _read_commit(root, args.commit)
                verify_package_set((Path(tmp) / INDEX_FILE).read_bytes(), commit=commit,
                                   manifest_bytes=files[MANIFEST_PATH],
                                   read_archive=lambda name: (Path(tmp) / name).read_bytes(),
                                   repository=args.repository)
            print(_summary(index))
    except (PackageError, OSError, subprocess.CalledProcessError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
