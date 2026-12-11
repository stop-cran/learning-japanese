import copy
import hashlib
import io
import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch
import zipfile

import build_manifest
import check_content_budget as budget_tool
from check_content_budget import archive_names, check
from validate_listening import content_hash, validate_document


def passage():
    return {
        "schemaVersion": 1, "id": "example", "jlpt": 5, "kind": "monologue",
        "title": "A message", "topic": "routine", "levelRationale": "Short basic sentences.",
        "speakers": [{"id": "a", "voice": "ja-JP-NanamiNeural", "ratePercent": -10}],
        "turns": [{"id": "one", "speaker": "a", "text": "こんにちは。", "translation": "Hello."}],
        "questions": [{
            "id": f"q-{number}", "mainPoint": number == 0, "prompt": f"Question {number}?",
            "options": [{"id": f"a-{option}", "label": f"Choice {option}", "rationale": "Fixture rationale."}
                        for option in range(4)],
            "answer": "a-0", "evidence": ["one"], "explanation": "Fixture explanation.",
        } for number in range(3)],
    }


class ListeningTests(unittest.TestCase):
    def test_pending_and_exact_approval_bindings(self):
        data = passage()
        self.assertFalse(validate_document(data, "listening/example.json"))
        digest = content_hash(data)
        data["audio"] = {"path": "audio/example.ogg", "sha256": "a" * 64, "contentSha256": digest,
                         "durationMs": 20000, "turns": [{"id": "one", "startMs": 250, "endMs": 19500}]}
        self.assertFalse(validate_document(data, "listening/example.json"))
        data["audioReview"] = {"status": "approved", "audioSha256": "a" * 64,
                               "contentSha256": digest, "reviewedOn": "2026-10-22", "note": "Test declaration only."}
        self.assertTrue(validate_document(data, "listening/example.json"))
        for change in ("question", "audio", "timing"):
            with self.subTest(change=change):
                changed = copy.deepcopy(data)
                if change == "question":
                    changed["questions"][0]["options"][0]["label"] = "Changed tested fact"
                elif change == "audio":
                    changed["audio"]["sha256"] = "b" * 64
                else:
                    changed["audio"]["turns"][0]["endMs"] = 20001
                with self.assertRaises(ValueError):
                    validate_document(changed, "listening/example.json")

    def test_explicit_null_audio_or_review_is_rejected_not_a_silent_draft(self):
        approved = passage()
        approved["audio"] = {"path": "audio/example.ogg", "sha256": "a" * 64, "contentSha256": content_hash(approved),
                             "durationMs": 20000, "turns": [{"id": "one", "startMs": 250, "endMs": 19500}]}
        for base, name in ((passage(), "audio"), (passage(), "audioReview"), (approved, "audioReview")):
            with self.subTest(name=name, has_audio="audio" in base):
                data = copy.deepcopy(base)
                data[name] = None
                with self.assertRaisesRegex(ValueError, f"omit {name}"):
                    validate_document(data, "listening/example.json")

    def test_option_labels_reject_list_markers_but_keep_answer_numbers(self):
        for label in ("B) Platform 3", "1. Platform 3", "2)Platform 3", "(c) Platform 3", "1。月に六万円"):
            data = passage()
            data["questions"][0]["options"][1]["label"] = label
            with self.subTest(label=label), self.assertRaisesRegex(ValueError, 'list marker.*"(Platform 3|月に六万円)"'):
                validate_document(data, "listening/example.json")
        for label in ("2:30 p.m.", "2.5 hours", "3 people", "A.M. train", "3、4人", "Platform 3"):
            data = passage()
            data["questions"][0]["options"][1]["label"] = label
            with self.subTest(label=label):
                self.assertFalse(validate_document(data, "listening/example.json"))

    def test_strict_n5_questions_and_evidence(self):
        for mutation in (
            lambda d: d.update(jlpt=True), lambda d: d.update(jlpt=4),
            lambda d: d["questions"][1].update(mainPoint=True),
            lambda d: d["questions"][0].update(answer="missing"),
            lambda d: d["questions"][0].update(evidence=["absent"]),
            lambda d: d["questions"][0]["options"][1].update(label="Choice 0"),
            lambda d: d["turns"][0].update(speaker="missing"),
            lambda d: d.update(image="images/../unsafe.webp"),
        ):
            data = passage()
            mutation(data)
            with self.assertRaises(ValueError):
                validate_document(data, "listening/example.json")

    def test_manifest_separates_binary_audio_and_binds_content_version(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / "listening").mkdir()
            (root / "audio").mkdir()
            before = build_manifest.build_manifest(root)
            (root / "listening" / "example.json").write_text(json.dumps(passage()), encoding="utf-8")
            audio = root / "audio" / "example.ogg"
            audio.write_bytes(b"binary\r\ncontent")
            added = build_manifest.build_manifest(root)
            self.assertEqual({}, added["files"])
            self.assertIn("listening/example.json", added["listening"])
            self.assertEqual(hashlib.sha256(audio.read_bytes()).hexdigest(), added["audio"]["audio/example.ogg"])
            self.assertNotEqual(before["contentVersion"], added["contentVersion"])
            audio.write_bytes(b"binary\ncontent")
            self.assertNotEqual(added["contentVersion"], build_manifest.build_manifest(root)["contentVersion"])

    def test_complete_archive_budget_includes_skipped_files_and_audio_envelope(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / "audio").mkdir()
            (root / "docs").mkdir()
            (root / "audio" / "a.ogg").write_bytes(b"audio")
            (root / "docs" / "ignored.txt").write_bytes(b"ignored documentation")
            budget = check(root, ["audio/a.ogg", "docs/ignored.txt"])
            self.assertEqual(5, budget["retainedBytes"])
            self.assertEqual(26, budget["inflatedBytes"])
            (root / "audio" / "a.ogg").write_bytes(b"x" * (512 * 1024 + 1))
            with self.assertRaisesRegex(ValueError, "per-file"):
                check(root, ["audio/a.ogg"])

    def test_budget_inventory_matches_git_archive_and_keeps_untracked_runtime_files(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            attributes = (Path(__file__).resolve().parent.parent / ".gitattributes").read_bytes()
            (root / ".gitattributes").write_bytes(attributes + b"\n/words/example.md -export-ignore\n")
            runtime = ["words/example.md", "audio/example.ogg", "manifest.json", "README.md"]
            authoring = ["docs/evidence.json", "tools/example.py", ".github/workflows/example.yml"]
            for name in runtime + authoring + ["skipped.txt"]:
                path = root / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(b"fixture")
            digest = hashlib.sha256(b"fixture").hexdigest()
            (root / "manifest.json").write_text(json.dumps({
                "files": {"words/example.md": digest}, "audio": {"audio/example.ogg": digest},
            }), encoding="utf-8")
            subprocess.run(["git", "init", "--quiet"], cwd=root, check=True, capture_output=True)
            subprocess.run(["git", "add", "--all"], cwd=root, check=True, capture_output=True)
            tree = subprocess.check_output(["git", "write-tree"], cwd=root).decode().strip()
            raw = subprocess.check_output(
                ["git", "archive", "--format=zip", "--prefix=repository/", tree], cwd=root,
            )
            with zipfile.ZipFile(io.BytesIO(raw)) as archive:
                files = {item.filename.removeprefix("repository/") for item in archive.infolist()
                         if not item.is_dir()}
                entry_count = len(archive.infolist())
            names = archive_names(root)
            self.assertEqual(files, set(names))
            self.assertEqual(set(runtime + ["skipped.txt", ".gitattributes"]), set(names))
            self.assertEqual(entry_count, check(root, names)["entries"])
            self.assertEqual(0, len(set(authoring) & set(names)))
            (root / "words" / "new.md").write_bytes(b"new")
            (root / "docs" / "new.json").write_bytes(b"new")
            self.assertIn("words/new.md", archive_names(root))
            self.assertNotIn("docs/new.json", archive_names(root))
            for name in ("manifest.json", "words/example.md", "audio/example.ogg"):
                with self.subTest(excluded=name):
                    (root / ".gitattributes").write_bytes(
                        attributes + f"\n/{name} export-ignore\n".encode("utf-8"))
                    with self.assertRaisesRegex(ValueError, "manifest/runtime"):
                        archive_names(root)

    def test_entry_budget_is_inclusive_and_stays_below_android_hard_limit(self):
        self.assertEqual(18_000, budget_tool.MAX_ENTRIES)
        self.assertLess(budget_tool.MAX_ENTRIES, 20_000)
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / "manifest.json").write_bytes(b"{}")
            with patch.object(budget_tool, "MAX_ENTRIES", 2):
                self.assertEqual(2, check(root, ["manifest.json"])["entries"])
            with patch.object(budget_tool, "MAX_ENTRIES", 1):
                self.assertEqual(["content exceeds archive entry headroom"],
                                 check(root, ["manifest.json"])["legacyZipWarnings"])
                with self.assertRaisesRegex(ValueError, "entry"):
                    check(root, ["manifest.json"], strict_legacy=True)

    def test_default_entry_budget_accepts_18000_and_rejects_18001(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            names = [f"ignored-{index}.txt" for index in range(17_999)]
            for name in names:
                (root / name).touch()
            self.assertEqual(18_000, check(root, names, strict_legacy=True)["entries"])
            (root / "extra.txt").touch()
            with self.assertRaisesRegex(ValueError, "entry"):
                check(root, names + ["extra.txt"], strict_legacy=True)


class ListeningVoiceTests(unittest.TestCase):
    def test_unknown_voice_is_warned_and_usage_counts_all_runtime_speakers(self):
        import listening_voices
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / "listening").mkdir()
            (root / "listening-tasks").mkdir()
            (root / "listening" / "a.json").write_text(json.dumps({"speakers": [
                {"id": "x", "voice": "ja-JP-NaokiNeural"}, {"id": "y", "voice": "ja-JP-ZedNeural"}]}), encoding="utf-8")
            (root / "listening-tasks" / "b.json").write_text(json.dumps({"speakers": [
                {"id": "z", "voice": "ja-JP-NaokiNeural"}]}), encoding="utf-8")
            catalog = {"ja-JP-NaokiNeural": {}, "ja-JP-ShioriNeural": {}}
            warnings = listening_voices.voice_warnings(root, catalog)
            self.assertEqual(1, len(warnings))
            self.assertIn("ja-JP-ZedNeural", warnings[0])
            counts = listening_voices.usage(root, catalog)
            self.assertEqual((2, 0), (counts["ja-JP-NaokiNeural"], counts["ja-JP-ShioriNeural"]))

    def test_current_runtime_voices_are_catalogued(self):
        import listening_voices
        self.assertEqual([], listening_voices.voice_warnings())


if __name__ == "__main__":
    unittest.main()
