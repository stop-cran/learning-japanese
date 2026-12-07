"""Seal initial author evidence without declaring independent review acceptance."""
from pathlib import Path
import hashlib
import json

F, ROOT = Path(__file__).parent, Path.cwd()
SHA = "b844f9b66ce9a01855f5dd07a466ca3d22f22e1e"
sha = lambda raw: hashlib.sha256(raw).hexdigest()
entries, raw_map, excluded = {}, {}, {}
destination = ROOT / "docs" / "n1-reviews" / "batch-209-closure"


def add(target, source, expected=None):
    assert source.resolve().is_relative_to(F.resolve())
    raw = source.read_bytes()
    digest = sha(raw)
    assert expected is None or digest == expected, str(source)
    row = {"source": source.relative_to(F).as_posix(), "sha256": digest, "bytes": len(raw)}
    assert target not in entries or entries[target] == row
    entries[target] = row
    return digest


for label, folder in (("common", "b209-packet-" + SHA[:12]),
                      ("mechanical", "b209-mechanical-" + SHA[:12])):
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
    publisher_image = name.startswith("b209-publisher-glyph/")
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
                             ".diff", ".log", ".html", ".png", ".svg"} or source.name == "LICENSE", name
    target = f"evidence/raw/{len(raw_map) + 1:04d}-{source.name}"
    add(target, source, digest)
    raw_map[name] = {"archive": target, "sha256": digest}


proof = json.loads("".join(p.read_text("utf-8") for p in sorted(
    (F / ("b209-mechanical-" + SHA[:12])).glob("proof-bindings-*.txt"))))
assert proof["snapshot"] == SHA
for name, expected in proof["inputs"].items():
    track(F.joinpath(*name.split("/")), expected)
folders = (
    "b209-context", "b209-context-supplement", "b209-context-supplement-v2",
    "b209-research", "b209-prepared-v1", "b209-publisher-glyph",
    "b209-draft-v1", "b209-draft-v2", "b209-draft-v3", "b209-pre-deferral",
    "b209-native-kanji", "b209-native-kanji-v3", "b209-native-words", "b209-native-words-v3",
    "b209-native-type-draft-v1", "b209-native-type-draft-v2", "b209-native-type-five-v3",
    "b209-reverse-tei-native-v1", "b209-gates-author-v2", "b209-gates-author-v3",
    "b209-freeze-gates-v1", "b209-author-checks-v1", "b209-author-checks-v2", "b209-author-checks-v3",
    "b209-author-v2-preview", "b209-author-v2-render", "b205-native-source-preselection-v1",
)
for folder in folders:
    directory = F / folder
    assert directory.is_dir(), folder
    for path in sorted(p for p in directory.rglob("*") if p.is_file()):
        track(path)
for pattern in ("b209*.json", "b209*.txt", "b209*.py", "b209*.kt"):
    for path in sorted(F.glob(pattern)):
        assert path.name != "b209-initial-custody.json", "Initial custody already exists"
        track(path)
before = len(entries), len(raw_map), len(excluded)
try:
    track(F / "b209-live-base-confirmation-v3.json", "0" * 64)
except AssertionError:
    assert before == (len(entries), len(raw_map), len(excluded))
else:
    raise AssertionError("A deliberately wrong digest was accepted")
longest = max(len(str(destination.joinpath(*name.split("/")))) for name in entries)
assert longest < 260 and len(entries) == packet_files + len(raw_map)
result = {
    "snapshot": SHA, "contentVersion": "a2108c4cfdb10a72", "packetFiles": packet_files,
    "files": entries, "rawInputMap": raw_map, "excludedGeneratedOrPublisherPayloads": excluded,
    "payloadBytes": sum(r["bytes"] for r in entries.values()), "longestAbsolutePath": longest,
    "negativeControl": "A deliberately wrong expected digest was rejected before changing the plan.",
    "limits": "Initial source, author, failed-attempt and packet custody only. Six-member drafts, the source-capture correction, withdrawn 悌 proof and five-member candidate are distinct. The retired unexecuted completion script is not a completed scoring run. No repository copy, review acceptance or publication. Later review reports/corrections need additional bindings. No private event transcript or complete proprietary publisher page is included.",
}
target = F / "b209-initial-custody.json"
assert not target.exists()
target.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"packetFiles": packet_files, "plannedFiles": len(entries),
                  "excludedPayloads": len(excluded), "payloadBytes": result["payloadBytes"],
                  "longestAbsolutePath": longest}))
