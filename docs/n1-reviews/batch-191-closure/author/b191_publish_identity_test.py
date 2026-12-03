"""Exercise the publication boundary without Git, network access or repository writes."""
import json
from pathlib import Path
import sys
import tempfile
import unittest

SOURCE = Path(sys.argv.pop(1))
KEY = "D4C9A275A218AF747B787AFA9D94B9D311BD26A7"
BASE, ANCESTOR, HEAD = "1" * 40, "2" * 40, "3" * 40


class PublicationIdentityTest(unittest.TestCase):
    def invoke(self, changed=None):
        context = {"__file__": str(SOURCE), "__name__": "publication_identity_test"}
        exec(compile(SOURCE.read_text("utf-8"), str(SOURCE), "exec"), context)
        current = [BASE]
        pushes = []
        valid = ["G", KEY, "Roman Konstantinovskiy", "stop-cran@list.ru",
                 "Roman Konstantinovskiy", "stop-cran@list.ru"]
        rows = {commit: [commit, *valid] for commit in (ANCESTOR, HEAD)}
        if changed:
            column, value = changed
            rows[ANCESTOR][column] = value

        def git(*args):
            if args == ("rev-parse", "HEAD"):
                return HEAD
            if args == ("status", "--porcelain"):
                return ""
            if args == ("rev-list", "--reverse", f"{BASE}..{HEAD}"):
                return f"{ANCESTOR}\n{HEAD}"
            if args[0] == "show" and args[-1] in rows:
                return "\0".join(rows[args[-1]])
            raise AssertionError(("Unexpected Git request", args))

        def run(*args):
            if "push" in args:
                pushes.append(args)
                current[0] = HEAD
            elif args[:2] not in {("git", "merge-base"), ("git", "verify-commit")}:
                raise AssertionError(("Unexpected command", args))

        def gh(*args):
            commit = args[1].rsplit("/", 1)[-1]
            assert args[0] == "api" and commit in rows
            return json.dumps({
                "sha": commit,
                "commit": {
                    "verification": {"verified": True, "reason": "valid"},
                    "author": {"email": "stop-cran@list.ru"},
                    "committer": {"email": "stop-cran@list.ru"},
                },
                "author": {"login": "stop-cran"},
                "committer": {"login": "stop-cran"},
            })

        with tempfile.TemporaryDirectory(prefix="b191-identity-test-", dir=SOURCE.parent) as temp:
            context.update(git=git, run=run, gh=gh, remote=lambda: current[0],
                           verify=lambda commit: {"commit": commit}, FILES=Path(temp))
            if changed:
                with self.assertRaises(AssertionError):
                    context["release"](BASE)
                self.assertEqual(pushes, [])
                self.assertEqual(current[0], BASE)
            else:
                self.assertEqual(context["release"](BASE), {"commit": HEAD})
                self.assertEqual(len(pushes), 1)

    def test_bad_ancestor_identity_prevents_push(self):
        for changed in (
            (1, "U"),
            (2, "0" * 40),
            (4, "unregistered@example.invalid"),
            (6, "unregistered@example.invalid"),
        ):
            with self.subTest(changed=changed):
                self.invoke(changed)

    def test_valid_whole_range_pushes_once(self):
        self.invoke()


unittest.main()
