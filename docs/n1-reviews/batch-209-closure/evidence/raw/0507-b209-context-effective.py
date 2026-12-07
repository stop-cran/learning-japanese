"""Capture complete comparison articles and pinned lexical families for B209."""
from pathlib import Path
import gzip
import hashlib
import json
import re
import subprocess
import sys
import xml.etree.ElementTree as ET

F, ROOT = Path(__file__).parent, Path.cwd()
BASE = "48921d4f1b586fd53e14c2e9c91a31f3487a2a3f"
OUT = F / "b209-context"
KANJI = list(dict.fromkeys("忠孝厚思菜眼心如怒奴弟兄敬恭尊順仁慈宥寛許赦容憐享淳醇敦篤誠懇衷允丹優穏温唯維隹考慮想念意総全皆物賢聡叡伶冴敏知悟快怖怠惨悔忙恨急娯"))
WORDS = [
    "おかず", "孝行", "忠実", "誠実", "親切", "優しい", "正直", "仁",
    "衷心", "亮察", "敬う", "素直", "穏やか", "思考", "思索", "考慮",
    "考え", "検討", "思想", "発想", "反省", "叡知", "知識", "知能",
    "鋭い", "賢い", "利口", "全て", "全部", "皆", "みんな", "許す",
]
sys.path.insert(0, str(ROOT / "tools"))
from audit_n1_batch import metadata_and_hint


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def record(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n",
                    "utf-8", newline="\n")


def chunks(prefix, blocks):
    number, content = 1, ""
    for block in blocks:
        if content and len((content + block).encode()) > 14500:
            (OUT / f"{prefix}-{number:02}.txt").write_text(content, "utf-8", newline="\n")
            number, content = number + 1, ""
        content += block
    if content:
        (OUT / f"{prefix}-{number:02}.txt").write_text(content, "utf-8", newline="\n")
    return number


assert git("rev-parse", "HEAD").decode().strip() == BASE
assert git("rev-parse", "origin/main").decode().strip() == BASE
assert not git("status", "--porcelain").strip()
assert not OUT.exists()
manifest = json.loads(git("show", BASE + ":manifest.json"))
raw_pin = (F / "n1-inputs" / "JMdict_e.gz").read_bytes()
assert sha(raw_pin) == "b73d8e46647f8183fa92ebe419f016b278223fb4db2b7458edfffc2bb0a86417"
articles, queries, missing = [], {}, []
for folder, names in (("kanji", KANJI), ("words", WORDS)):
    for word in names:
        name = f"{folder}/{word}.md"
        if name not in manifest["files"]:
            missing.append(name)
            continue
        raw = git("show", BASE + ":" + name)
        normalized = raw.replace(b"\r\n", b"\n")
        assert sha(normalized) == manifest["files"][name]
        meta, _ = metadata_and_hint(normalized.decode())
        articles.append({"article": name, "sha256": sha(normalized),
                         "baseGitSha256": sha(raw), "metadata": meta,
                         "text": normalized.decode()})
        if folder == "words":
            queries[word] = meta["reading"]


extra_queries = {
    "思考": "しこう", "思索": "しさく", "洞察": "どうさつ",
    "洞察力": "どうさつりょく", "聡い": "さとい", "副食": "ふくしょく",
    "寛容": "かんよう", "容赦": "ようしゃ", "赦す": "ゆるす",
}
for word, reading in extra_queries.items():
    assert word not in queries or queries[word] == reading
    queries[word] = reading
families, query_ids, scanned = {}, {word: [] for word in queries}, 0


def capture(entry):
    global scanned
    scanned += 1
    written = {e.text for e in entry.findall("k_ele/keb")}
    for word, reading in queries.items():
        if word != reading and word not in written:
            continue
        for row in entry.findall("r_ele"):
            restrictions = {e.text for e in row.findall("re_restr")}
            if row.findtext("reb") == reading and (
                word == reading or
                (row.find("re_nokanji") is None and (not restrictions or word in restrictions))
            ):
                eid = entry.findtext("ent_seq")
                query_ids[word].append(eid)
                families[eid] = ET.tostring(entry, encoding="utf-8")
                break


pending = None
with gzip.open(F / "n1-inputs" / "JMdict_e.gz", "rb") as stream:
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
assert scanned == 219335 and all(query_ids.values()), query_ids

OUT.mkdir()
article_chunks = chunks("articles", [
    f"===== {a['article']}; normalized SHA256 {a['sha256']} =====\n{a['text']}\n"
    for a in articles
])
family_chunks = chunks("families", [
    f"===== Complete pinned JMdict family {eid}; SHA256 {sha(raw)} =====\n{raw.decode()}\n"
    for eid, raw in sorted(families.items(), key=lambda item: int(item[0]))
])
for eid, raw in families.items():
    (OUT / f"{eid}.xml").write_bytes(raw)
record(OUT / "receipt.json", {
    "baseCommit": BASE, "dictionaryGzipSha256": sha(raw_pin), "entriesScanned": scanned,
    "articles": [{k: v for k, v in a.items() if k != "text"} for a in articles],
    "families": {eid: {"sha256": sha(raw), "bytes": len(raw)} for eid, raw in families.items()},
    "queryIds": query_ids, "extraReferenceQueries": extra_queries, "missingArticles": missing,
    "articleChunks": article_chunks, "familyChunks": family_chunks,
    "status": "Captured for author inspection; capture is not proof of a completed read.",
})
record(OUT / "inventory.json", {
    p.name: {"sha256": sha(p.read_bytes()), "bytes": p.stat().st_size,
             "lines": len(p.read_text("utf-8").splitlines())}
    for p in sorted(OUT.iterdir()) if p.is_file()
})
print(json.dumps({"articles": len(articles), "families": len(families),
                  "articleChunks": article_chunks, "familyChunks": family_chunks,
                  "missing": missing}, ensure_ascii=False))
