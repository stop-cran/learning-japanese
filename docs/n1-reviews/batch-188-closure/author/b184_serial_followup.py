"""Reuse each original reviewer with read-only local evidence and a strict trace."""
import json
import subprocess
import sys
from pathlib import Path

files = Path(__file__).parent
name = sys.argv[1]
assert name in ("claude", "gpt", "grok")
runs = files / "b184-review-runs"
previous = {"gpt": "claude", "grok": "gpt"}.get(name)
if previous:
    trace = json.loads((runs / f"{previous}-followup-trace.json").read_bytes())
    assert trace["maxConcurrentToolCalls"] == trace["maxToolRequestsPerResponse"] == 1
    assert not trace["confirmationFilesWithoutExactFullReturn"]
source = (files / "b171_panel.py").read_text("utf-8").replace("b171", "b184")
before = '"--available-tools", "view", "web_fetch", "--allow-tool", "read", "--allow-tool", "web_fetch",'
assert source.count(before) == 1
source = source.replace(before, '"--available-tools", "view", "--allow-tool", "read",')
namespace = {"__file__": str(files / "b184-serial-launcher.py"), "__name__": "b184_serial"}
exec(compile(source, namespace["__file__"], "exec"), namespace)
namespace["review"](name, "followup")
subprocess.run([sys.executable, "-B", "-X", "utf8", str(files / "b184_trace.py"),
                name, "followup"], check=True)
