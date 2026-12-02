"""Ask the original consistency reviewer to close two evidence-only findings."""
import json
import subprocess
import sys
from pathlib import Path

files = Path(__file__).parent
runs = files / "b185-review-runs"
for name in ("claude", "gpt", "grok"):
    trace = json.loads((runs / f"{name}-followup-trace.json").read_bytes())
    assert trace["maxConcurrentToolCalls"] == trace["maxToolRequestsPerResponse"] == 1
    assert not trace["confirmationFilesWithoutExactFullReturn"]
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == (
    runs / "binding-snapshot").read_text("ascii").strip()
source = (files / "b171_panel.py").read_text("utf-8").replace("b171", "b185")
before = '"--available-tools", "view", "web_fetch", "--allow-tool", "read", "--allow-tool", "web_fetch",'
assert source.count(before) == 1
source = source.replace(before, '"--available-tools", "view", "--allow-tool", "read",')
namespace = {"__file__": str(files / "b185-binding-launcher.py"), "__name__": "b185_binding"}
exec(compile(source, namespace["__file__"], "exec"), namespace)
namespace["review"]("gpt", "binding")
subprocess.run([sys.executable, "-B", "-X", "utf8", str(files / "b185_binding_trace.py"),
                "gpt", "binding"], check=True)
