"""Seal initial author evidence without declaring independent review acceptance."""
from pathlib import Path
import hashlib
import json

F, ROOT = Path(__file__).parent, Path.cwd()
SHA = "bb68643ca658ebbc8b895b06778a4246c76bdfed"
sha = lambda raw: hashlib.sha256(raw).hexdigest()
entries, raw_map, excluded = {}, {}, {}
destination = ROOT / "docs" / "n1-reviews" / "batch-210-closure"


def add(target, source, expected=None):
    assert source.resolve().is_relative_to(F.resolve())
    raw = source.read_bytes()
    digest = sha(raw)
    assert expected is None or digest == expected, str(source)
    row = {"source": source.relative_to(F).as_posix(), "sha256": digest, "bytes": len(raw)}
    assert target not in entries or entries[target] == row
    entries[target] = row
    return digest


for label, folder in (("common", "b210-packet-" + SHA[:12]),
                      ("mechanical", "b210-mechanical-" + SHA[:12])):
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
    publisher_image = name.startswith("b210-publisher-glyph/")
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
    (F / ("b210-mechanical-" + SHA[:12])).glob("proof-bindings-*.txt"))))
assert proof["snapshot"] == SHA
for name, expected in proof["inputs"].items():
    track(F.joinpath(*name.split("/")), expected)
folders = (
    "b210-context", "b210-context-supplement", "b210-research",
    "b210-prepared-v1", "b210-prepared-v2", "b210-source-completion-v1",
    "b210-draft-v1", "b210-draft-v2",
    "b210-native-kanji-v1", "b210-native-words-v1",
    "b210-native-type-draft-v1", "b210-native-type-draft-v2",
    "b210-gates-draft-v2", "b210-freeze-gates-v1",
    "b210-author-checks-v1", "b210-author-checks-v2",
    "b210-author-v2-preview", "b210-author-v2-render",
    "b205-native-source-preselection-v1",
    "b210-policy-evidence-v1",
)
for folder in folders:
    directory = F / folder
    assert directory.is_dir(), folder
    for path in sorted(p for p in directory.rglob("*") if p.is_file()):
        track(path)
for pattern in ("b210*.json", "b210*.txt", "b210*.py", "b210*.kt"):
    for path in sorted(F.glob(pattern)):
        assert path.name != "b210-initial-custody.json", "Initial custody already exists"
        track(path)
track(F / "b209-initial-custody-effective.py")
before = len(entries), len(raw_map), len(excluded)
try:
    track(F / "b210-review-freeze.json", "0" * 64)
except AssertionError:
    assert before == (len(entries), len(raw_map), len(excluded))
else:
    raise AssertionError("A deliberately wrong digest was accepted")
longest = max(len(str(destination.joinpath(*name.split("/")))) for name in entries)
assert longest < 260 and len(entries) == packet_files + len(raw_map)
result = {
    "snapshot": SHA, "contentVersion": "ae1dc7be3dcf87fb", "packetFiles": packet_files,
    "files": entries, "rawInputMap": raw_map, "excludedGeneratedOrPublisherPayloads": excluded,
    "payloadBytes": sum(r["bytes"] for r in entries.values()), "longestAbsolutePath": longest,
    "negativeControl": "A deliberately wrong expected digest was rejected before changing the plan.",
    "limits": "Initial author/source/packet custody only. The v1 draft, v2 filler correction, failed-attempt diagnostics and signed candidate are distinct. The five current native v2 runs do not silently replace their v1 predecessors. Policy evidence was captured after the first correctness review and is not part of the frozen blind packet. The 47 full-page/table captures and four contact sheets are not a claim of 51 independent pixel inspections. No repository copy, review acceptance or publication. Original review reports remain local and require later separate bindings and a short-quotation check before public archival. No private event transcript or complete proprietary publisher page is included.",
}
target = F / "b210-initial-custody.json"
assert not target.exists()
target.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"packetFiles": packet_files, "plannedFiles": len(entries),
                  "excludedPayloads": len(excluded), "payloadBytes": result["payloadBytes"],
                  "longestAbsolutePath": longest}))
