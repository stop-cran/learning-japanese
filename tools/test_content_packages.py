import copy
import io
import json
import os
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest import mock

import build_manifest
import content_packages as cp

REPO = "owner/content"
WEBP = b"RIFF\x10\x00\x00\x00WEBPVP8 " + bytes(range(256)) * 3
OGG = b"OggS" + bytes(range(255, -1, -1)) * 5
FIXTURE_DIR = Path(__file__).resolve().parent.parent / "docs" / "content-packages" / "fixture-v1"
FIXTURE_FILES = {
    "kanji/日.md": "---\nkanji: 日\n---\n# 日\n".encode(),
    # A committed CRLF text file: packaged as exact bytes, accepted through the manifest's LF rule.
    "words/日本.md": "---\nword: 日本\nimage: images/日本.webp\n---\r\n# 日本\r\n".encode(),
    "strokes/日.json": b'{"strokes": []}\n',
    "scenes/日本.json": '{"scenes": [{"image": "images/日本.webp"}]}\n'.encode(),
    "images/日本.webp": WEBP,
    "audio/n5-a.ogg": OGG,
    "task-audio/t.ogg": OGG[::-1],
    "listening/n5-a.json": b'{"audio": "audio/n5-a.ogg"}\n',
    "NOTICE.md": b"not packaged\n",
}
GIT_DATE = {"GIT_AUTHOR_DATE": "2026-01-01T00:00:00Z", "GIT_COMMITTER_DATE": "2026-01-01T00:00:00Z"}


def git(root: Path, *args: str) -> str:
    return subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.com", "-c", "commit.gpgsign=false",
                           "-c", "core.autocrlf=false", *args], cwd=root, check=True, capture_output=True,
                          text=True, encoding="utf-8", env={**os.environ, **GIT_DATE}).stdout.strip()


def write_files(root: Path, files: dict) -> None:
    for path, data in files.items():
        target = root / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)


def commit_manifest(root: Path, manifest=None) -> str:
    manifest = manifest or build_manifest.build_manifest(root, publish_reading=True)
    write_files(root, {"manifest.json": (json.dumps(manifest, ensure_ascii=False, indent=1, sort_keys=True)
                                         + "\n").encode()})
    if not (root / ".git").exists():
        git(root, "init", "-q")
    git(root, "add", "-A")
    git(root, "commit", "-q", "-m", "content")
    return git(root, "rev-parse", "HEAD")


def write_fixture() -> None:
    """Regenerate the committed consumer fixture: python tools/test_content_packages.py --write-fixture"""
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        write_files(root, FIXTURE_FILES)
        commit = commit_manifest(root)
        index, archives = cp.build_from_git(root, "HEAD", REPO)
        for old in FIXTURE_DIR.glob("*"):
            old.unlink()
        cp.write_output(FIXTURE_DIR, index, archives)
        (FIXTURE_DIR / "manifest.json").write_bytes((root / "manifest.json").read_bytes())
        (FIXTURE_DIR / "source.json").write_text(json.dumps({"repository": REPO, "commit": commit}, indent=1)
                                                 + "\n", encoding="utf-8", newline="\n")


class ContentPackageTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.write(FIXTURE_FILES)
        self.commit_manifest()

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, files):
        write_files(self.root, files)

    def commit_manifest(self, manifest=None):
        return commit_manifest(self.root, manifest)

    def test_committed_consumer_fixture_verifies_and_matches_a_fresh_build(self):
        source = json.loads((FIXTURE_DIR / "source.json").read_text(encoding="utf-8"))
        self.assertEqual(source["commit"], git(self.root, "rev-parse", "HEAD"), "regenerate with --write-fixture")
        manifest = (FIXTURE_DIR / "manifest.json").read_bytes()
        index_bytes = (FIXTURE_DIR / cp.INDEX_FILE).read_bytes()
        files = cp.verify_package_set(index_bytes, commit=source["commit"], manifest_bytes=manifest,
                                      read_archive=lambda name: (FIXTURE_DIR / name).read_bytes(),
                                      repository=source["repository"])
        self.assertEqual(set(files), set(FIXTURE_FILES) - {"NOTICE.md"} | {"manifest.json"})
        committed = json.loads(index_bytes)
        fresh, archives = self.build()
        # Deflated core bytes depend on the zlib build; inventories and stored media archives do not.
        self.assertEqual([p["files"] for p in committed["packages"]], [p["files"] for p in fresh["packages"]])
        for package in fresh["packages"]:
            if package["kind"] != "core":
                self.assertEqual((FIXTURE_DIR / package["archive"]).read_bytes(), archives[package["archive"]])

    def build(self):
        return cp.build_from_git(self.root, "HEAD", REPO)

    def verify(self, index, archives, commit=None, manifest_bytes=None):
        commit = commit or git(self.root, "rev-parse", "HEAD")
        manifest_bytes = manifest_bytes or (self.root / "manifest.json").read_bytes()
        index_bytes = index if isinstance(index, bytes) else cp.encode_index(index)
        return cp.verify_package_set(index_bytes, commit=commit, manifest_bytes=manifest_bytes,
                                     read_archive=archives.__getitem__, repository=REPO)

    def assertRejected(self, index, archives, message, **kwargs):
        with self.assertRaisesRegex(cp.PackageError, message):
            self.verify(index, archives, **kwargs)

    def replace_archive(self, index, archives, package_id, entries):
        """Re-pack a package consistently with an attacker-controlled index so only the targeted check fails."""
        index, archives = copy.deepcopy(index), dict(archives)
        package = next(p for p in index["packages"] if p["id"] == package_id)
        del archives[package["archive"]]
        buffer = io.BytesIO()
        with zipfile.ZipFile(buffer, "w") as archive:
            for path, data in entries:
                archive.writestr(path, data)
        data = buffer.getvalue()
        package["sha256"] = cp.sha256(data)
        package["archive"] = f"{package_id}-{package['sha256'][:16]}.zip"
        package["compressedBytes"] = len(data)
        archives[package["archive"]] = data
        return index, archives

    # --- deterministic build, partition and cross-package references

    def test_rebuild_is_byte_identical_and_verifies(self):
        index, archives = self.build()
        again, archives_again = self.build()
        self.assertEqual(cp.encode_index(index), cp.encode_index(again))
        self.assertEqual(archives, archives_again)
        with tempfile.TemporaryDirectory() as clone:
            subprocess.run(["git", "clone", "-q", "-c", "core.autocrlf=true", str(self.root), clone], check=True)
            cloned, cloned_archives = cp.build_from_git(Path(clone), "HEAD", REPO)
        self.assertEqual(cp.encode_index(index), cp.encode_index(cloned), "checkout EOL settings must not matter")
        self.assertEqual(archives, cloned_archives)
        files = self.verify(index, archives)
        self.assertNotIn("NOTICE.md", files)
        self.assertEqual([p["id"] for p in index["packages"]], ["core-01", "images-01", "audio-01"])
        for package in index["packages"]:
            infos = zipfile.ZipFile(io.BytesIO(archives[package["archive"]])).infolist()
            self.assertEqual([i.filename for i in infos], sorted(i.filename for i in infos))
            self.assertTrue(all(i.date_time == cp.ZIP_DATE for i in infos))

    def test_partition_covers_manifest_exactly_by_kind(self):
        index, archives = self.build()
        manifest = json.loads((self.root / "manifest.json").read_bytes())
        kinds = {item["path"]: p["kind"] for p in index["packages"] for item in p["files"]}
        expected = {"manifest.json": "core"}
        for section, value in manifest.items():
            if isinstance(value, dict):
                expected.update({path: cp.SECTIONS[section][0] for path in value})
        self.assertEqual(kinds, expected)

    def test_shared_media_resolve_against_the_union_of_packages(self):
        index, archives = self.build()
        files = self.verify(index, archives)
        where = {item["path"]: p["id"] for p in index["packages"] for item in p["files"]}
        self.assertEqual(where["words/日本.md"], "core-01")
        self.assertEqual(where["images/日本.webp"], "images-01")
        self.assertEqual(where["audio/n5-a.ogg"], "audio-01")
        for path in ("images/日本.webp", "audio/n5-a.ogg"):
            self.assertIn(path, files)

    def test_media_in_a_core_package_is_rejected(self):
        index, archives = self.build()
        index, archives = self.replace_archive(index, archives, "images-01", [])
        core = index["packages"][0]
        index["packages"] = [p for p in index["packages"] if p["id"] != "images-01"]
        moved = [(i["path"], (self.root / i["path"]).read_bytes()) for i in core["files"]] + [("images/日本.webp", WEBP)]
        core["files"].append({"path": "images/日本.webp", "sha256": cp.sha256(WEBP), "bytes": len(WEBP)})
        core["files"].sort(key=lambda item: item["path"])
        core["entryCount"] += 1
        core["inflatedBytes"] += len(WEBP)
        index, archives = self.replace_archive(index, archives, "core-01", sorted(moved))
        self.assertRejected(index, archives, "belongs in a images package")

    def test_crlf_text_keeps_exact_bytes_and_manifest_lf_hash(self):
        index, archives = self.build()
        files = self.verify(index, archives)
        raw = (self.root / "words/日本.md").read_bytes()
        self.assertEqual(files["words/日本.md"], raw)
        item = next(i for p in index["packages"] for i in p["files"] if i["path"] == "words/日本.md")
        manifest = json.loads((self.root / "manifest.json").read_bytes())
        self.assertEqual(item["sha256"], cp.sha256(raw))
        self.assertEqual(manifest["files"]["words/日本.md"], cp.sha256(raw.replace(b"\r\n", b"\n")))
        self.assertNotEqual(item["sha256"], manifest["files"]["words/日本.md"])

    def test_large_sections_are_split_into_bounded_packages(self):
        self.write({f"words/w{i:02d}.md": b"x" * 100 for i in range(10)})
        self.commit_manifest()
        with mock.patch.multiple(cp, PACKAGE_MAX_ENTRIES=4, PACKAGE_MAX_INFLATED=4000):
            index, archives = self.build()
            files = self.verify(index, archives)
        core = [p for p in index["packages"] if p["kind"] == "core"]
        self.assertGreater(len(core), 3)
        self.assertTrue(all(p["entryCount"] <= 4 and p["inflatedBytes"] <= 4000 for p in core))
        self.assertEqual(len(files), sum(p["entryCount"] for p in index["packages"]))

    # --- builder refusals

    def test_builder_rejects_stale_manifest_unknown_section_and_oversized_files(self):
        self.write({"kanji/日.md": b"changed\n"})
        git(self.root, "commit", "-qam", "stale")
        with self.assertRaisesRegex(cp.PackageError, "stale manifest"):
            self.build()
        manifest = build_manifest.build_manifest(self.root, publish_reading=True)
        manifest["future"] = {"future/x.bin": cp.sha256(b"")}
        self.write({"future/x.bin": b""})
        self.commit_manifest(manifest)
        with self.assertRaisesRegex(cp.PackageError, "unknown to generator"):
            self.build()
        self.commit_manifest(build_manifest.build_manifest(self.root, publish_reading=True))
        with mock.patch.dict(cp.FILE_MAX_BYTES, {"images": 10}), self.assertRaisesRegex(cp.PackageError, "per-file"):
            self.build()

    def test_manifest_uses_its_own_per_file_limit_not_the_core_limit(self):
        size = len((self.root / "manifest.json").read_bytes())
        self.assertGreater(size, 200)
        with mock.patch.dict(cp.FILE_MAX_BYTES, {"core": 200}), mock.patch.object(cp, "MAX_MANIFEST_BYTES", size):
            index, archives = self.build()
            self.assertEqual(len(self.verify(index, archives)["manifest.json"]), size)
        with mock.patch.object(cp, "MAX_MANIFEST_BYTES", size - 1):
            with self.assertRaisesRegex(cp.PackageError, "manifest"):
                self.build()
            self.assertRejected(index, archives, "manifest")

    def test_builder_rejects_uncommitted_or_symlinked_manifest_entries(self):
        manifest = build_manifest.build_manifest(self.root, publish_reading=True)
        manifest["files"]["kanji/月.md"] = cp.sha256(b"")
        self.commit_manifest(manifest)
        with self.assertRaisesRegex(cp.PackageError, "not a committed regular file"):
            self.build()
        blob = subprocess.run(["git", "hash-object", "-w", "--stdin"], cwd=self.root, input="kanji/日.md".encode(),
                              capture_output=True, check=True).stdout.decode().strip()
        git(self.root, "update-index", "--add", "--cacheinfo", f"120000,{blob},kanji/月.md")
        git(self.root, "commit", "-q", "-m", "symlink")
        with self.assertRaisesRegex(cp.PackageError, "not a committed regular file"):
            self.build()

    # --- malformed and unsupported indexes

    def test_malformed_and_unsupported_indexes_are_rejected(self):
        index, archives = self.build()
        good = cp.encode_index(index)
        cases = {
            b"not json": "invalid JSON",
            b"[]": "not a content package index",
            good.replace(b'"indexVersion": 1', b'"indexVersion": 2'): "unsupported indexVersion",
            good.replace(b'"indexVersion": 1', b'"indexVersion": true'): "unsupported indexVersion",
            good.replace(b'"indexVersion": 1', b'"indexVersion": 1, "indexVersion": 1'): "duplicate JSON field",
            good.replace(b'"indexVersion": 1', b'"indexVersion": 1, "extra": NaN'): "non-standard JSON constant",
            good.replace(b'"indexVersion": 1', b'"indexVersion": 1, "extra": 0'): "expected exactly the fields",
            b" " * (cp.MAX_INDEX_BYTES + 1): "size limit",
        }
        for data, message in cases.items():
            with self.subTest(message=message):
                self.assertRejected(data, archives, message)
        mutations = [
            (lambda i: i["packages"][0].update(archive="core-01.zip"), "archive name"),
            (lambda i: i["packages"][0].update(id="core-00"), "invalid or duplicate id"),
            (lambda i: i["packages"][1].update(id="core-01", kind="core"), "invalid or duplicate id"),
            (lambda i: i["packages"][0].update(kind="audio"), "invalid or duplicate id"),
            (lambda i: i["packages"][0].update(entryCount=99), "entryCount"),
            (lambda i: i["packages"][0].update(inflatedBytes=1), "inflatedBytes"),
            (lambda i: i["packages"][0].update(compressedBytes=cp.PACKAGE_MAX_COMPRESSED + 1), "compressedBytes"),
            (lambda i: i["packages"][1]["files"][0].update(bytes=cp.FILE_MAX_BYTES["images"] + 1), "bytes"),
            (lambda i: i["source"].update(commit="HEAD"), "40 lowercase hex"),
            (lambda i: i.update(packages=[]), "expected 1 to"),
        ]
        for mutate, message in mutations:
            broken = copy.deepcopy(index)
            mutate(broken)
            with self.subTest(message=message):
                self.assertRejected(broken, archives, message)

    def test_index_must_bind_the_trusted_commit_manifest_and_content_version(self):
        index, archives = self.build()
        self.assertRejected(index, archives, "different repository or commit", commit="0" * 40)
        manifest = (self.root / "manifest.json").read_bytes()
        self.assertRejected(index, archives, "different manifest", manifest_bytes=manifest + b" ")
        broken = copy.deepcopy(index)
        broken["source"]["contentVersion"] = "other"
        self.assertRejected(broken, archives, "contentVersion")

    # --- path safety

    def test_unsafe_paths_are_rejected(self):
        for path in ["", "/kanji/a.md", "../a.md", "kanji/../a.md", "kanji/..", "kanji/.", "a/b/c.md",
                     "kanji\\a.md", "kanji/a\\b.md", "C:/a.md", "kanji/C:a", "kanji/a\x00.md", "kanji/a.md.",
                     "Kanji/a.md", "kanji/ a.md", "kanji/" + "a" * 300, "kanji/か\u3099.md", 7]:
            with self.subTest(path=path), self.assertRaises(cp.PackageError):
                cp.check_path(path)
        self.assertEqual(cp.check_path("words/日本.md"), "words/日本.md")

    def test_unsafe_entry_names_in_index_or_archive_are_rejected(self):
        index, archives = self.build()
        broken = copy.deepcopy(index)
        broken["packages"][2]["files"][0]["path"] = "../evil.ogg"
        self.assertRejected(broken, archives, "folder/name")
        audio = [(i["path"], (self.root / i["path"]).read_bytes()) for i in index["packages"][2]["files"]]
        audio[0] = ("audio/../../evil.ogg", audio[0][1])
        broken, broken_archives = self.replace_archive(index, archives, "audio-01", audio)
        self.assertRejected(broken, broken_archives, "folder/name")

    # --- duplicates, omissions and extras

    def test_duplicate_omitted_and_extra_files_are_rejected(self):
        index, archives = self.build()
        dup = copy.deepcopy(index)
        dup["packages"][2]["files"].append(dict(dup["packages"][2]["files"][0]))
        dup["packages"][2]["entryCount"] += 1
        dup["packages"][2]["inflatedBytes"] += dup["packages"][2]["files"][0]["bytes"]
        self.assertRejected(dup, archives, "listed more than once")
        folded = copy.deepcopy(index)
        folded["packages"][2]["files"].append(dict(folded["packages"][2]["files"][0], path="audio/N5-A.ogg"))
        folded["packages"][2]["entryCount"] += 1
        folded["packages"][2]["inflatedBytes"] += folded["packages"][2]["files"][0]["bytes"]
        self.assertRejected(folded, archives, "listed more than once")
        omitted = copy.deepcopy(index)
        gone = omitted["packages"][2]["files"].pop()
        omitted["packages"][2]["entryCount"] -= 1
        omitted["packages"][2]["inflatedBytes"] -= gone["bytes"]
        self.assertRejected(omitted, archives, "do not cover manifest.json exactly: missing")
        extra = copy.deepcopy(index)
        extra["packages"][2]["files"].append({"path": "audio/extra.ogg", "sha256": "0" * 64, "bytes": 0})
        extra["packages"][2]["entryCount"] += 1
        self.assertRejected(extra, archives, "extra")

    def test_archive_entries_must_equal_the_inventory(self):
        index, archives = self.build()
        audio = [(i["path"], (self.root / i["path"]).read_bytes()) for i in index["packages"][2]["files"]]
        for entries, message in [
            (audio[:-1], "entries, index lists"),
            (audio + [("audio/extra.ogg", b"")], "entries, index lists"),
            (audio[:-1] + [audio[0]], "unexpected or duplicate entry"),
            (audio[:-1] + [("audio/other.ogg", audio[-1][1])], "unexpected or duplicate entry"),
            (audio + [("audio/", b"")], "entries, index lists|unsafe file name"),
        ]:
            broken, broken_archives = self.replace_archive(index, archives, "audio-01", entries)
            with self.subTest(message=message):
                self.assertRejected(broken, broken_archives, message)
        missing = dict(archives)
        del missing[index["packages"][2]["archive"]]
        with self.assertRaises(KeyError):
            self.verify(index, missing)

    # --- hash and size mismatches

    def test_archive_hash_and_size_mismatches_are_rejected(self):
        index, archives = self.build()
        name = index["packages"][2]["archive"]
        tampered = dict(archives, **{name: archives[name][:-1] + bytes([archives[name][-1] ^ 1])})
        self.assertRejected(index, tampered, "archive sha256")
        longer = dict(archives, **{name: archives[name] + b"\0"})
        self.assertRejected(index, longer, "archive size")

    def test_file_hash_and_size_mismatches_against_index_are_rejected(self):
        index, archives = self.build()
        audio = [(i["path"], (self.root / i["path"]).read_bytes()) for i in index["packages"][2]["files"]]
        changed = [(audio[0][0], audio[0][1][:-1] + b"!")] + audio[1:]
        broken, broken_archives = self.replace_archive(index, archives, "audio-01", changed)
        self.assertRejected(broken, broken_archives, "sha256 does not match the index")
        shorter = [(audio[0][0], audio[0][1][:-1])] + audio[1:]
        broken, broken_archives = self.replace_archive(index, archives, "audio-01", shorter)
        self.assertRejected(broken, broken_archives, "declares")

    def test_consistent_untrusted_index_cannot_substitute_content(self):
        """An attacker who controls both the release index and archives still cannot change any file."""
        index, archives = self.build()
        package = index["packages"][2]
        evil = [(i["path"], b"OggS evil") for i in package["files"]]
        for item, (_, data) in zip(package["files"], evil):
            item.update(sha256=cp.sha256(data), bytes=len(data))
        package["inflatedBytes"] = sum(len(d) for _, d in evil)
        index, archives = self.replace_archive(index, archives, "audio-01", evil)
        self.assertRejected(index, archives, "does not match manifest.json")
        index, archives = self.build()
        core = index["packages"][0]
        entries = [(i["path"], (self.root / i["path"]).read_bytes()) for i in core["files"]]
        entries = [(p, d + b" " if p == "manifest.json" else d) for p, d in entries]
        for item, (_, data) in zip(core["files"], entries):
            item.update(sha256=cp.sha256(data), bytes=len(data))
        core["inflatedBytes"] = sum(len(d) for _, d in entries)
        index, archives = self.replace_archive(index, archives, "core-01", entries)
        self.assertRejected(index, archives, "packaged manifest.json differs")

    def test_actual_bytes_are_enforced_not_declared_hints(self):
        index, archives = self.build()
        name = index["packages"][1]["archive"]
        with mock.patch.object(cp, "PACKAGE_MAX_COMPRESSED", len(archives[name]) - 1):
            package = dict(index["packages"][1], compressedBytes=1)
            with self.assertRaisesRegex(cp.PackageError, "archive size"):
                cp.verify_archive(package, archives[name])
        broken = copy.deepcopy(index)
        broken["packages"][1]["compressedBytes"] = len(archives[name]) - 1
        self.assertRejected(broken, archives, "archive size")
        bomb = b"\0" * (cp.FILE_MAX_BYTES["audio"] + 1)
        audio = [(i["path"], (self.root / i["path"]).read_bytes()) for i in index["packages"][2]["files"]]
        broken, broken_archives = self.replace_archive(index, archives, "audio-01", [(audio[0][0], bomb)] + audio[1:])
        self.assertRejected(broken, broken_archives, "declares")

    def test_forged_zip_sizes_cannot_inflate_past_the_declared_bytes(self):
        index, archives = self.build()
        audio = [(i["path"], (self.root / i["path"]).read_bytes()) for i in index["packages"][2]["files"]]
        buffer = io.BytesIO()
        with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED) as archive:
            archive.writestr(audio[0][0], b"\0" * (4 * 1024 * 1024))
            for path, data in audio[1:]:
                archive.writestr(path, data)
        data = bytearray(buffer.getvalue())
        forged = len(audio[0][1]).to_bytes(4, "little")
        data[22:26] = forged
        central = data.index(b"PK\x01\x02")
        data[central + 24:central + 28] = forged
        broken = copy.deepcopy(index)
        package = broken["packages"][2]
        package.update(sha256=cp.sha256(data), compressedBytes=len(data))
        package["archive"] = f"audio-01-{package['sha256'][:16]}.zip"
        broken_archives = {k: v for k, v in archives.items() if k != index["packages"][2]["archive"]}
        broken_archives[package["archive"]] = bytes(data)
        self.assertRejected(broken, broken_archives, "corrupt|size does not match|sha256 does not match the index")


if __name__ == "__main__":
    if sys.argv[1:] == ["--write-fixture"]:
        write_fixture()
    else:
        unittest.main()
