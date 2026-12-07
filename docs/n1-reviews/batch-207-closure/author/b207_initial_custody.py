"""Plan immutable initial B207 evidence custody without declaring acceptance."""
import hashlib
import json
from pathlib import Path

F, ROOT = Path(__file__).parent, Path.cwd()
SHA = "832e38bf973109d7bbac23b803214bafc272ffe8"
sha = lambda raw: hashlib.sha256(raw).hexdigest()
entries, raw_map, excluded = {}, {}, {}
destination = ROOT / "docs" / "n1-reviews" / "batch-207-closure"


def add(target, source, expected=None):
    assert source.resolve().is_relative_to(F.resolve())
    raw = source.read_bytes()
    digest = sha(raw)
    assert expected is None or digest == expected, str(source)
    row = {"source": source.relative_to(F).as_posix(), "sha256": digest, "bytes": len(raw)}
    assert target not in entries or entries[target] == row
    entries[target] = row
    return digest


for label, folder in (("common", "b207-packet-" + SHA[:12]),
                      ("mechanical", "b207-mechanical-" + SHA[:12])):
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
    publisher_image = name.startswith("b207-research/visual-inputs/")
    if generated or publisher_image:
        excluded[name] = {
            "sha256": digest, "bytes": len(raw),
            "disposition": (
                "Publisher illustration retained locally; provenance and hash only, not republication."
                if publisher_image else
                "Generated serialization/compiler payload. Preserve checksum, generator and source bindings, not duplicated corpus bytes."
            ),
        }
        return
    if name in raw_map:
        assert raw_map[name]["sha256"] == digest
        return
    assert source.suffix in {".json", ".txt", ".py", ".kt", ".tsv", ".xml", ".md", ".log", ".html", ".png", ".svg"} or source.name == "LICENSE", name
    target = f"evidence/raw/{len(raw_map) + 1:04d}-{source.name}"
    add(target, source, digest)
    raw_map[name] = {"archive": target, "sha256": digest}


proof = json.loads("".join(p.read_text("utf-8") for p in sorted(
    (F / ("b207-mechanical-" + SHA[:12])).glob("proof-bindings-*.txt"))))
assert proof["snapshot"] == SHA
for name, expected in proof["inputs"].items():
    track(F.joinpath(*name.split("/")), expected)
for folder in (
    "b207-context", "b207-research", "b207-prepared-v1",
    "b207-draft-v1", "b207-draft-v2", "b207-draft-v3", "b207-draft-v4",
    "b207-native-kanji", "b207-native-kanji-v2",
    "b207-native-words", "b207-native-words-v2", "b207-native-words-v3",
    "b207-native-type", "b207-native-type-v2", "b207-gates-author-v3",
    "b207-freeze-gates-v1", "b207-document-scores", "b207-format-trials",
    "b207-final-author-binding", "b207-author-v3-preview", "b207-author-v3-render",
    "b207-author-final-preview", "b207-author-final-render",
    "b205-native-source-preselection-v1",
):
    directory = F / folder
    assert directory.is_dir(), folder
    for path in sorted(p for p in directory.rglob("*") if p.is_file()):
        track(path)
for name in (
    "b207-baseline.json", "b207-final-author-validate.txt", "b207-final-render-bindings.json",
    "b207-author-diagnostic-reconciliation.json", "b207-author-v4-reverse-kanji.json",
    "b207-manifest-832e38bf9731.json", "b207-panel-state.json", "b207-reverse-word-screen.json",
    "b207-review-freeze.json", "b207-staged-verification.json", "b207-unit-tests.txt",
    "b207-word-cases.json", "b207-word-cases-v2.json",
):
    track(F / name)
for pattern in ("b207*.py", "b207*.kt"):
    for path in sorted(F.glob(pattern)):
        track(path)
before = len(entries), len(raw_map), len(excluded)
try:
    track(F / "b207-baseline.json", "0" * 64)
except AssertionError:
    assert before == (len(entries), len(raw_map), len(excluded))
else:
    raise AssertionError("Corrupt expected digest was accepted.")
longest = max(len(str(destination.joinpath(*name.split("/")))) for name in entries)
assert longest < 260 and len(entries) == packet_files + len(raw_map)
result = {
    "snapshot": SHA, "contentVersion": "494c5621c64b6a0a", "packetFiles": packet_files,
    "files": entries, "rawInputMap": raw_map, "excludedGeneratedOrPublisherPayloads": excluded,
    "payloadBytes": sum(r["bytes"] for r in entries.values()), "longestAbsolutePath": longest,
    "negativeControl": "A deliberately wrong source digest failed before modifying the plan.",
    "limits": "Initial source, author, failed-attempt and packet custody only. No copy to the repository, review acceptance or publication. Later corrections/reports require additional bindings. Full private events and proprietary publisher pages are not archived.",
}
target = F / "b207-initial-custody.json"
assert not target.exists()
target.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"packetFiles": packet_files, "plannedFiles": len(entries),
                  "excludedPayloads": len(excluded), "payloadBytes": result["payloadBytes"],
                  "longestAbsolutePath": longest}))
