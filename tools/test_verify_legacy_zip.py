import hashlib
import json
import subprocess
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest import mock

import check_content_budget
import verify_legacy_zip as legacy


class LegacyZipTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        card = b"# card\n"
        self.manifest = {"contentVersion": 7, "kanji": {"kanji/a.md": hashlib.sha256(card).hexdigest()}}
        self.files = {"kanji/a.md": card, "manifest.json": json.dumps(self.manifest).encode(),
                      "tools/x.py": b"pass\n"}
        for name, data in self.files.items():
            (self.root / name).parent.mkdir(parents=True, exist_ok=True)
            (self.root / name).write_bytes(data)
        git = ["git", "-c", "user.name=t", "-c", "user.email=t@t", "-c", "commit.gpgsign=false"]
        subprocess.run(["git", "init", "-q"], cwd=self.root, check=True)
        subprocess.run(["git", "-c", "core.autocrlf=false", "add", "-A"], cwd=self.root, check=True)
        subprocess.run([*git, "commit", "-qm", "x"], cwd=self.root, check=True)
        self.commit = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=self.root, text=True).strip()

    def tearDown(self):
        self.tmp.cleanup()

    def zipball(self, files):
        path = self.root / "z.zip"
        prefix = f"owner-repo-{self.commit[:7]}/"
        with zipfile.ZipFile(path, "w") as archive:
            archive.writestr(prefix, b"")
            for name, data in files.items():
                archive.writestr(prefix + name, data)
        return path

    def exported(self):
        return {k: v for k, v in self.files.items() if not k.startswith("tools/")}

    def test_accepts_exact_export_and_keeps_receipt_keys(self):
        receipt = legacy.verify_archive(self.root, self.commit, self.zipball(self.exported()), self.manifest)
        self.assertEqual(1, receipt["verifiedRuntimeHashes"])
        for key in ("manifestEqual", "zipNamesEqualExportedTree", "allPublishingBudgetsPassed",
                    "contributorEvidenceExcluded", "perFileLimitsAndSafePathsPassed"):
            self.assertIs(True, receipt[key])

    def test_rejects_archive_over_the_existing_guards(self):
        path = self.zipball(self.exported())
        for guard in ("MAX_COMPRESSED", "MAX_ENTRIES", "MAX_RETAINED"):
            with self.subTest(guard), mock.patch.object(check_content_budget, guard, 1):
                with self.assertRaises(AssertionError):
                    legacy.verify_archive(self.root, self.commit, path, self.manifest)

    def test_rejects_contributor_files_and_hash_mismatch(self):
        with self.assertRaises(AssertionError):
            legacy.verify_archive(self.root, self.commit, self.zipball(self.files), self.manifest)
        changed = {**self.exported(), "kanji/a.md": b"# other\n"}
        with self.assertRaises(AssertionError):
            legacy.verify_archive(self.root, self.commit, self.zipball(changed), self.manifest)


if __name__ == "__main__":
    unittest.main()
