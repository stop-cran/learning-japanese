"""Complete one skipped source-file range with the original Grok reviewer."""
import hashlib
import json
import subprocess
from pathlib import Path

files = Path(__file__).parent
state = json.loads((files / "b189-panel-state.json").read_bytes())
packet = Path(state["packet"])
runs = files / "b189-review-runs"
previous = json.loads((runs / "grok-followup-trace.json").read_bytes())
head = subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip()
assert head == previous["snapshot"]
assert not subprocess.check_output(
    ["git", "-c", "core.longpaths=true", "status", "--porcelain"]).strip()
missing = "confirm-families-8.txt"
assert previous["confirmationFilesWithoutExactFullReturn"] == [missing]
assert len(previous["confirmationFilesVerified"]) == 20
assert previous["maxConcurrentToolCalls"] == previous["maxToolRequestsPerResponse"] == 1
access = json.loads((files / "b189-review-access-audit.json").read_bytes())
scope = next(row for row in access["reports"]
             if row["reviewer"] == "grok" and row["stage"] == "followup")
assert not scope["deniedRequests"], "Do not retry a denied resource"
inventory = json.loads((packet / "confirmation-inventory.json").read_bytes())
assert inventory["snapshot"] == head
for name, row in inventory["files"].items():
    assert hashlib.sha256((packet / name).read_bytes()).hexdigest() == row["sha256"]
target = packet / missing
assert len(target.read_text("utf-8").splitlines()) == 679
prompt = (
    f"Complete one bounded evidence-delivery gap in your own B189 confirmation at {head}. "
    "Your successful reads of confirm-families-8.txt returned lines1-250 and500-679, leaving "
    "251-499 unread. The request starting at740 failed because the file ends at679; it was "
    "an out-of-range error, not a permission denial. No denied resource is being retried and "
    "no permission is expanded. The original incomplete report and trace remain preserved. "
    f"Read this exact existing 16KB file COMPLETELY with ONE view call, without view_range: {target}\n"
    "Inspect the complete family entries against the B189 articles and comparisons you already "
    "read in this same session. Then return a short addendum with the exact snapshot, this "
    "additional source scope, any changed comprehensibility/scoped-coverage verdict or new "
    "actionable finding, and remaining limits. Your assigned facet stays comprehensibility, "
    "including scoped coverage; do not claim independent correctness or quiz-safety review. "
    "Do not claim a fresh full21-file review: this adds one complete file to20 earlier complete "
    "returns on unchanged bytes. No other reads, web requests, commands, edits, delegation or "
    "new permissions. One tool call per response, serially."
)
task = packet / "grok-coverage-task.txt"
snapshot = runs / "coverage-snapshot"
assert not task.exists() and not snapshot.exists()
task.write_text(prompt + "\n", "utf-8", newline="\n")
snapshot.write_text(head + "\n", "ascii")
launcher = (files / "b171_panel.py").read_text("utf-8").replace("b171", "b189")
before = '"--available-tools", "view", "web_fetch", "--allow-tool", "read", "--allow-tool", "web_fetch",'
assert launcher.count(before) == 1
launcher = launcher.replace(before, '"--available-tools", "view", "--allow-tool", "read",')
namespace = {"__file__": str(files / "b189-coverage-launcher.py"), "__name__": "coverage_launcher"}
exec(compile(launcher, namespace["__file__"], "exec"), namespace)
namespace["review"]("grok", "coverage")
trace_source = (files / "b171_trace.py").read_text("utf-8").replace("b171", "b189")
start = trace_source.index('        required = {path.name')
end = trace_source.index('        out["confirmationFilesVerified"]', start)
trace_source = trace_source[:start] + f'        required = {{{missing!r}}}\n' + trace_source[end:]
before = 'assert max_active <= 1, "Parallel reviewer tool calls: disclose and resolve"'
assert trace_source.count(before) == 1
trace_source = trace_source.replace(
    before, 'assert max_active <= 1 and out["maxToolRequestsPerResponse"] <= 1, "Nonserial coverage read"')
namespace = {"__file__": str(files / "b189-coverage-trace-effective.py"), "__name__": "coverage_trace"}
exec(compile(trace_source, namespace["__file__"], "exec"), namespace)
namespace["audit"]("grok", "coverage")
added = json.loads((runs / "grok-coverage-trace.json").read_bytes())
assert added["snapshot"] == head and added["sessionId"] == previous["sessionId"]
assert added["requestedModel"] == previous["requestedModel"] == "grok-4.7"
assert added["dispatchModels"] == added["responseModels"] == ["grok-4.7"]
assert previous["lastEvent"] < added["firstCall"] <= added["lastEvent"]
assert len(added["reads"]) == 1 and added["reads"][0]["tool"] == "view"
assert not added["unsuccessfulToolCalls"] and added["confirmationFilesVerified"] == [missing]
combined = sorted(set(previous["confirmationFilesVerified"]) | {missing})
expected = {name for name in inventory["files"] if name.startswith((
    "confirm-articles-", "confirm-diff-", "confirm-families-", "confirm-comparison-",
    "confirm-external", "confirm-frozen"))} | {"confirm-source-evidence.json"}
assert set(combined) == expected and len(combined) == 21
aggregate = {
    "snapshot": head, "sessionId": added["sessionId"],
    "maxConcurrentToolCalls": 1, "maxToolRequestsPerResponse": 1,
    "confirmationFilesVerified": combined, "confirmationFilesWithoutExactFullReturn": [],
    "firstCall": previous["firstCall"], "lastEvent": added["lastEvent"],
    "stageCounts": {"followup": 20, "coverage": 1},
    "traces": {stage: hashlib.sha256((runs / f"grok-{stage}-trace.json").read_bytes()).hexdigest()
               for stage in ("followup", "coverage")},
    "inventorySha256": hashlib.sha256((packet / "confirmation-inventory.json").read_bytes()).hexdigest(),
    "limits": "Twenty earlier complete returns plus one exact additional full return; not a fresh21-file pass. The original partial source read, invalid ranges, failed gate and report remain preserved.",
}
path = runs / "grok-confirmation-coverage.json"
assert not path.exists()
path.write_text(json.dumps(aggregate, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"snapshot": head, "earlierFiles": 20, "additionalFiles": 1,
                  "combinedVerifiedFiles": len(combined), "expandedPermissions": False}))
