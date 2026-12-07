"""Include the separate primary-family chunk in the confirmation extract."""
import hashlib
import json
from pathlib import Path

F = Path(__file__).parent
original = F / "b207_confirmation_packet.py"
source = original.read_text("utf-8")
packet = F / "b207-packet-832e38bf9731"
other = "".join(p.read_text("utf-8") for p in sorted(packet.glob("families-*.txt")))
primary = "".join(p.read_text("utf-8") for p in sorted(packet.glob("primary-*.txt")))
assert "<ent_seq>1839140</ent_seq>" not in other
assert "<ent_seq>1839140</ent_seq>" in primary
old = 'families = "".join(p.read_text("utf-8") for p in sorted(\n    (F / "b207-packet-832e38bf9731").glob("families-*.txt")))'
new = 'families = "".join(p.read_text("utf-8") for pattern in ("primary-*.txt", "families-*.txt")\n    for p in sorted((F / "b207-packet-832e38bf9731").glob(pattern)))'
assert source.count(old) == 1
source = source.replace(old, new).replace('selected = ["1217050"', 'assert len(entries) == 147\nselected = ["1217050"')
diagnostic = F / "b207-confirmation-packet-diagnostic.json"
assert not diagnostic.exists()
diagnostic.write_text(json.dumps({
    "original": original.name,
    "originalSha256": hashlib.sha256(original.read_bytes()).hexdigest(),
    "observedShellId": "4677", "originalExitCode": 1,
    "originalError": "KeyError: '1839140'",
    "cause": "families-* excludes the eight separately stored primary entries. The first extractor selected only the139 non-primary entries.",
    "rootEvidence": "b207_packet.py:48-52 explicitly partitions147 entries into eight primary and139 other entries.",
    "fix": "Read both chunk groups, retain the original failed generator, and assert147 unique entries before selecting the five complete families.",
    "outputBeforeFailure": "No confirmation directory created: the failing selection precedes OUT.mkdir.",
    "negativeControl": "The original non-primary group lacks1839140; the separate primary group contains it.",
}, indent=2) + "\n", "utf-8", newline="\n")
target = F / "b207-confirmation-packet-effective-v2.py"
assert not target.exists()
target.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(target), "exec"))
