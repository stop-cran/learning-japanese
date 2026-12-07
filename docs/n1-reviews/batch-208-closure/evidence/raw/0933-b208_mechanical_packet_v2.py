"""Point the mechanical packet at the neutral common packet; keep preflight v1 intact."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b208_mechanical_packet.py").read_text("utf-8")
source = source.replace('"b208-mechanical-"', '"b208-mechanical-v2-"')
source = source.replace("b208-packet-{snapshot[:12]}", "b208-packet-v2-{snapshot[:12]}")
exec(compile(source, str(F / "b208-mechanical-v2-effective.py"), "exec"))
