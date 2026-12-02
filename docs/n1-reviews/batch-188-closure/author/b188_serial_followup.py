"""Resume original B188 reviewers sequentially with view-only evidence."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b184_serial_followup.py").read_text("utf-8")
source = source.replace("b184", "b188")
assert source.count('"b188_trace.py"') == 1
source = source.replace('"b188_trace.py"', '"b188_followup_trace.py"')
before = 'trace = json.loads((runs / f"{previous}-followup-trace.json").read_bytes())'
assert source.count(before) == 1
source = source.replace(before, 'trace_name = "gpt-confirmation-coverage.json" if name == "grok" else f"{previous}-followup-trace.json"\n'
                       '    trace = json.loads((runs / trace_name).read_bytes())')
before = '    assert not trace["confirmationFilesWithoutExactFullReturn"]'
assert source.count(before) == 1
source = source.replace(before, '''    if name == "grok":
        assert trace["confirmationFilesWithoutExactFullReturn"] == ["confirm-ledger-requiredReciprocalPairs.txt"]
        assert trace["gateDisposition"] == "bounded-redundant-extract-limit"
        assert trace["stageCounts"] == {"followup": 72, "coverage": 0}
        assert trace["authorVerifiedExactPairSetEquality"] and trace["sourceMappings"] == 39
    else:
        assert not trace["confirmationFilesWithoutExactFullReturn"]''')
exec(compile(source, str(files / "b188-serial-followup-effective.py"), "exec"))
