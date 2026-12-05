"""Prepare the inspected B200 publisher; review closure still gates publication."""
from pathlib import Path
import ast
import sys

F = Path(__file__).parent
source = (F / "b199-publication-effective.py").read_text("utf-8")
for before, after in (
    ("b199", "b200"), ("B199", "B200"),
    ("batch-199", "batch-200"), ("batch 199", "batch 200"),
    ('"--batch", "199"', '"--batch", "200"'),
):
    assert before in source, before
    source = source.replace(before, after)
assert "199" not in source
anchor = '        run("git", "-c", "core.safecrlf=false", "add", "--", PUB, LEDGER)'
assert source.count(anchor) == 1
source = source.replace(anchor, '''        erratum_source = FILES / "issue73-historical-evidence-erratum.json"
        erratum = json.loads(erratum_source.read_bytes())
        for field in ("originalIndependentReview", "laterNativeWitness"):
            item = erratum[field]
            raw = subprocess.check_output(
                ["git", "-c", "core.longpaths=true", "show",
                 receipt_parent + ":" + item["path"]], cwd=ROOT)
            assert hashlib.sha256(raw).hexdigest() == item["sha256"]
        frozen = json.loads(subprocess.check_output(
            ["git", "show", receipt_parent + ":" + erratum["affectedRecord"]], cwd=ROOT))
        assert frozen["historicalFinding"]["originalReportSha256"] == erratum["laterNativeWitness"]["sha256"]
        erratum_path = "docs/n1-reviews/issue-073-historical-evidence-erratum.json"
        assert not (ROOT / erratum_path).exists()
        (ROOT / erratum_path).write_bytes(erratum_source.read_bytes())
        run("git", "-c", "core.safecrlf=false", "add", "--", PUB, LEDGER, erratum_path)''')
source = source.replace(
    'sign("Record verified B200 content CI and archive receipt")',
    'sign("Record verified B200 delivery and clarify issue 73 evidence labels")')
ast.parse(source)
effective = F / "b200-publication-effective.py"
raw = source.encode("utf-8")
if effective.exists():
    assert effective.read_bytes() == raw
else:
    effective.write_bytes(raw)
assert len(sys.argv) == 2 and sys.argv[1] in {"prepare", "content", "receipt", "verify"}
if sys.argv[1] == "prepare":
    print("B200 publisher prepared; no repository changes or network calls.")
else:
    exec(compile(source, str(effective), "exec"))
