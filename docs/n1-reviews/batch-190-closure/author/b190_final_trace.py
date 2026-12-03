"""Verify exact final-stage scopes without relabelling the earlier full replay."""
from pathlib import Path

files = Path(__file__).parent
adapter = (files / "b179_trace.py").read_text("utf-8").rsplit("exec(compile(", 1)[0]
adapter = adapter.replace("B179", "B190").replace("b179", "b190")
exec(compile(adapter, str(files / "b190-final-trace-adapter.py"), "exec"))
source = source.replace("b190-panel-state.json", "b190-final-panel-state.json")
source = source.replace('assert stage == "final"', 'assert stage in ("final", "authorized")')
start = source.index('        required = {path.name for prefix in')
end = source.index('        out["confirmationFilesVerified"]', start)
source = source[:start] + (
    '        assert stage == "final"\n'
    '        required = set(STATE["requiredFinalFiles"][name])\n'
) + source[end:]
exec(compile(source, str(files / "b190-final-trace-effective.py"), "exec"))
