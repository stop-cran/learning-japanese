"""Apply the same actual-model/serial/full-return checks to the final packet."""
import json
import sys
from pathlib import Path

files = Path(__file__).parent
namespace = {"__name__": "b181_final_trace_core", "__file__": __file__}
exec(compile((files / "b181_trace.py").read_text("utf-8"),
             str(files / "b181-final-trace-effective.py"), "exec"), namespace)
state = json.loads((files / "b181-final-state.json").read_bytes())
packet = Path(state["packet"])
namespace["STATE"], namespace["PACKET"] = state, packet
name = sys.argv[1]
stage = sys.argv[2] if len(sys.argv) > 2 else "final"
namespace["audit"](name, stage)
path = files / "b181-review-runs" / f"{name}-{stage}-trace.json"
trace = json.loads(path.read_bytes())
assert trace["snapshot"] == state["snapshot"]
full = {row["path"] for row in trace["reads"] if row.get("completeReturnedTextMatches")}
full.update(trace["completeByJoinedRanges"])
required = {p.name for p in packet.glob("confirm-*")}
assert len(required) == 8 and required <= full, sorted(required - full)
trace["confirmationFilesVerified"] = sorted(required)
trace["confirmationFilesWithoutExactFullReturn"] = []
path.write_text(json.dumps(trace, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"finalPayloadsVerified": len(required), "snapshot": state["snapshot"]}))
