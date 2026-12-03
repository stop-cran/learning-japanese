"""Adapt the inspected publisher, guarding every outgoing commit's identity."""
import ast
from pathlib import Path
import sys

files = Path(__file__).parent
source = (files / "b190-publication-effective.py").read_text("utf-8")
source = source.replace("b190", "b191").replace("B190", "B191")
source = source.replace("batch-190", "batch-191").replace("batch 190", "batch 191")
source = source.replace('"--batch", "190"', '"--batch", "191"')
assert "190" not in source


def replace(before, after):
    global source
    assert source.count(before) == 1, (before, source.count(before))
    source = source.replace(before, after)


replace("def release(base):", '''
def check_outgoing(base, head):
    commits = git("rev-list", "--reverse", base + ".." + head).splitlines()
    assert commits and commits[-1] == head
    rows = []
    for commit in commits:
        identity = git("show", "-s",
                       "--format=%H%x00%G?%x00%GF%x00%an%x00%ae%x00%cn%x00%ce",
                       commit).split("\\0")
        expected = [commit, "G", KEY, "Roman Konstantinovskiy", "stop-cran@list.ru",
                    "Roman Konstantinovskiy", "stop-cran@list.ru"]
        assert identity == expected, ("Outgoing identity mismatch", commit, identity)
        run("git", "verify-commit", commit)
        rows.append({"commit": commit, "signature": identity[1], "key": identity[2],
                     "authorEmail": identity[4], "committerEmail": identity[6]})
    record = {"base": base, "head": head, "commits": rows,
              "limits": "Local signature/identity gate, not GitHub verification."}
    path = FILES / ("b191-outgoing-" + head[:12] + ".json")
    if path.exists():
        assert json.loads(path.read_bytes()) == record
    else:
        path.write_text(json.dumps(record, indent=2) + "\\n", "utf-8")
    return commits


def verify_github_identities(commits, head):
    rows = []
    for commit in commits:
        data = json.loads(gh("api", f"repos/{REPO}/commits/{commit}"))
        assert data["sha"] == commit
        signature = data["commit"]["verification"]
        assert signature["verified"] and signature["reason"] == "valid", commit
        assert data["author"]["login"] == data["committer"]["login"] == "stop-cran", commit
        assert data["commit"]["author"]["email"] == "stop-cran@list.ru", commit
        assert data["commit"]["committer"]["email"] == "stop-cran@list.ru", commit
        rows.append({"commit": commit, "verified": True, "reason": "valid",
                     "authorLogin": "stop-cran", "committerLogin": "stop-cran"})
    path = FILES / ("b191-github-identities-" + head[:12] + ".json")
    record = {"head": head, "commits": rows}
    if path.exists():
        assert json.loads(path.read_bytes()) == record
    else:
        path.write_text(json.dumps(record, indent=2) + "\\n", "utf-8")


def release(base):''')
replace(
    '    run("git", "merge-base", "--is-ancestor", base, head)\n',
    '    run("git", "merge-base", "--is-ancestor", base, head)\n'
    '    outgoing = check_outgoing(base, head)\n',
)
replace(
    '    return verify(head)\n',
    '    verify_github_identities(outgoing, head)\n'
    '    return verify(head)\n',
)
ast.parse(source)
effective = files / "b191-publication-effective.py"
effective.write_text(source, encoding="utf-8", newline="\n")
if len(sys.argv) != 2 or sys.argv[1] not in {"prepare", "content", "receipt", "verify"}:
    raise SystemExit("Use prepare, content, receipt or verify.")
if sys.argv[1] == "prepare":
    print("B191 publisher prepared; no repository changes or network calls.")
else:
    exec(compile(source, str(effective), "exec"))
