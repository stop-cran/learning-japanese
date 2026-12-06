"""Capture exact replacement identities and the bounded seasonal comparisons."""
from pathlib import Path
import gzip
import hashlib
import json
import subprocess
import xml.etree.ElementTree as ET

import yaml

F, ROOT = Path(__file__).parent, Path.cwd()
BASE = "12d2748770667f2a39a975d090d441b1b11e4733"
OUT = F / "b206-research" / "seasonal-context"
QUERIES = {"春": "はる", "一月": "いちがつ", "初春": "しょしゅん",
           "早春": "そうしゅん", "春先": "はるさき"}


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == BASE
assert not subprocess.check_output(["git", "status", "--porcelain"])
assert not OUT.exists()
manifest = json.loads((ROOT / "manifest.json").read_bytes())
articles, blocks, primary_hits, body_hits = [], [], [], []
for name in ("kanji/春.md", "kanji/鴻.md", "words/春.md", "words/一月.md"):
    raw = subprocess.check_output(["git", "show", f"{BASE}:{name}"])
    text = raw.decode("utf-8-sig").replace("\r\n", "\n")
    assert sha(text.encode()) == manifest["files"][name], name
    meta = yaml.safe_load(text.split("---", 2)[1])
    articles.append({"article": name, "sha256": sha(text.encode()),
                     "gitBlobSha256": sha(raw), "metadata": meta})
    blocks.append(f"===== {name}; SHA256 {sha(text.encode())} =====\n{text}\n")
word_count = 0
comparison_hits = {word: [] for word in QUERIES}
for name, digest in manifest["files"].items():
    if not name.startswith("words/") or not name.endswith(".md"):
        continue
    word_count += 1
    raw = ROOT.joinpath(*name.split("/")).read_bytes().replace(b"\r\n", b"\n")
    assert sha(raw) == digest, name
    text = raw.decode("utf-8-sig")
    meta = yaml.safe_load(text.split("---", 2)[1])
    if meta["word"] in ("孟春", "もうしゅん") or meta["reading"] == "もうしゅん":
        primary_hits.append({"article": name, "metadata": meta})
    if "孟春" in text:
        body_hits.append(name)
    if meta["word"] in QUERIES:
        comparison_hits[meta["word"]].append(name)
assert word_count == 5808 and not primary_hits
assert all(not comparison_hits[word] for word in ("初春", "早春", "春先"))
pin = F / "n1-inputs" / "JMdict_e.gz"
assert sha(pin.read_bytes()) == "b73d8e46647f8183fa92ebe419f016b278223fb4db2b7458edfffc2bb0a86417"
families, by_word, count = {}, {w: [] for w in QUERIES}, 0


def capture(entry):
    global count
    count += 1
    eid = entry.findtext("ent_seq")
    written = {k.findtext("keb") for k in entry.findall("k_ele")}
    for word, reading in QUERIES.items():
        for r in entry.findall("r_ele"):
            restrictions = {n.text for n in r.findall("re_restr")}
            if (r.findtext("reb") == reading and word in written
                    and r.find("re_nokanji") is None
                    and (not restrictions or word in restrictions)):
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
(OUT / "articles-01.txt").write_text("".join(blocks), "utf-8", newline="\n")
family_text = ""
for eid, raw in sorted(families.items(), key=lambda p: int(p[0])):
    (OUT / f"{eid}.xml").write_bytes(raw)
    family_text += f"===== Complete comparison family {eid}; SHA256 {sha(raw)} =====\n{raw.decode()}\n"
(OUT / "families-01.txt").write_text(family_text, "utf-8", newline="\n")
record = {
    "baseCommit": BASE, "dictionaryGzipSha256": sha(pin.read_bytes()), "entriesScanned": count,
    "articles": articles, "candidateFamilyIds": by_word,
    "familyBindings": {eid: {"sha256": sha(raw), "bytes": len(raw)} for eid, raw in families.items()},
    "articleChunks": 1, "scriptSha256": sha(Path(__file__).read_bytes()),
    "primaryWordsScanned": word_count, "replacementSurfacePrimaryHits": primary_hits,
    "replacementSurfaceBodyHits": body_hits, "comparisonExactPrimaryHits": comparison_hits,
    "inspection": "Capture only. Complete reads and direct-pair rulings are recorded separately.",
    "serialization": "Expanded complete ElementTree entries with parsed tails, not original XML byte slices.",
}
(OUT / "inventory.json").write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n",
                                    "utf-8", newline="\n")
print(json.dumps({"articles": len(articles), "completeFamilies": len(families),
                  "candidateFamilyIds": by_word, "replacementSurfacePrimaryHits": primary_hits,
                  "replacementSurfaceBodyHits": body_hits,
                  "comparisonExactPrimaryHits": comparison_hits}, ensure_ascii=False))
