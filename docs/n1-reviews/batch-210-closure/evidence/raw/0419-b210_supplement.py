"""Preserve additional B210 comparisons and complete newly cited pinned families."""
from pathlib import Path
import gzip
import hashlib
import json
import re
import subprocess
import xml.etree.ElementTree as ET

F, ROOT = Path(__file__).parent, Path.cwd()
BASE = "5bb77c76a45629d2f11dc3ac1ba9dcf2b7f90873"
OUT = F / "b210-context-supplement"
ARTICLES = [f"kanji/{c}.md" for c in "拙掃抹享郭熟悲排急"] + ["words/役に立つ.md"]
sha = lambda raw: hashlib.sha256(raw).hexdigest()


def save(name, value):
    (OUT / name).write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n",
                           "utf-8", newline="\n")


assert not OUT.exists()
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == BASE
research = json.loads((F / "b210-research" / "baseline.json").read_bytes())
context = json.loads((F / "b210-context" / "receipt.json").read_bytes())
prior = dict(research["familySha256"])
for eid, row in context["families"].items():
    assert eid not in prior or prior[eid] == row["sha256"]
    prior[eid] = row["sha256"]
pin = F / "n1-inputs" / "JMdict_e.gz"
assert sha(pin.read_bytes()) == research["dictionaryGzipSha256"] == context["dictionaryGzipSha256"]
drafts = [f"kanji/{c}.md" for c in "捷捺敦斐於"]
drafts += [f"words/{w}.md" for w in ("敏捷", "押捺", "斐然", "正義の名において", "惇厚", "速い", "押す")]
cited = set()
for name in drafts:
    text = ROOT.joinpath(*name.split("/")).read_text("utf-8")
    text = re.sub(r"https://[^\s)]+", "", text)
    cited.update(re.findall(r"(?<!\d)\d{7}(?!\d)", text))
captured, count = {}, 0


def capture(entry):
    global count
    count += 1
    eid = entry.findtext("ent_seq")
    if eid in cited:
        raw = ET.tostring(entry, encoding="utf-8")
        assert eid not in captured
        if eid in prior:
            assert sha(raw) == prior[eid], eid
        captured[eid] = raw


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
assert count == 219335 and cited == captured.keys()
new_ids = sorted(captured.keys() - prior.keys(), key=int)
OUT.mkdir()
articles, blocks = [], []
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
    "articles": articles, "draftCitations": sorted(cited, key=int),
    "families": {eid: {"sha256": sha(captured[eid]), "bytes": len(captured[eid])} for eid in new_ids},
    "previouslyCapturedCitedIds": sorted(cited & prior.keys(), key=int),
    "serialization": research["serialization"],
    "inspection": "All ten comparison articles were directly read in full before capture. The newly captured families require their own full read; capture is not inspection.",
    "boundary": "Only citations in the five new kanji and seven in-scope word articles are collected. URLs are removed first, so a publisher URL identifier cannot become a JMdict citation.",
})
save("inventory.json", {p.name: {"sha256": sha(p.read_bytes()), "bytes": p.stat().st_size,
                               "lines": len(p.read_text("utf-8").splitlines())}
                       for p in sorted(OUT.iterdir()) if p.is_file()})
print(json.dumps({"newFamilies": len(new_ids), "familyIds": new_ids,
                  "articles": len(articles)}, ensure_ascii=False))
