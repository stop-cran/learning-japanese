"""Capture complete comparison articles and pinned lexical families for B208."""
from pathlib import Path
import gzip
import hashlib
import json
import re
import subprocess
import sys
import xml.etree.ElementTree as ET

F, ROOT = Path(__file__).parent, Path.cwd()
BASE = "b92566a40be1f223926e4826bd22bdc2ac0b3c2a"
OUT = F / "b208-context"
KANJI = list(dict.fromkeys("位屋広報山文質己色包異共選庁店序引弦弧顔形彩林森杉渦村郷荘邸宏大巨壮拡寛博洪展膨泰鴻普幅敷頒男子児童坊若幼稚郎紳雄優俊英秀傑淑雅品精麗美和調整穏睦明"))
WORDS = [
    "広い", "広める", "宣伝", "広告", "発表", "公表", "告知", "通知",
    "報告", "報道", "情報", "周知", "渦", "模様", "紋", "図案",
    "響く", "共鳴", "バランス", "均衡", "平衡", "釣り合う", "教養",
    "上品", "優美", "品格", "美しい", "損",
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
    "南東": "なんとう", "東南": "とうなん", "北西": "ほくせい",
    "名主": "なぬし", "村長": "そんちょう", "反響": "はんきょう",
    "こだま": "こだま", "エコー": "エコー",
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
