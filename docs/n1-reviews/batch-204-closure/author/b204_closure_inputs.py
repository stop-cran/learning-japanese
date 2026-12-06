"""Plan byte-exact evidence retention, without accepting or publishing B204."""
import hashlib
import json
from pathlib import Path

F, ROOT = Path(__file__).parent, Path.cwd()
sha = lambda raw: hashlib.sha256(raw).hexdigest()
packets = [
    ("b204-packet-33545cd8713e", "initial-common"),
    ("b204-mechanical-33545cd8713e", "initial-mechanical"),
    ("b204-packet-0633ae36089d", "revised-common"),
    ("b204-confirmation-0633ae36089d", "confirmation"),
]
entries, excluded, raw_map = {}, {}, {}


def retain(source, target, expected=None):
    raw = source.read_bytes()
    digest = sha(raw)
    assert expected is None or digest == expected, source
    assert target not in entries
    entries[target] = {
        "source": source.relative_to(F).as_posix(), "sha256": digest, "bytes": len(raw),
    }


for directory, label in packets:
    folder = F / directory
    inventory = json.loads((folder / "inventory.json").read_bytes())
    for name, row in inventory.items():
        retain(folder / name, "evidence/" + label + "/" + name, row["sha256"])
    retain(folder / "inventory.json", "evidence/" + label + "/inventory.json")

packet_count = len(entries)
for directory in ("b204-mechanical-33545cd8713e", "b204-confirmation-0633ae36089d"):
    shards = sorted((F / directory).glob("proof-bindings-[0-9][0-9].txt"))
    assert shards
    proof = json.loads("".join(path.read_text("utf-8") for path in shards))
    for name, expected in proof["inputs"].items():
        source = F.joinpath(*name.split("/")).resolve()
        assert source.is_relative_to(F)
        raw = source.read_bytes()
        assert sha(raw) == expected, name
        if source.suffix in {".bin", ".jar"}:
            row = {
                "sha256": expected, "bytes": len(raw),
                "disposition": "Retain local binary only; archive its checksum, source, input-corpus binding and execution report, not this generated payload.",
            }
            assert name not in excluded or excluded[name] == row
            excluded[name] = row
            continue
        assert source.suffix in {".json", ".txt", ".py", ".kt", ".tsv", ".png", ".xml", ".md", ".log"} or source.name == "LICENSE", name
        if name not in raw_map:
            target = f"evidence/raw/{len(raw_map) + 1:03d}-{source.name}"
            retain(source, target, expected)
            raw_map[name] = {"archive": target, "sha256": expected}
        else:
            assert raw_map[name]["sha256"] == expected

destination = ROOT / "docs" / "n1-reviews" / "batch-204-closure"
longest = max(len(str(destination.joinpath(*name.split("/")))) for name in entries)
assert longest < 260, longest
record = {
    "snapshot": "0633ae36089d0a86b6a6ca195966d195c9daff58",
    "packetFiles": packet_count,
    "files": entries, "rawInputMap": raw_map, "excludedGeneratedBinaries": excluded,
    "payloadBytes": sum(row["bytes"] for row in entries.values()),
    "longestPlannedAbsolutePath": longest,
    "limits": "Preparation only: no acceptance, workspace write or publication. Both review stages and raw evidence retain exact bytes. Generated JARs and binary inputs remain local and are explicitly not part of the planned public archive.",
}
target = F / "b204-closure-input-plan.json"
assert not target.exists()
target.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({
    "plannedFiles": len(entries), "rawInputFiles": len(raw_map),
    "excludedGeneratedBinaries": len(excluded), "payloadBytes": record["payloadBytes"],
    "longestAbsolutePath": longest, "sha256": sha(target.read_bytes()),
}))
