"""Verify B177's actual model identities, returned text and serial tool calls."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b171_trace.py").read_text("utf-8")
source = source.replace("b171-panel-state.json", "b177-panel-state.json").replace("b171-review-runs", "b177-review-runs")
source = source.replace(
    'assert max_active <= 1, "Parallel reviewer tool calls: disclose and resolve"',
    'assert max_active <= 1 and out["maxToolRequestsPerResponse"] <= 1, '
    '"Parallel or batched reviewer tool calls: disclose and resolve"',
)
exec(compile(source, str(files / "b177-trace-effective.py"), "exec"))
