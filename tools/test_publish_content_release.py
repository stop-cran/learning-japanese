import hashlib
import json
import unittest

import publish_content_release as pub

COMMIT = "c" * 40
MANIFEST = b'{"contentVersion": 1}\n'
INDEX = "index.json"


def sha(data):
    return hashlib.sha256(data).hexdigest()


def make_set(commit=COMMIT, archives=None):
    archives = archives or {"core.zip": b"core-bytes", "media.zip": b"media-bytes"}
    index = json.dumps({"commit": commit, "manifest": sha(MANIFEST),
                        "archives": {n: sha(d) for n, d in archives.items()}}).encode()
    return {INDEX: index, **archives}


def namer(index_bytes):
    return INDEX, sorted(json.loads(index_bytes)["archives"])


def verify(index_bytes, archives, manifest, commit):
    index = json.loads(index_bytes)
    if index["commit"] != commit or index["manifest"] != sha(manifest):
        raise ValueError("index is not bound to the trusted commit/manifest")
    for name, data in archives.items():
        if sha(data) != index["archives"][name]:
            raise ValueError(f"{name}: digest mismatch")
    return {"archives": len(archives)}


class FakeGitHub:
    repo = "owner/repo"

    def __init__(self):
        self.releases_by_id, self.tags, self.next_id = {}, {}, 1
        self.fail_upload = None
        self.corrupt_download = None
        self.calls = []

    def _asset(self, release, name, data):
        asset = {"id": self.next_id, "name": name, "size": len(data), "state": "uploaded",
                 "url": f"api/{self.next_id}", "browser_download_url": f"pub/{self.next_id}"}
        self.next_id += 1
        release["assets"].append(asset)
        release["data"][asset["id"]] = data
        return asset

    def add_published(self, commit, assets):
        release = self.create_draft(pub.tag_for(commit), commit, "", "")
        for name, data in assets.items():
            self._asset(release, name, data)
        self.set_draft(release["id"], False)
        return release

    def releases(self):
        return list(self.releases_by_id.values())

    def release_by_tag(self, tag):
        found = [r for r in self.releases() if r["tag_name"] == tag]
        return found[0] if found else None

    def tag_commit(self, tag):
        return self.tags.get(tag)

    def create_draft(self, tag, commit, name, body):
        self.calls.append("create")
        release = {"id": self.next_id, "tag_name": tag, "target": commit, "draft": True,
                   "html_url": f"html/{tag}", "upload_url": "up{?name}", "assets": [], "data": {}}
        self.next_id += 1
        self.releases_by_id[release["id"]] = release
        return release

    def get_release(self, release_id):
        return self.releases_by_id[release_id]

    def delete_release(self, release_id):
        self.calls.append("delete")
        del self.releases_by_id[release_id]

    def set_draft(self, release_id, draft):
        self.calls.append(f"draft={draft}")
        release = self.releases_by_id[release_id]
        release["draft"] = draft
        if not draft:
            self.tags.setdefault(release["tag_name"], release["target"])
        return release

    def upload(self, release, name, data):
        if name == self.fail_upload:
            raise pub.PublishError("network")
        return self._asset(self.releases_by_id[release["id"]], name, data)

    def _data(self, key, field):
        for release in self.releases():
            for asset in release["assets"]:
                if asset[field] == key:
                    data = release["data"][asset["id"]]
                    if asset["name"] == self.corrupt_download and field == "browser_download_url":
                        data = b"X" * len(data)
                    return data
        raise pub.PublishError("missing")

    def download_asset(self, asset):
        return self._data(asset["url"], "url")

    def download_public(self, url):
        return self._data(url, "browser_download_url")


def run(gh, local):
    return pub.publish(gh, COMMIT, local, INDEX, MANIFEST, verify, namer, log=lambda *_: None)


