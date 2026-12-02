import copy
import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from rebind_listening_task_media import rebind
from test_listening import passage
from test_listening_tasks import declared_approval, example, image_bytes, opus, with_media
from validate_listening_tasks import content_hash, media_hash, validate_document
import validate_listening as legacy


class RebindTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.approved = with_media(example("verbal-expression"))
        for clip in self.approved["media"]["audio"].values():
            path = self.root / clip["path"]
            path.parent.mkdir(exist_ok=True)
            path.write_bytes(opus(clip["durationMs"]))
            clip["sha256"] = hashlib.sha256(path.read_bytes()).hexdigest()
        image = self.approved["media"]["image"]
        path = self.root / image["path"]
        path.parent.mkdir()
        path.write_bytes(image_bytes())
        image["sha256"] = hashlib.sha256(path.read_bytes()).hexdigest()
        declared_approval(self.approved)
        self.path = f"listening-tasks/{self.approved['id']}.json"

    def changed(self):
        result = copy.deepcopy(self.approved)
        result["vocabulary"] = [{"surface": "テスト", "reading": "テスト", "gloss": "test"}]
        return result

    def test_rebinds_both_schemas_without_approval_or_media_mutation(self):
        for schema in (1, 2):
            with self.subTest(schema=schema):
                self.approved.update(schemaVersion=schema, jlpt=5 if schema == 1 else 4)
                self.approved.pop("blueprint", None)
                self.approved["media"]["contentSha256"] = content_hash(self.approved)
                declared_approval(self.approved)
                updated = self.changed()
                frozen = copy.deepcopy(updated)
                result = rebind(self.approved, updated, self.path, self.root)
                self.assertNotIn("approval", result)
                self.assertFalse(validate_document(result, self.path, self.root))
                self.assertEqual(result["media"]["contentSha256"], content_hash(result))
                self.assertNotEqual(media_hash(result["media"]), media_hash(self.approved["media"]))
                self.assertEqual(result["media"]["audio"], self.approved["media"]["audio"])
                self.assertEqual(result["media"]["image"], self.approved["media"]["image"])
                self.assertEqual(updated, frozen)

    def test_refuses_changes_outside_vocabulary(self):
        mutations = (
            lambda d: d.update(title="Different title"),
            lambda d: d.update(exposureId="different-story"),
            lambda d: d["turns"][0].update(text="違います。"),
            lambda d: d["options"].reverse(),
            lambda d: d["media"].update(contentSha256="a" * 64),
            lambda d: next(iter(d["media"]["audio"].values())).update(durationMs=1100),
            lambda d: d["media"]["image"].update(path="task-images/other.webp"),
            lambda d: d["approval"].update(note="Replacement declaration"),
            lambda d: d.pop("approval"),
            lambda d: d.update(policyVersion=True),
        )
        for mutation in mutations:
            with self.subTest(mutation=mutation):
                updated = self.changed()
                mutation(updated)
                with self.assertRaisesRegex(ValueError, "only vocabulary"):
                    rebind(self.approved, updated, self.path, self.root)

    def test_refuses_unapproved_or_stale_baseline(self):
        for mutation in (
            lambda d: d.pop("approval"),
            lambda d: d["approval"].update(contentSha256="a" * 64),
            lambda d: d["approval"].update(mediaSha256="b" * 64),
        ):
            approved = copy.deepcopy(self.approved)
            mutation(approved)
            with self.subTest(mutation=mutation), self.assertRaises(ValueError):
                rebind(approved, self.changed(), self.path, self.root)

    def test_refuses_missing_or_changed_audio_and_image_bytes(self):
        paths = {clip["path"] for clip in self.approved["media"]["audio"].values()}
        paths.add(self.approved["media"]["image"]["path"])
        for relative in paths:
            path = self.root / relative
            original = path.read_bytes()
            for replacement in (None, b"changed media"):
                with self.subTest(path=relative, replacement=replacement):
                    if replacement is None:
                        path.unlink()
                    else:
                        path.write_bytes(replacement)
                    with self.assertRaisesRegex(ValueError, "missing or unsafe media|media hash mismatch"):
                        rebind(self.approved, self.changed(), self.path, self.root)
                    path.write_bytes(original)

    def test_refuses_unchanged_or_invalid_vocabulary(self):
        with self.assertRaisesRegex(ValueError, "unchanged"):
            rebind(self.approved, copy.deepcopy(self.approved), self.path, self.root)
        for tip in ({"surface": "test"}, {"surface": "a", "reading": "a", "gloss": "a", "word": "missing"}):
            updated = self.changed()
            updated["vocabulary"] = [tip]
            with self.subTest(tip=tip), self.assertRaises(ValueError):
                rebind(self.approved, updated, self.path, self.root)

    def test_legacy_rebind_removes_review_and_preserves_verified_media(self):
        approved = passage()
        audio = self.root / "audio" / "example.ogg"
        audio.parent.mkdir()
        audio.write_bytes(opus(20000))
        digest = hashlib.sha256(audio.read_bytes()).hexdigest()
        approved["audio"] = {
            "path": "audio/example.ogg", "sha256": digest, "contentSha256": legacy.content_hash(approved),
            "durationMs": 20000, "turns": [{"id": "one", "startMs": 0, "endMs": 20000}],
        }
        approved["audioReview"] = {
            "status": "approved", "audioSha256": digest, "contentSha256": legacy.content_hash(approved),
            "reviewedOn": "2026-10-24", "note": "Test-only declaration, not actual listening approval.",
        }
        updated = copy.deepcopy(approved)
        updated["vocabulary"] = [{"surface": "テスト", "reading": "テスト", "gloss": "test"}]
        result = rebind(approved, updated, "listening/example.json", self.root)
        self.assertNotIn("audioReview", result)
        self.assertFalse(legacy.validate_document(result, "listening/example.json", self.root))
        original_audio = copy.deepcopy(approved["audio"])
        original_audio["contentSha256"] = legacy.content_hash(result)
        self.assertEqual(result["audio"], original_audio)
        updated["audio"]["turns"][0]["endMs"] -= 1
        with self.assertRaisesRegex(ValueError, "only vocabulary"):
            rebind(approved, updated, "listening/example.json", self.root)
        audio.write_bytes(b"corrupt")
        with self.assertRaisesRegex(ValueError, "audio hash mismatch"):
            rebind(approved, result, "listening/example.json", self.root)

    def test_cli_reads_approved_git_revision_and_leaves_refused_input_untouched(self):
        from rebind_listening_task_media import __file__ as script

        def git(*args):
            return subprocess.run(["git", "-C", str(self.root), *args], check=True,
                                  capture_output=True, encoding="utf-8").stdout.strip()

        git("init", "--quiet")
        git("config", "user.name", "Fixture")
        git("config", "user.email", "fixture@example.invalid")
        package = self.root / self.path
        package.parent.mkdir()
        package.write_text(json.dumps(self.approved, ensure_ascii=False), encoding="utf-8")
        git("add", ".")
        git("-c", "commit.gpgsign=false", "commit", "--quiet", "-m", "Approved test fixture")
        revision = git("rev-parse", "HEAD")
        updated = self.changed()
        updated["title"] = "Refused"
        package.write_text(json.dumps(updated), encoding="utf-8")
        original = package.read_bytes()
        command = [sys.executable, script, self.path, "--root", str(self.root), "--baseline-ref", revision]
        refused = subprocess.run(command, capture_output=True, encoding="utf-8")
        self.assertNotEqual(refused.returncode, 0)
        self.assertIn("only vocabulary", refused.stderr)
        self.assertEqual(package.read_bytes(), original)
        package.write_text(json.dumps(self.changed()), encoding="utf-8")
        success = subprocess.run(command, check=True, capture_output=True, encoding="utf-8")
        self.assertEqual(json.loads(success.stdout)["baselineCommit"], revision)
        self.assertNotIn("approval", json.loads(package.read_text(encoding="utf-8")))


if __name__ == "__main__":
    unittest.main()
