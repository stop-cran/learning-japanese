"""Complete one misaddressed read in the already-authorized immutable packet."""
import hashlib
import json
import subprocess
from pathlib import Path

files = Path(__file__).parent
state = json.loads((files / "b188-panel-state.json").read_bytes())
packet = Path(state["packet"])
runs = files / "b188-review-runs"
previous = json.loads((runs / "gpt-followup-trace.json").read_bytes())
head = subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip()
assert head == previous["snapshot"]
assert not subprocess.check_output(["git", "status", "--porcelain"]).strip()
missing = "confirm-ledger-requiredReciprocalPairs.txt"
assert previous["confirmationFilesWithoutExactFullReturn"] == [missing]
assert previous["maxConcurrentToolCalls"] == previous["maxToolRequestsPerResponse"] == 1
failed = [row for row in previous["reads"] if not row["success"]]
assert len(failed) == 1 and failed[0]["failedOutsidePacketAttempt"] == missing
inventory = json.loads((packet / "confirmation-inventory.json").read_bytes())
assert inventory["snapshot"] == head
for name, row in inventory["files"].items():
    assert hashlib.sha256((packet / name).read_bytes()).hexdigest() == row["sha256"]
target = packet / missing
assert target.is_file()
prompt = (
    f"Complete one bounded evidence-delivery gap for your own B188 confirmation at {head}. "
    "Your prior read used an incorrect path in the session-state root, outside the permitted "
    "packet. That denied path must NOT be retried. The intended existing file has been in "
    "the authorized packet and its original inventory throughout; no permission is expanded. "
    f"Read this exact existing file completely with one view call: {target}\n"
    "Check its39 required reciprocal pairs against the support/supplementary mappings and "
    "articles you already read for this same snapshot. Return a short addendum with the exact "
    "snapshot, what this one new read establishes, any new actionable finding, and your "
    "assigned-facet/scoped-coverage verdict. Keep your previous reports and remaining limits "
    "intact. Distinguish this one-file addendum from the earlier72-file confirmation: do not "
    "claim a fresh73-file pass. No other reads, web requests, commands, edits, delegation or "
    "new permissions. One tool call per response, serially."
)
task = packet / "gpt-coverage-task.txt"
snapshot = runs / "coverage-snapshot"
assert not task.exists() and not snapshot.exists()
task.write_text(prompt + "\n", "utf-8", newline="\n")
snapshot.write_text(head + "\n", "ascii")
launcher = (files / "b171_panel.py").read_text("utf-8").replace("b171", "b188")
before = '"--available-tools", "view", "web_fetch", "--allow-tool", "read", "--allow-tool", "web_fetch",'
assert launcher.count(before) == 1
launcher = launcher.replace(before, '"--available-tools", "view", "--allow-tool", "read",')
namespace = {"__file__": str(files / "b188-coverage-launcher.py"), "__name__": "coverage_launcher"}
exec(compile(launcher, namespace["__file__"], "exec"), namespace)
namespace["review"]("gpt", "coverage")

trace_source = (files / "b171_trace.py").read_text("utf-8").replace("b171", "b188")
start = trace_source.index('        required = {path.name')
end = trace_source.index('        out["confirmationFilesVerified"]', start)
trace_source = trace_source[:start] + f'        required = {{{missing!r}}}\n' + trace_source[end:]
before = 'assert max_active <= 1, "Parallel reviewer tool calls: disclose and resolve"'
assert trace_source.count(before) == 1
trace_source = trace_source.replace(
    before, 'assert max_active <= 1 and out["maxToolRequestsPerResponse"] <= 1, "Nonserial coverage read"')
namespace = {"__file__": str(files / "b188-coverage-trace-effective.py"), "__name__": "coverage_trace"}
exec(compile(trace_source, namespace["__file__"], "exec"), namespace)
namespace["audit"]("gpt", "coverage")
added = json.loads((runs / "gpt-coverage-trace.json").read_bytes())
assert added["snapshot"] == head and added["sessionId"] == previous["sessionId"]
assert added["requestedModel"] == previous["requestedModel"] == "gpt-6.2-sol"
assert added["dispatchModels"] == added["responseModels"] == ["gpt-6.2-sol"]
assert previous["lastEvent"] < added["firstCall"] <= added["lastEvent"]
assert len(added["reads"]) == 1 and added["reads"][0]["tool"] == "view"
assert not added["unsuccessfulToolCalls"]
assert added["confirmationFilesVerified"] == [missing]
combined = sorted(set(previous["confirmationFilesVerified"]) | set(added["confirmationFilesVerified"]))
assert set(combined) == set(inventory["files"]) and len(combined) == 73
aggregate = {
    "snapshot": head, "sessionId": added["sessionId"],
    "maxConcurrentToolCalls": 1, "maxToolRequestsPerResponse": 1,
    "confirmationFilesVerified": combined, "confirmationFilesWithoutExactFullReturn": [],
    "firstCall": previous["firstCall"], "lastEvent": added["lastEvent"],
    "stageCounts": {"followup": len(previous["confirmationFilesVerified"]), "coverage": 1},
    "traces": {stage: hashlib.sha256((runs / f"gpt-{stage}-trace.json").read_bytes()).hexdigest()
               for stage in ("followup", "coverage")},
    "inventorySha256": hashlib.sha256((packet / "confirmation-inventory.json").read_bytes()).hexdigest(),
    "limits": "Union of72 exact earlier returns and one exact subsequent return on unchanged packet bytes, not a fresh73-file pass. The original failed outside-packet request and incomplete trace remain preserved.",
}
path = runs / "gpt-confirmation-coverage.json"
assert not path.exists()
path.write_text(json.dumps(aggregate, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"snapshot": head, "earlierFiles": 72, "additionalFiles": 1,
                  "combinedVerifiedFiles": len(combined), "expandedPermissions": False}))
