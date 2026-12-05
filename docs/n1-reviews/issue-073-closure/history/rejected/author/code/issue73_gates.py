"""Use the existing CI gate runner, recording portable command labels."""
from pathlib import Path

f = Path(__file__).parent
source = (f / "issue72_gates.py").read_text("utf-8")
source = source.replace("issue72", "issue73").replace(
    "3beafeb0a4cec1329794c5465416943a75e44b9a", "997ddde7f05d2de8765e5b4a00e6e5f1abfb4ce2")
source = source.replace("command=command, exitCode=",
    'command=[("python.exe" if arg == sys.executable else arg) for arg in command], '
    'commandExecutableNormalized=True, exitCode=')
exec(compile(source, "Issue 73 CI gates", "exec"))
