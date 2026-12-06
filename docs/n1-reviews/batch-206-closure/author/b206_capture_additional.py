"""Capture the bounded additional title-comparison set without changing content."""
from pathlib import Path
import gzip
import hashlib
import json
import subprocess
import xml.etree.ElementTree as ET

import yaml

F, ROOT = Path(__file__).parent, Path.cwd()
BASE = "12d2748770667f2a39a975d090d441b1b11e4733"
OUT = F / "b206-research" / "additional-label-context"
KANJI = list("享娯戯兄姉甘免容静寧泰平寂閑先展膨")
WORDS = ["すばらしい", "見事", "冷静"]


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def save(name, value):
    (OUT / name).write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n",
                            "utf-8", newline="\n")


assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == BASE
assert not subprocess.check_output(["git", "status", "--porcelain"])
assert not OUT.exists()
manifest = json.loads((ROOT / "manifest.json").read_bytes())
articles, queries, blocks = [], {}, []
for kind, names in (("kanji", KANJI), ("words", WORDS)):
    for word in names:
        name = f"{kind}/{word}.md"
        raw = subprocess.check_output(["git", "show", f"{BASE}:{name}"])
        text = raw.decode("utf-8-sig").replace("\r\n", "\n")
        digest = sha(text.encode())
        assert digest == manifest["files"][name], name
        meta = yaml.safe_load(text.split("---", 2)[1])
        articles.append({"article": name, "sha256": digest,
                         "gitBlobSha256": sha(raw), "metadata": meta})
        blocks.append(f"===== {name}; SHA256 {digest} =====\n{text}\n")
        if kind == "words":
            queries[word] = meta["reading"]

pin = F / "n1-inputs" / "JMdict_e.gz"
assert sha(pin.read_bytes()) == "b73d8e46647f8183fa92ebe419f016b278223fb4db2b7458edfffc2bb0a86417"
families, by_word, count = {}, {w: [] for w in queries}, 0


def capture(entry):
    global count
    count += 1
    eid = entry.findtext("ent_seq")
    written = {k.findtext("keb") for k in entry.findall("k_ele")}
    for word, reading in queries.items():
        for r in entry.findall("r_ele"):
            restrictions = {n.text for n in r.findall("re_restr")}
            if r.findtext("reb") == reading and (
                word == reading or (word in written and r.find("re_nokanji") is None
                                    and (not restrictions or word in restrictions))
            ):
                by_word[word].append(eid)
                families[eid] = ET.tostring(entry, encoding="utf-8")
                break


pending = None
with gzip.open(pin, "rb") as stream:
    for _, entry in ET.iterparse(stream, events=("end",)):
        if pending is not None:
            capture(pending)
            pending.clear()
            pending = None
        if entry.tag == "entry":
            pending = entry
    if pending is not None:
        capture(pending)
        pending.clear()
assert count == 219335 and all(by_word.values())
OUT.mkdir()
chunks, text = [], ""
for block in blocks:
    if text and len((text + block).encode()) > 14000:
        chunks.append(text)
        text = ""
    text += block
if text:
    chunks.append(text)
for i, text in enumerate(chunks, 1):
    (OUT / f"articles-{i:02}.txt").write_text(text, "utf-8", newline="\n")
family_text = ""
for eid, raw in sorted(families.items(), key=lambda p: int(p[0])):
    (OUT / f"{eid}.xml").write_bytes(raw)
    family_text += f"===== Complete comparison family {eid}; SHA256 {sha(raw)} =====\n{raw.decode()}\n"
(OUT / "families-01.txt").write_text(family_text, "utf-8", newline="\n")
save("inventory.json", {
    "baseCommit": BASE, "dictionaryGzipSha256": sha(pin.read_bytes()), "entriesScanned": count,
    "articles": articles, "candidateFamilyIds": by_word,
    "familyBindings": {eid: {"sha256": sha(raw), "bytes": len(raw)} for eid, raw in families.items()},
    "articleChunks": len(chunks), "scriptSha256": sha(Path(__file__).read_bytes()),
    "inspection": "Capture only. Complete reads and direct-pair rulings are recorded separately.",
    "serialization": "Expanded complete ElementTree entries with parsed tails, not original XML byte slices.",
})
assert not subprocess.check_output(["git", "status", "--porcelain"])
print(json.dumps({"articles": len(articles), "chunks": len(chunks),
                  "completeFamilies": len(families), "candidateFamilyIds": by_word},
                 ensure_ascii=False))
