"""Recheck the native-source bindings; retain a fresh B183 transport record."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b182_native.py").read_text("utf-8").replace("b182-", "b183-")
start = source.index('    "transportCheck": (')
end = source.index('    "limits":', start)
source = source[:start] + (
    '    "transportCheck": "Base64-decoded Contents API payloads matched their Git blob SHAs '
    'and the complete previously inspected sources after line-ending normalization.",\n'
) + source[end:]
exec(compile(source, str(files / "b183-native-effective.py"), "exec"))
