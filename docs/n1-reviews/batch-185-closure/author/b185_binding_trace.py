"""Verify exact returns for the narrow source/binding confirmation only."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b179_trace.py").read_text("utf-8")
source = source.replace("b179", "b185").replace("B179", "B185")
marker = 'exec(compile(source, str(files / "b185-trace-effective.py"), "exec"))'
assert source.count(marker) == 1
source = source.replace(marker, '''
old = """        required = {path.name for prefix in ("confirm-articles-", "confirm-diff-")
                    for path in PACKET.glob(prefix + "*.txt")}
        required.add("confirm-source-evidence.json")
        if name == "gpt":
            required.update(path.name for path in PACKET.glob("confirm-*"))"""
assert source.count(old) == 1
source = source.replace(old,
    '        required = set(json.loads((PACKET / "binding-inventory.json").read_bytes())["files"])')
''' + marker)
exec(compile(source, str(files / "b185-binding-trace-effective.py"), "exec"))
