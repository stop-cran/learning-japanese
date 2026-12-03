"""Resume the original B190 reviewers serially on their exact final scopes."""
import json
import subprocess
import sys
from pathlib import Path

files = Path(__file__).parent
name = sys.argv[1]
assert name in ("claude", "gpt", "grok")
runs = files / "b190-review-runs"
previous = {"gpt": "claude", "grok": "gpt"}.get(name)
if previous:
    trace = json.loads((runs / f"{previous}-final-trace.json").read_bytes())
    assert trace["maxConcurrentToolCalls"] == trace["maxToolRequestsPerResponse"] == 1
    assert not trace["confirmationFilesWithoutExactFullReturn"]
source = (files / "b171_panel.py").read_text("utf-8").replace("b171", "b190")
source = source.replace("b190-panel-state.json", "b190-final-panel-state.json")
before = '"--available-tools", "view", "web_fetch", "--allow-tool", "read", "--allow-tool", "web_fetch",'
assert source.count(before) == 1
source = source.replace(before, '"--available-tools", "view", "--allow-tool", "read",')
namespace = {"__file__": str(files / "b190-final-launcher.py"), "__name__": "b190_final"}
exec(compile(source, namespace["__file__"], "exec"), namespace)
namespace["review"](name, "final")
subprocess.run([sys.executable, "-B", "-X", "utf8", str(files / "b190_final_trace.py"),
                name, "final"], check=True)
