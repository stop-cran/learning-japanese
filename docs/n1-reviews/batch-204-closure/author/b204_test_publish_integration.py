"""Exercise only the publisher's read-only parent guard on the real merge graph."""
import ast
import copy
import hashlib
import json
import subprocess
import sys
from pathlib import Path

F = Path(__file__).parent
source = (F / sys.argv[1]).read_text("utf-8")
tree = ast.parse(source)
branches = [
    node for node in ast.walk(tree)
    if isinstance(node, ast.If) and isinstance(node.test, ast.Subscript)
    and isinstance(node.test.value, ast.Name) and node.test.value.id == "integration"
    and isinstance(node.test.slice, ast.Constant) and node.test.slice.value == "merged"
]
branch, = branches
assert all(isinstance(node, (ast.Assert, ast.Expr)) for node in branch.body)
code = compile(ast.Module(body=branch.body, type_ignores=[]), sys.argv[1] + ":merged-guard", "exec")
record = json.loads((F / "b204-integration-local-commit-v2.json").read_bytes())
ledger = {
    "integratedSnapshot": record["snapshot"], "reviewedSnapshot": record["reviewedSnapshot"],
    "baseCommit": record["baseCommit"],
}
integration = {
    "merged": True, "upstream": record["baseCommit"], "previousHead": record["previousHead"],
}


def git(*args):
    assert args[:1] == ("rev-parse",)
    return subprocess.check_output(["git", *args]).decode().strip()


def run(*args):
    assert args[:3] == ("git", "merge-base", "--is-ancestor")
    subprocess.run(args, check=True)


exec(code, {"git": git, "run": run, "ledger": ledger, "integration": integration})
first = json.loads((F / "b204-integration-local-commit.json").read_bytes())


def historical_git(*args):
    assert args[0] == "rev-parse" and len(args) == 2 and args[1].startswith("HEAD")
    return git(args[0], first["snapshot"] + args[1][4:])


exec(code, {
    "git": historical_git, "run": run,
    "ledger": {"integratedSnapshot": first["snapshot"], "reviewedSnapshot": first["reviewedSnapshot"],
               "baseCommit": first["baseCommit"]},
    "integration": {"merged": True, "upstream": first["baseCommit"]},
})
rejected = []
for name, changed_ledger, changed_integration in (
    ("wrong-first-parent", ledger, {**integration, "previousHead": record["reviewedSnapshot"]}),
    ("wrong-upstream-parent", {**ledger, "baseCommit": record["previousHead"]}, integration),
    ("wrong-integrated-head", {**ledger, "integratedSnapshot": record["previousHead"]}, integration),
    ("review-not-in-first-parent", {**ledger, "reviewedSnapshot": record["baseCommit"]}, integration),
):
    try:
        exec(code, {"git": git, "run": run, "ledger": copy.deepcopy(changed_ledger),
                    "integration": copy.deepcopy(changed_integration)})
    except (AssertionError, subprocess.CalledProcessError):
        rejected.append(name)
    else:
        raise AssertionError("Invalid merge accepted: " + name)
print(json.dumps({"publisher": sys.argv[1], "snapshot": record["snapshot"],
                  "publisherSha256": hashlib.sha256(source.encode("utf-8")).hexdigest(),
                  "originalGuardSha256": hashlib.sha256((F / "b204-publication-effective.py").read_bytes()).hexdigest(),
                  "redOutputSha256": hashlib.sha256((F / "b204-publisher-parent-red.txt").read_bytes()).hexdigest(),
                  "validRepeatedMergeAccepted": True, "originalMergeAccepted": True,
                  "rejectedControls": rejected,
                  "noAuthenticationCommitOrPushExecuted": True}))
