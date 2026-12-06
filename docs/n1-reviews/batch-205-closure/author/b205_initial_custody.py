"""Retain an initial-only custody plan while the frozen B205 reviews run."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b204_closure_inputs.py").read_text("utf-8")
start = source.index("packets = [")
end = source.index("\nentries, excluded, raw_map", start)
source = source[:start] + '''packets = [
    ("b205-packet-1319c8e35ea3", "initial-common"),
    ("b205-mechanical-1319c8e35ea3", "initial-mechanical"),
]''' + source[end:]
before = 'for directory in ("b204-mechanical-33545cd8713e", "b204-confirmation-0633ae36089d"):'
assert source.count(before) == 1
source = source.replace(before, 'for directory in ("b205-mechanical-1319c8e35ea3",):')
source = source.replace("B204", "B205").replace("b204", "b205").replace("batch-204", "batch-205")
source = source.replace("0633ae36089d0a86b6a6ca195966d195c9daff58", "1319c8e35ea327d6c9742c0a6ca7d9d3b1a875b1")
source = source.replace("b205-closure-input-plan.json", "b205-initial-custody.json")
source = source.replace(
    "Both review stages and raw evidence retain exact bytes.",
    "Initial packets and their raw evidence retain exact bytes; later corrections, reports and closure inputs require additive bindings."
)
exec(compile(source, str(F / "b205-initial-custody-effective.py"), "exec"))
assert packet_count == sum(
    p.is_file() for folder, _ in packets for p in (F / folder).iterdir()
)
assert len(entries) == packet_count + len(raw_map)
print("Exact initial packet-file count and raw-input accounting agree.")
