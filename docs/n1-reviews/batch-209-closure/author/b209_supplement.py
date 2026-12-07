"""Capture the remaining exact B209 comparison entries without changing the pin."""
from pathlib import Path
import gzip
import hashlib
import json
import re
import subprocess
import xml.etree.ElementTree as ET

F, ROOT = Path(__file__).parent, Path.cwd()
BASE = "48921d4f1b586fd53e14c2e9c91a31f3487a2a3f"
OUT = F / "b209-context-supplement-v2"
ARTICLES = [f"words/{w}.md" for w in ("尊敬", "尊重", "敬意", "恭しい", "料理")]
ARTICLES += [f"kanji/{c}.md" for c in "省顧"]
QUERIES = {"尊敬": "そんけい", "尊重": "そんちょう", "敬意": "けいい",
           "恭しい": "うやうやしい", "料理": "りょうり", "主食": "しゅしょく"}
sha = lambda raw: hashlib.sha256(raw).hexdigest()


def save(name, value):
    (OUT / name).write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n",
                           "utf-8", newline="\n")


assert not OUT.exists()
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == BASE
research = json.loads((F / "b209-research" / "baseline.json").read_bytes())
context = json.loads((F / "b209-context" / "receipt.json").read_bytes())
prior = dict(research["familySha256"])
for eid, row in context["families"].items():
    assert eid not in prior or prior[eid] == row["sha256"]
    prior[eid] = row["sha256"]
pin = F / "n1-inputs" / "JMdict_e.gz"
assert sha(pin.read_bytes()) == research["dictionaryGzipSha256"] == context["dictionaryGzipSha256"]
drafts = [f"kanji/{c}.md" for c in "恕悌惇惟惣慧"]
drafts += [f"words/{w}.md" for w in ("忠恕", "悌", "惇厚", "思惟", "惣菜", "慧眼")]
cited = set()
for name in drafts:
    text = ROOT.joinpath(*name.split("/")).read_text("utf-8")
    text = re.sub(r"https://[^\s)]+", "", text)
    cited.update(re.findall(r"(?<!\d)\d{7}(?!\d)", text))
captured, query_ids, count = {}, {w: [] for w in QUERIES}, 0


def capture(entry):
    global count
    count += 1
    eid = entry.findtext("ent_seq")
    spellings = {n.text for n in entry.findall("k_ele/keb")} | {n.text for n in entry.findall("r_ele/reb")}
    readings = {n.text for n in entry.findall("r_ele/reb")}
    hits = [w for w, reading in QUERIES.items() if w in spellings and reading in readings]
    if eid in cited or hits:
        raw = ET.tostring(entry, encoding="utf-8")
        assert eid not in captured
        if eid in prior:
            assert sha(raw) == prior[eid], eid
        captured[eid] = raw
        for word in hits:
            query_ids[word].append(eid)


pending = None
with gzip.open(pin, "rb") as stream:
    for _, node in ET.iterparse(stream, events=("end",)):
        if pending is not None:
            capture(pending)
            pending.clear()
            pending = None
        if node.tag == "entry":
            pending = node
    if pending is not None:
        capture(pending)
assert count == 219335 and cited <= captured.keys() and all(query_ids.values())
new_ids = sorted(captured.keys() - prior.keys(), key=int)
OUT.mkdir()
articles = []
blocks = []
for name in ARTICLES:
    raw = subprocess.check_output(["git", "show", BASE + ":" + name])
    current = ROOT.joinpath(*name.split("/")).read_bytes().replace(b"\r\n", b"\n")
    assert current == raw.replace(b"\r\n", b"\n"), name
    text = current.decode()
    articles.append({"article": name, "baseGitSha256": sha(raw), "sha256": sha(current),
                     "lines": len(text.splitlines())})
    blocks.append(f"===== Complete baseline article {name}; SHA256 {sha(current)} =====\n{text}\n")
(OUT / "articles.txt").write_text("".join(blocks), "utf-8", newline="\n")
blocks = []
for eid in new_ids:
    raw = captured[eid]
    blocks.append(f"===== Complete pinned JMdict family {eid}; SHA256 {sha(raw)} =====\n{raw.decode()}\n")
(OUT / "families.txt").write_text("".join(blocks), "utf-8", newline="\n")
save("receipt.json", {
    "baseCommit": BASE, "dictionaryGzipSha256": sha(pin.read_bytes()), "entriesScanned": count,
    "articles": articles, "queries": query_ids, "draftCitations": sorted(cited, key=int),
    "families": {eid: {"sha256": sha(captured[eid]), "bytes": len(captured[eid])} for eid in new_ids},
    "previouslyCapturedCitedIds": sorted(cited & prior.keys(), key=int),
    "captureCorrection": "The first supplementary capture wrongly treated Kotobank URL id 2853891 as a JMdict citation. Its unrelated 近日公開 family remains in the original capture only. This replacement excludes URL text before collecting entry IDs; no learner citation or pinned source was altered.",
    "serialization": research["serialization"],
    "inspection": "These seven complete baseline articles were directly read by the author during B209. New source families are captured for complete follow-up reads; capture itself is not inspection.",
})
save("inventory.json", {p.name: {"sha256": sha(p.read_bytes()), "bytes": p.stat().st_size,
                               "lines": len(p.read_text("utf-8").splitlines())}
                       for p in sorted(OUT.iterdir()) if p.is_file()})
print(json.dumps({"newFamilies": len(new_ids), "familyIds": new_ids,
                  "queries": query_ids, "articles": len(articles)}, ensure_ascii=False))
