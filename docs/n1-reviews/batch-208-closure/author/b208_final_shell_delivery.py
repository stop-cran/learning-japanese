"""Audit exact successful shell returns without inventing direct-view coverage."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b207_shell_delivery.py").read_text("utf-8")
source = source.replace('packet = F / "b207-packet-832e38bf9731"',
                        'packet = F / "b208-confirmation-905d3f665706"')
marker = 'inventory = json.loads((packet / "inventory.json").read_bytes())'
assert source.count(marker) == 1
source = source.replace(marker, marker + '''
inventory_raw = (packet / "inventory.json").read_bytes()
inventory["inventory.json"] = {"sha256": sha(inventory_raw),
                              "lines": len(inventory_raw.decode("utf-8").splitlines())}
''')
source = source.replace(
    'expected = ("snapshot.txt", "common-01.txt", "common-02.txt", "reused-01.txt")',
    'expected = tuple(receipt["commonMissing"])')
exec(compile(source, str(F / "b208-final-shell-delivery-effective.py"), "exec"))
