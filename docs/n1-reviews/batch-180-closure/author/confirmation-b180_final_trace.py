"""Audit final confirmations against their own immutable bounded packet."""
import json
from pathlib import Path

files = Path(__file__).parent
adapter = (files / "b179_trace.py").read_text("utf-8").replace("B179", "B180").replace("b179", "b180")
exec(compile(adapter.rsplit("exec(compile(", 1)[0], str(files / "b180-final-trace-adapter.py"), "exec"))
old = 'PACKET = Path(STATE["packet"])'
assert source.count(old) == 1
source = source.replace(old, 'PACKET = Path(json.loads((FILES / "b180-final-state.json").read_bytes())["packet"])')
assert source.count('if name == "gpt":') == 1
source = source.replace('if name == "gpt":', 'if stage == "final":')
exec(compile(source, str(files / "b180-final-trace-effective.py"), "exec"))
