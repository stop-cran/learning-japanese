"""Exercise the actual publisher lineage gate against B202's real Git history."""
import ast
import copy
import json
import subprocess
import tempfile
import unittest
from pathlib import Path

F, REPO = Path(__file__).parent, Path.cwd()
FINAL = "02e92033219e8703616b1aa7d8e0fde3e32565da"
BASE = "8c9644c276fef74938f5bfc3c056181ee19c94db"
CLOSURE = "docs/n1-reviews/batch-202-closure"


def git(*args):
    return subprocess.check_output(
        ["git", "-c", "core.quotepath=false", *args], cwd=REPO
    ).decode("utf-8").strip()


class PublicationLineage(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        assert git("rev-parse", "HEAD") == FINAL
        source = ast.parse((F / "b202-publication-effective.py").read_text("utf-8"))
        content, = [node for node in ast.walk(source)
                    if isinstance(node, ast.If) and ast.unparse(node.test) == "stage == 'content'"]
        start, = [i for i, node in enumerate(content.body)
                  if isinstance(node, ast.Assign)
                  and isinstance(node.targets[0], ast.Name)
                  and node.targets[0].id == "integration"]
        block = content.body[start:start + 3]
        assert [type(node) for node in block] == [ast.Assign, ast.Assert, ast.If]
        cls.gate = compile(ast.Module(body=block, type_ignores=[]), "publisher-lineage-gate", "exec")
        cls.ledger = json.loads((REPO / "docs" / "n1-sources" / "batch-202-progress.json").read_bytes())
        assert cls.ledger["integration"]["merged"]
        cls.ledger.update(
            reviewedSnapshot=FINAL, integratedSnapshot=FINAL,
            postReviewIntegration={"merged": False, "upstream": BASE},
        )
        cls.runtime = git("diff", "--name-only", BASE, FINAL, "--",
                          "kanji", "words", "strokes", "articles", "manifest.json").splitlines()
        assert len(cls.runtime) == 29

    def check(self, ledger):
        with tempfile.TemporaryDirectory(prefix="b202-lineage-", dir=F) as temporary:
            root = Path(temporary)
            path = root / Path(CLOSURE) / "author" / "b202-integration-evidence.json"
            path.parent.mkdir(parents=True)
            path.write_text(json.dumps({"reviewedPaths": self.runtime}), "utf-8")
            exec(self.gate, {"ledger": ledger, "git": git, "json": json,
                             "ROOT": root, "CLOSURE": CLOSURE})

    def test_merge_before_review_accepts_the_actual_reviewed_head(self):
        self.check(copy.deepcopy(self.ledger))

    def test_wrong_reviewed_runtime_snapshot_is_rejected(self):
        ledger = copy.deepcopy(self.ledger)
        ledger["reviewedSnapshot"] = BASE
        with self.assertRaises(AssertionError):
            self.check(ledger)

    def test_wrong_post_review_upstream_is_rejected(self):
        ledger = copy.deepcopy(self.ledger)
        ledger["postReviewIntegration"]["upstream"] = FINAL
        with self.assertRaises(AssertionError):
            self.check(ledger)

    def test_ordinary_head_cannot_claim_a_post_review_merge(self):
        ledger = copy.deepcopy(self.ledger)
        ledger["postReviewIntegration"]["merged"] = True
        with self.assertRaises(AssertionError):
            self.check(ledger)


if __name__ == "__main__":
    unittest.main()
