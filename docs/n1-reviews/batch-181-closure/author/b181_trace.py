"""Verify B181 models, serial calls and complete returned packet text."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b179_trace.py").read_text("utf-8")
source = source.replace("B179", "B181").replace("b179", "b181")
final_call = 'exec(compile(source, str(files / "b181-trace-effective.py"), "exec"))'
assert source.count(final_call) == 1
source = source.replace(final_call, '''
marker = '        required.add("confirm-source-evidence.json")'
assert source.count(marker) == 1
source = source.replace(marker, marker + """
        required.update(path.name for prefix in ("confirm-comparison-", "confirm-families-")
                        for path in PACKET.glob(prefix + "*.txt"))
        if name == "claude":
            required.update(path.name for path in PACKET.glob("serial-shared-*.txt"))
""")
''' + final_call)
exec(compile(source, str(files / "b181-trace-adapter.py"), "exec"))
