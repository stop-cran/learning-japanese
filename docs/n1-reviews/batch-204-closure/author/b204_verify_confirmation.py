"""Check the revised delivery packet, its full diff and every bound input."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b204_verify_packets.py").read_text("utf-8")
for before, after in (
    ("33545cd8713e21c077d80b8c9db8cc82700bb4ff", "0633ae36089d0a86b6a6ca195966d195c9daff58"),
    ('"comparison": 139', '"comparison": 142'),
    ("5026189a7eeb2065", "53ee7b2312be6034"),
    (
        'exec(compile(source, "B204 shared-text verifier", "exec"))',
        'source = source.replace("b204-panel-state.json", "b204-revised-panel-state.json")\n'
        'source = source.replace("b204-mechanical-", "b204-confirmation-")\n'
        'exec(compile(source, "B204 revised shared-text verifier", "exec"))',
    ),
):
    assert before in source, before
    source = source.replace(before, after)
marker = 'out = F / "b204-review-packet-verification.json"'
assert source.count(marker) == 1
source = source.replace(marker, r'''
prose = json.loads(joined(mechanical, "prose-comparison-index"))["articles"]
check_articles(sections(joined(mechanical, "prose-comparison")), prose)
assert len(prose) == 51
reference_diff = subprocess.check_output([
    "git", "-c", "core.quotepath=false", "diff", "--unified=5",
    "33545cd8713e21c077d80b8c9db8cc82700bb4ff", SNAPSHOT, "--",
    *state["commonNewArticles"], "manifest.json",
]).decode("utf-8").replace("\r\n", "\n").rstrip()
assert joined(mechanical, "review-diff").replace("\r\n", "\n").rstrip() == reference_diff
proof = json.loads(joined(mechanical, "proof-bindings"))
assert proof["snapshot"] == SNAPSHOT and proof["contentVersion"] == "53ee7b2312be6034"
for name, expected in proof["inputs"].items():
    path = F.joinpath(*name.split("/")).resolve()
    assert path.is_relative_to(F)
    assert sha(path.read_bytes()) == expected, name
native = json.loads(joined(mechanical, "native-run-index"))
assert len(native) == 8
assert sum(row["exitCode"] == 0 for row in native) == 5
assert sum(row["exitCode"] == 1 for row in native) == 3
assert [row["lastStdoutLine"] for row in native
        if "confirmation-hiei" in row["rawReportPath"]] == ["result\t5801\t2\t128\t114"]
record["completeBodyLinkedComparisonArticles"] = len(prose)
record["exactRevisionDiffVerified"] = True
record["rehashedBoundEvidenceInputs"] = len(proof["inputs"])
record["nativeRunRecords"] = len(native)
record["intentionalNegativeNativeRecords"] = 3
out = F / "b204-confirmation-packet-verification.json"
''')
exec(compile(source, "B204 confirmation packet verifier", "exec"))