class PublishTest(unittest.TestCase):
    def test_publishes_after_verifying_draft_then_reverifies_public_assets(self):
        gh, local = FakeGitHub(), make_set()
        receipt = run(gh, local)
        self.assertEqual("published-verified", receipt["status"])
        self.assertEqual(["create", "draft=False"], gh.calls)
        self.assertEqual(COMMIT, gh.tags["content-" + COMMIT])
        self.assertEqual({a["name"]: a["sha256"] for a in receipt["assets"]},
                         {n: sha(d) for n, d in local.items()})
        self.assertTrue(receipt["verifiedAfterUpload"] and receipt["verifiedPublicDownload"])

    def test_rejects_local_set_not_bound_to_the_commit_before_any_upload(self):
        gh = FakeGitHub()
        with self.assertRaisesRegex(pub.PublishError, "local build"):
            run(gh, make_set(commit="d" * 40))
        with self.assertRaisesRegex(pub.PublishError, "assets differ"):
            run(gh, {**make_set(), "extra.zip": b"x"})
        self.assertEqual([], gh.calls)

    def test_partial_upload_leaves_only_an_unpublished_draft_that_a_retry_replaces(self):
        gh, local = FakeGitHub(), make_set()
        gh.fail_upload = "media.zip"
        with self.assertRaises(pub.PublishError):
            run(gh, local)
        self.assertTrue(all(r["draft"] for r in gh.releases()))
        self.assertNotIn("content-" + COMMIT, gh.tags)
        gh.fail_upload = None
        self.assertEqual("published-verified", run(gh, local)["status"])
        self.assertEqual(1, len(gh.releases()))
        self.assertIn("delete", gh.calls)

    def test_retry_of_published_commit_verifies_and_never_replaces(self):
        gh, local = FakeGitHub(), make_set()
        run(gh, local)
        gh.calls.clear()
        rebuilt = make_set(archives={"core.zip": b"core-v2", "media.zip": b"media-bytes"})
        receipt = pub.publish(gh, COMMIT, rebuilt, INDEX, MANIFEST, verify, namer, log=lambda *_: None)
        self.assertEqual("already-published-verified", receipt["status"])
        self.assertFalse(receipt["bytesEqualLocalBuild"])
        self.assertEqual(sha(local[INDEX]), receipt["indexSha256"])
        self.assertEqual([], gh.calls)

    def test_invalid_published_release_fails_without_modification(self):
        gh = FakeGitHub()
        bad = make_set()
        bad["core.zip"] = b"tampered"
        gh.add_published(COMMIT, bad)
        gh.calls.clear()
        with self.assertRaisesRegex(pub.PublishError, "existing release"):
            run(gh, make_set())
        self.assertEqual([], gh.calls)

    def test_refuses_tag_pointing_at_another_commit(self):
        gh = FakeGitHub()
        gh.tags["content-" + COMMIT] = "d" * 40
        with self.assertRaisesRegex(pub.PublishError, "points at"):
            run(gh, make_set())
        self.assertEqual([], gh.calls)

    def test_failed_public_verification_unpublishes_and_fails(self):
        gh = FakeGitHub()
        gh.corrupt_download = "core.zip"
        with self.assertRaises(pub.PublishError):
            run(gh, make_set())
        self.assertEqual(["create", "draft=False", "draft=True"], gh.calls)
        self.assertTrue(all(r["draft"] for r in gh.releases()))

    def test_tag_requires_full_lowercase_sha(self):
        for bad in ("abc", "C" * 40, "main"):
            with self.assertRaises(pub.PublishError):
                pub.tag_for(bad)


class RealBuilderTest(unittest.TestCase):
    """The #68 builder's output through the publisher, against the fake API."""

    def setUp(self):
        import tempfile
        from pathlib import Path

        import content_packages as cp
        import test_content_packages as fixture

        self.tmp = tempfile.TemporaryDirectory()
        root = Path(self.tmp.name)
        fixture.write_files(root, fixture.FIXTURE_FILES)
        self.commit = fixture.commit_manifest(root)
        index, archives = cp.build_from_git(root, "HEAD", fixture.REPO)
        cp.write_output(root / "out", index, archives)
        self.local = pub.load_local(root / "out")
        self.manifest = (root / "manifest.json").read_bytes()
        self.api = pub.package_api(fixture.REPO)

    def tearDown(self):
        self.tmp.cleanup()

    def publish(self, gh, local):
        verify, namer, index_name = self.api
        return pub.publish(gh, self.commit, local, index_name, self.manifest, verify, namer,
                           log=lambda *_: None)

    def test_publishes_builder_output_bound_to_its_commit(self):
        gh = FakeGitHub()
        receipt = self.publish(gh, self.local)
        self.assertEqual("published-verified", receipt["status"])
        self.assertEqual(set(self.local), {a["name"] for a in receipt["assets"]})
        self.assertEqual(receipt["packageSummary"]["packages"], len(self.local) - 1)

    def test_rejects_tampered_archive_or_other_commit_before_upload(self):
        verify, namer, index_name = self.api
        archive = next(n for n in self.local if n != index_name)
        data = bytearray(self.local[archive])
        data[len(data) // 2] ^= 0xFF
        for local, commit in (({**self.local, archive: bytes(data)}, self.commit),
                              (self.local, "d" * 40)):
            gh = FakeGitHub()
            with self.assertRaisesRegex(pub.PublishError, "local build"):
                pub.publish(gh, commit, local, index_name, self.manifest, verify, namer,
                            log=lambda *_: None)
            self.assertEqual([], gh.calls)


if __name__ == "__main__":
    unittest.main()
