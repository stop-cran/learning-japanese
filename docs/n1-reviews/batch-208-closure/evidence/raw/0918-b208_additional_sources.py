"""Capture bounded evidence for the B208 native-reading selection correction."""
from pathlib import Path
import gzip
import hashlib
import json
import subprocess
import xml.etree.ElementTree as ET

F, ROOT = Path(__file__).parent, Path.cwd()
BASE = "b92566a40be1f223926e4826bd22bdc2ac0b3c2a"
OUT = F / "b208-additional-sources"
QUERIES = ["公報", "俊彦", "彦星", "彦", "俊足", "優秀", "偉大", "才能", "能", "才媛"]
ARTICLES = ["kanji/俊.md", *[f"words/{w}.md" for w in QUERIES[4:]]]
dictionary = F / "n1-inputs" / "JMdict_e.gz"
sha = lambda raw: hashlib.sha256(raw).hexdigest()


def save(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n",
                    "utf-8", newline="\n")


assert not OUT.exists()
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == BASE
assert sha(dictionary.read_bytes()) == "b73d8e46647f8183fa92ebe419f016b278223fb4db2b7458edfffc2bb0a86417"
manifest = json.loads(subprocess.check_output(["git", "show", BASE + ":manifest.json"]))
families, queries, count = {}, {w: [] for w in QUERIES}, 0
with gzip.open(dictionary, "rb") as stream:
    for _, entry in ET.iterparse(stream, events=("end",)):
        if entry.tag != "entry":
            continue
        count += 1
        words = {n.text for n in entry.findall("k_ele/keb")}
        matching = words.intersection(queries)
        if matching:
            eid = entry.findtext("ent_seq")
            families[eid] = ET.tostring(entry, encoding="utf-8")
            for word in matching:
                queries[word].append(eid)
        entry.clear()
assert count == 219335 and all(queries.values())
OUT.mkdir()
pack, chunks = "", []
for eid, raw in sorted(families.items()):
    item = f"===== Complete pinned JMdict family {eid}; SHA256 {sha(raw)} =====\n" + raw.decode() + "\n"
    if pack and len((pack + item).encode()) > 14500:
        chunks.append(pack)
        pack = ""
    pack += item
if pack:
    chunks.append(pack)
for index, chunk in enumerate(chunks, 1):
    (OUT / f"families-{index:02d}.txt").write_text(chunk, "utf-8", newline="\n")
articles, text = {}, ""
for name in ARTICLES:
    raw = subprocess.check_output(["git", "show", BASE + ":" + name]).replace(b"\r\n", b"\n")
    assert sha(raw) == manifest["files"][name]
    articles[name] = sha(raw)
    target = OUT.joinpath(*name.split("/"))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(raw)
    text += f"===== {name}; normalized SHA256 {sha(raw)} =====\n" + raw.decode() + "\n"
(OUT / "articles.txt").write_text(text, "utf-8", newline="\n")
save(OUT / "receipt.json", {
    "baseCommit": BASE, "capturedArticlesFrom": "committed accepted baseline, not the dirty draft",
    "dictionaryPin": "continuation-20261201", "gzipSha256": sha(dictionary.read_bytes()),
    "entriesScanned": count, "queries": queries, "familySha256": {
        eid: sha(raw) for eid, raw in sorted(families.items())},
    "articleSha256": articles, "serialization": "Complete expanded ElementTree entries with tails, not original XML slices.",
    "status": "Captured source evidence; capture alone is not reading or independent review.",
})
save(OUT / "inventory.json", {
    p.relative_to(OUT).as_posix(): {"sha256": sha(p.read_bytes()),
                                  "bytes": p.stat().st_size,
                                  "lines": len(p.read_text("utf-8").splitlines())}
    for p in sorted(OUT.rglob("*")) if p.is_file()
})
print(json.dumps({"articles": len(articles), "families": len(families),
                  "familyChunks": len(chunks), "queryIds": queries}, ensure_ascii=False))
