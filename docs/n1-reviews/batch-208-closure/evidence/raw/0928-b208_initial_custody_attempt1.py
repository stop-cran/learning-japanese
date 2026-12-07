"""Seal initial author evidence without declaring independent review acceptance."""
from pathlib import Path
import hashlib
import json

F, ROOT = Path(__file__).parent, Path.cwd()
SHA = "fa197b9370bb546a22e550997e9005304c63e038"
sha = lambda raw: hashlib.sha256(raw).hexdigest()
entries, raw_map, excluded = {}, {}, {}
destination = ROOT / "docs" / "n1-reviews" / "batch-208-closure"


def add(target, source, expected=None):
    assert source.resolve().is_relative_to(F.resolve())
    raw = source.read_bytes()
    digest = sha(raw)
    assert expected is None or digest == expected, str(source)
    row = {"source": source.relative_to(F).as_posix(), "sha256": digest, "bytes": len(raw)}
    assert target not in entries or entries[target] == row
    entries[target] = row
    return digest


for label, folder in (("common", "b208-packet-v2-" + SHA[:12]),
                      ("mechanical", "b208-mechanical-v2-" + SHA[:12])):
    directory = F / folder
    inventory = json.loads((directory / "inventory.json").read_bytes())
    for name, row in inventory.items():
        assert (directory / name).stat().st_size == row["bytes"]
        add(f"evidence/{label}/{name}", directory / name, row["sha256"])
    add(f"evidence/{label}/inventory.json", directory / "inventory.json")
packet_files = len(entries)


def track(source, expected=None):
    name = source.relative_to(F).as_posix()
    raw = source.read_bytes()
    digest = sha(raw)
    assert expected is None or digest == expected, name
    generated = source.suffix in {".bin", ".jar", ".zip", ".class"} or source.name.endswith("-input.tsv")
    publisher_image = name.startswith("b208-publisher-glyph/")
    if generated or publisher_image:
        excluded[name] = {
            "sha256": digest, "bytes": len(raw),
            "disposition": (
                "Publisher glyph image stays local; preserve provenance/hash, not the image."
                if publisher_image else
                "Generated serialization/compiler payload; retain its checksum, generator and source bindings."
            ),
        }
        return
    if name in raw_map:
        assert raw_map[name]["sha256"] == digest
        return
    assert source.suffix in {".json", ".txt", ".py", ".kt", ".tsv", ".xml", ".md",
                             ".log", ".html", ".png", ".svg"} or source.name == "LICENSE", name
    target = f"evidence/raw/{len(raw_map) + 1:04d}-{source.name}"
    add(target, source, digest)
    raw_map[name] = {"archive": target, "sha256": digest}


proof = json.loads("".join(p.read_text("utf-8") for p in sorted(
    (F / ("b208-mechanical-v2-" + SHA[:12])).glob("proof-bindings-*.txt"))))
assert proof["snapshot"] == SHA
for name, expected in proof["inputs"].items():
    track(F.joinpath(*name.split("/")), expected)
folders = (
    "b208-context", "b208-context-supplement", "b208-additional-sources",
    "b208-research", "b208-prepared-v1", "b208-publisher-glyph",
    "b208-draft-v1", "b208-draft-v2", "b208-draft-v3", "b208-draft-v4",
    "b208-native-kanji-v2", "b208-native-words-v1", "b208-native-words-v2",
    "b208-native-type-v2", "b208-native-type-v3", "b208-native-type-v4",
    "b208-gates-author-v3", "b208-freeze-gates-v1",
    "b208-author-final-checks-v1", "b208-author-final-checks-v2",
    "b208-author-v3-preview", "b208-author-v3-render",
    "b208-author-v4-preview", "b208-author-v4-render",
    "b208-packet-fa197b9370bb", "b208-mechanical-fa197b9370bb",
    "b205-native-source-preselection-v1",
)
for folder in folders:
    directory = F / folder
    assert directory.is_dir(), folder
    for path in sorted(p for p in directory.rglob("*") if p.is_file()):
        track(path)
for pattern in ("b208*.json", "b208*.txt", "b208*.py", "b208*.kt"):
    for path in sorted(F.glob(pattern)):
        assert path.name != "b208-initial-custody.json", "Initial custody already exists"
        track(path)
before = len(entries), len(raw_map), len(excluded)
try:
    track(F / "b208-baseline.json", "0" * 64)
except AssertionError:
    assert before == (len(entries), len(raw_map), len(excluded))
else:
    raise AssertionError("A deliberately wrong digest was accepted")
longest = max(len(str(destination.joinpath(*name.split("/")))) for name in entries)
assert longest < 260 and len(entries) == packet_files + len(raw_map)
result = {
    "snapshot": SHA, "contentVersion": "8d4d521d814c8152", "packetFiles": packet_files,
    "files": entries, "rawInputMap": raw_map, "excludedGeneratedOrPublisherPayloads": excluded,
    "payloadBytes": sum(r["bytes"] for r in entries.values()), "longestAbsolutePath": longest,
    "negativeControl": "A deliberately wrong expected digest was rejected before changing the plan.",
    "limits": "Initial source, author, failed-attempt and packet custody only. Original undispatched preflight packets are preserved, distinct from v2 packets actually sent for review. No repository copy, review acceptance or publication. Later review reports/corrections need additional bindings. No private event transcript or complete proprietary publisher page is included.",
}
target = F / "b208-initial-custody.json"
assert not target.exists()
target.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"packetFiles": packet_files, "plannedFiles": len(entries),
                  "excludedPayloads": len(excluded), "payloadBytes": result["payloadBytes"],
                  "longestAbsolutePath": longest}))
