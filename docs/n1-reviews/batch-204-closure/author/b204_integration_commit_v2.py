"""Preserve the first local integration while adding the newer accepted main."""
from pathlib import Path
import sys

F = Path(__file__).parent
source = (F / "b204_integration_commit.py").read_text("utf-8")
changes = [
    ('UPSTREAM = "455662043a617ef047ef35e0768751acd1770fbe"',
     'UPSTREAM = "0f533b835c445a96182943042a8bc8a1e520b37a"\nPARENT = "e89a4bad066755c911e20b73a579fd5e21396e9d"'),
    ('assert text("rev-parse", "HEAD") == REVIEWED',
     'assert text("rev-parse", "HEAD") == PARENT'),
    ('len(theirs) == 6', 'len(theirs) == 7'),
    ('assert json.loads(manifest)["contentVersion"] == "24866b2b421921ee"',
     'version = json.loads(manifest)["contentVersion"]\nassert version in (F / "b204-integration-v2-manifest.txt").read_text("utf-8-sig")'),
    ('{r[3:] for r in status} == set(theirs) | {MEMBERSHIP, LEDGER}',
     '{r[3:] for r in status} == {"manifest.json", "words/遠い.md", MEMBERSHIP, LEDGER}'),
    ('"b204-integration-validate.txt"', '"b204-integration-v2-validate.txt"'),
    ('"b204-integration-local-commit.json"', '"b204-integration-local-commit-v2.json"'),
    ('"Integrate accepted main into reviewed N1 B204 candidate"',
     '"Integrate newer main into reviewed N1 B204 candidate"'),
    ('upstream typing-alternative changes. Re-root membership and ledger at45566204',
     'upstream typing-alternative and destination-example changes. Re-root membership and ledger at0f533b83'),
    ('assert text("rev-parse", "HEAD^1") == REVIEWED',
     'assert text("rev-parse", "HEAD^1") == PARENT'),
    ('"snapshot": head, "reviewedSnapshot": REVIEWED, "baseCommit": UPSTREAM,',
     '"snapshot": head, "reviewedSnapshot": REVIEWED, "previousHead": PARENT, "baseCommit": UPSTREAM,'),
    ('"contentVersion": "24866b2b421921ee"', '"contentVersion": version'),
]
for before, after in changes:
    assert source.count(before) == 1, before
    source = source.replace(before, after)
source = source.replace("accepted upstream45566204", "accepted upstream0f533b83")
effective = F / "b204-integration-commit-v2-effective.py"
compile(source, str(effective), "exec")
if effective.exists():
    assert effective.read_text("utf-8") == source
else:
    effective.write_text(source, "utf-8", newline="\n")
assert sys.argv[1:] in ([], ["--prepare"])
if not sys.argv[1:]:
    exec(compile(source, str(effective), "exec"), {"__name__": "__main__", "__file__": str(effective)})
else:
    print("Prepared second integration; no Git state changed.")
