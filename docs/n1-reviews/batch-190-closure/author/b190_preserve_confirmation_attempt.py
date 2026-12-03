"""Preserve only the generated payloads from the failed confirmation preflight."""
import hashlib
import json
from pathlib import Path

files = Path(__file__).parent
state = json.loads((files / "b190-panel-state.json").read_bytes())
packet = Path(state["packet"])
out = files / "b190-confirmation-build-incomplete"
assert not out.exists()
out.mkdir()
payloads = sorted(path for path in packet.iterdir()
                  if path.is_file() and path.name.startswith("confirm-"))
assert payloads and not (packet / "confirmation-inventory.json").exists()
inventory = {}
for path in payloads:
    data = path.read_bytes()
    inventory[path.name] = {"bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()}
    path.rename(out / path.name)
effective = files / "b190-confirmation-effective.py"
(out / effective.name).write_bytes(effective.read_bytes())
record = {
    "candidate": "af2c3fe9dc57730b08cd7c3941ae2d50ce0c1c33",
    "failure": "Assumed26/52 at the exact base; proof actually has26/55, with26/52 retained.",
    "resolvedBaseWarnings": ["待: metadata entry ids", "退: Metadata line", "野: Metadata line"],
    "payloads": inventory,
    "reviewStarted": False,
}
(out / "inventory.json").write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8")
print(json.dumps({"preservedGeneratedPayloads": len(payloads), "reviewStarted": False}))
