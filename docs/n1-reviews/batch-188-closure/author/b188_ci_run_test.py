"""Small regression cases for the observed B187 run-list omission."""
import json
import unittest

from b188_ci_run import discover_ci

REPO = "stop-cran/learning-japanese"
COMMIT = "a26b5a1ca664a251ac3af8e13f4674388526ef18"
RUN = 46934487776


class DiscoveryTests(unittest.TestCase):
    def invoke(self, *, listed=False, overrides=None, hint_repo=REPO):
        calls = []

        def gh(*args):
            calls.append(args)
            if args[:2] == ("run", "list"):
                return json.dumps([{"databaseId": RUN, "headSha": COMMIT}] if listed else [])
            if "/check-runs" in args[1]:
                return json.dumps({"check_runs": [{
                    "name": "validate", "head_sha": COMMIT,
                    "details_url": f"https://github.com/{hint_repo}/actions/runs/{RUN}/job/123",
                }]})
            self.assertEqual(args, ("api", f"repos/{REPO}/actions/runs/{RUN}"))
            record = {
                "id": RUN, "head_sha": COMMIT, "head_branch": "main", "event": "push",
                "workflow_id": 378446878, "path": ".github/workflows/validate.yml",
                "status": "in_progress", "conclusion": None, "run_attempt": 1,
                "html_url": f"https://github.com/{REPO}/actions/runs/{RUN}",
            }
            record.update(overrides or {})
            return json.dumps(record)

        return discover_ci(gh, REPO, COMMIT, attempts=1, interval=0), calls

    def test_omitted_list_uses_verified_commit_hint(self):
        record, calls = self.invoke()
        self.assertEqual(record["run"]["id"], RUN)
        self.assertEqual(record["attempts"][0]["filteredRunList"], [])
        self.assertTrue(record["discoveryOnly"])
        self.assertIsNone(record["run"]["conclusion"])
        self.assertEqual(len(calls), 3)

    def test_listed_run_is_still_independently_verified(self):
        record, calls = self.invoke(listed=True)
        self.assertEqual(record["run"]["head_sha"], COMMIT)
        self.assertEqual(len(calls), 2)

    def test_wrong_commit_branch_event_or_workflow_is_rejected(self):
        for overrides in ({"head_sha": "0" * 40}, {"head_branch": "other"},
                          {"event": "pull_request"}, {"workflow_id": 1},
                          {"path": ".github/workflows/other.yml"}):
            with self.subTest(overrides=overrides), self.assertRaises(RuntimeError):
                self.invoke(overrides=overrides)

    def test_external_repository_hint_is_rejected(self):
        with self.assertRaises(RuntimeError):
            self.invoke(hint_repo="other/repo")


if __name__ == "__main__":
    unittest.main()
