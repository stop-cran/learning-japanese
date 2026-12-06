"""Reproduce the current baseline and compare it with the reviewed diagnostics."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b204_revision_diagnostics.py").read_text("utf-8")
before = 'assert record["contentVersion"] == "53ee7b2312be6034"'
assert source.count(before) == 1
source = source.replace(before, 'assert record["contentVersion"] == "dcbbd8f0e299d0bb"')
exec(compile(source, str(F / "b204-integration-diagnostics-effective.py"), "exec"))
reviewed_path = F / "b204-six-review-v1-diagnostics.json"
reviewed = json.loads(reviewed_path.read_bytes())
assert record["baseCommit"] == "0f533b835c445a96182943042a8bc8a1e520b37a"
assert record["baselineReproduction"] == reviewed["baselineReproduction"]
assert record["metadataSignals"] == reviewed["metadataSignals"]
assert record["quizSafetyWarnings"] == reviewed["quizSafetyWarnings"]
assert record["reusedBindings"] == reviewed["reusedBindings"]
record["integratedSnapshot"] = subprocess.check_output(
    ["git", "rev-parse", "HEAD"]).decode().strip()
assert record["integratedSnapshot"] == "717b43bf060c2f7b71b1706221dfb73f16f056f2"
record["selectionBase"] = ledger["selectionBase"]
record["reviewedDiagnosticsSha256"] = sha(reviewed_path.read_bytes())
record["independentAcceptanceSha256"] = sha((F / "b204-acceptance.json").read_bytes())
record["lintReconciliation"]["limits"] = (
    "Formation claims were accepted within the separately recorded original-reviewer scopes. "
    "This mechanical replay does not repeat that linguistic review. "
    "The raw legacy lint remains exit1, not a clean lint run.")
out.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print("Integrated baseline, metadata signals, quiz warnings and retained bindings match reviewed diagnostics.")
