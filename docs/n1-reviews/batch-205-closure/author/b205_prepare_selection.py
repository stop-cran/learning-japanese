"""Verify proposed B205 identities and capture private inputs for early native tests."""
from pathlib import Path
import gzip
import hashlib
import json
import re
import subprocess
import sys
import xml.etree.ElementTree as ET

import yaml

F, ROOT = Path(__file__).parent, Path.cwd()
RESEARCH = F / "b205-research"
OUT = F / "b205-preselection"
BASE = "03ab49d3433cd84540495b3de317877f33a68f0f"
MEMBERS = list("叶哉啄喬嘉圭")
COMPARISONS = [
    "実現", "成功", "収める", "喜び", "喜ぶ", "満悦", "愉快", "うれしい",
    "幸福", "幸せ", "大木", "木", "受ける", "受け取る", "承る", "納得",
    "納める", "承知", "応ずる", "角", "尖る", "頑固", "端", "縁", "鋭い",
]
sys.path.insert(0, str(ROOT / "tools"))
from audit_n1_batch import teachable_lexical_pair
from audit_n1_pilot import offered_keys


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def blob(name):
    return subprocess.check_output(["git", "show", f"{BASE}:{name}"], cwd=ROOT)


def record(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n",
                    "utf-8", newline="\n")


def metadata(raw):
    return yaml.safe_load(raw.decode("utf-8-sig").split("---", 2)[1])


def chunks(folder, prefix, blocks):
    texts, text = [], ""
    for block in blocks:
        if text and len((text + block).encode()) > 14000:
            texts.append(text)
            text = ""
        text += block
    if text:
        texts.append(text)
    for number, text in enumerate(texts, 1):
        (folder / f"{prefix}-{number:02}.txt").write_text(text, "utf-8", newline="\n")
    return len(texts)


assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == BASE
assert not subprocess.check_output(["git", "status", "--porcelain"])
assert not OUT.exists(), "Keep prior preparation immutable"
selection = json.loads((RESEARCH / "author-selection.json").read_bytes())
baseline = json.loads((RESEARCH / "baseline.json").read_bytes())
assert selection["baseCommit"] == selection["selectionBase"] == baseline["baseCommit"] == BASE
assert selection["members"] == MEMBERS
frozen = {row["kanji"]: row for row in json.loads((RESEARCH / "frozen-rows.json").read_bytes())}
manifest = json.loads(blob("manifest.json"))
families = {}
for path in sorted(RESEARCH.glob("families-*.txt")):
    for block in re.split(r"^===== Complete pinned JMdict family ", path.read_text("utf-8"), flags=re.M)[1:]:
        header, xml = block.split("\n", 1)
        eid, expected = re.fullmatch(r"(\d+); SHA256 ([a-f0-9]{64}) =====", header).groups()
        xml = xml.removesuffix("\n")
        raw = xml.encode()
        assert sha(raw) == baseline["familySha256"][eid] == expected, eid
        assert ET.fromstring(raw).findtext("ent_seq") == eid
        assert eid not in families
        families[eid] = raw
assert len(families) == 93

selected_families, proposed_words, proposed_kanji = {}, {}, {}
for chosen in selection["selections"]:
    name, word, eid = chosen["article"], chosen["spelling"], chosen["entryId"]
    assert name == f"words/{word}.md" and name not in manifest["files"]
    entry = ET.fromstring(families[eid])
    k = next(e for e in entry.findall("k_ele") if e.findtext("keb") == word)
    r = next(e for e in entry.findall("r_ele") if e.findtext("reb") == chosen["reading"])
    assert not k.findall("ke_inf") and not r.findall("re_inf")
    for sense in [chosen["senseNumber"], *chosen.get("additionalSenseNumbers", [])]:
        assert teachable_lexical_pair(entry, word, chosen["reading"], sense)
        flags = [node.text for node in entry.findall("sense")[sense - 1].findall("misc")]
        assert not any(term in flag.lower() for flag in flags
                       for term in ("archaic", "obsolete", "rare", "irregular"))
    constituents = list(dict.fromkeys(c for c in word if "\u4e00" <= c <= "\u9fff"))
    assert all(c in MEMBERS or f"kanji/{c}.md" in manifest["files"] for c in constituents)
    selected_families[eid] = {
        "written": [e.text for e in entry.findall("k_ele/keb")],
        "readings": [e.text for e in entry.findall("r_ele/reb")],
    }
    proposed_words[word] = {
        "word": word, "reading": chosen["reading"], "title": "PRIVATE reading-only fixture",
        "type": "wago" if chosen["kind"] == "kun" else "kango",
        "kanji": constituents, "tags": [],
    }
assert len(proposed_words) == 7

for c, card in selection["cards"].items():
    raw = frozen[c]["metadata"]
    assert card["sourceRow"] == frozen[c]["sourceRow"] and f"kanji/{c}.md" not in manifest["files"]
    meta = {key: raw[key] for key in ("kanji", "strokes", "radical", "radicalNumber", "onyomi", "kunyomi")}
    for kind, field in (("Onyomi", "onyomi"), ("Kunyomi", "kunyomi")):
        selected = card["quiz" + kind]
        assert len(selected) == len(set(selected)) and set(selected) <= set(meta[field])
    assert set(card["sourceOnly"]) == (
        set(meta["onyomi"] + meta["kunyomi"]) -
        set(card["quizOnyomi"] + card["quizKunyomi"]))
    assert set(card["distractors"]).isdisjoint(card["quiz_exclusions"])
    assert len(set(card["distractors"])) == len(card["distractors"]) == 3
    for other in card["distractors"] + card["quiz_exclusions"]:
        assert other in MEMBERS or f"kanji/{other}.md" in manifest["files"], (c, other)
    meta.update({
        "title": card["title"], "jlpt": 1,
        "tags": ["jlpt-n1", "grade-9", card["structure"]],
        "quizOnyomi": card["quizOnyomi"], "quizKunyomi": card["quizKunyomi"],
        "distractors": card["distractors"], "quiz_exclusions": card["quiz_exclusions"],
    })
    if "phonetic" in card:
        meta["phonetic"] = card["phonetic"]
    proposed_kanji[c] = meta

primary_hits, body_hits, compared, count = [], [], {}, 0
for name, digest in manifest["files"].items():
    if not name.startswith("words/") or not name.endswith(".md"):
        continue
    raw = ROOT.joinpath(*name.split("/")).read_bytes().replace(b"\r\n", b"\n")
    assert sha(raw) == digest, name
    meta = metadata(raw)
    count += 1
    for eid, forms in selected_families.items():
        if meta["word"] in forms["written"] or (
            meta["word"] == meta["reading"] and meta["reading"] in forms["readings"]
        ):
            primary_hits.append({"article": name, "family": eid})
        if any(form in raw.decode("utf-8") for form in forms["written"]):
            body_hits.append({"article": name, "family": eid})
    if meta["word"] in COMPARISONS:
        compared[meta["word"]] = {"article": name, "sha256": digest, "metadata": meta, "text": raw.decode()}
assert count == 5801 and not primary_hits and not body_hits, (count, primary_hits, body_hits)
assert set(compared) == set(COMPARISONS)

pin = F / "n1-inputs" / "JMdict_e.gz"
assert sha(pin.read_bytes()) == "b73d8e46647f8183fa92ebe419f016b278223fb4db2b7458edfffc2bb0a86417"
context, context_ids, entries = {}, {w: [] for w in COMPARISONS}, 0


def capture(entry):
    global entries
    entries += 1
    eid = entry.findtext("ent_seq")
    written = {k.findtext("keb") for k in entry.findall("k_ele")}
    for word, row in compared.items():
        for r in entry.findall("r_ele"):
            if r.findtext("reb") != row["metadata"]["reading"]:
                continue
            restrictions = {n.text for n in r.findall("re_restr")}
            kana_primary = word == row["metadata"]["reading"]
            if kana_primary or (word in written and r.find("re_nokanji") is None
                                and (not restrictions or word in restrictions)):
                context_ids[word].append(eid)
                context[eid] = ET.tostring(entry, encoding="utf-8")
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
assert entries == 219335 and all(context_ids.values()), context_ids

OUT.mkdir()
context_dir = OUT / "comparison-context"
context_dir.mkdir()
article_chunks = chunks(context_dir, "articles", [
    f"===== {row['article']}; base {BASE}; SHA256 {row['sha256']} =====\n{row['text']}\n"
    for row in compared.values()
])
family_chunks = chunks(context_dir, "families", [
    f"===== Complete comparison family {eid}; SHA256 {sha(raw)} =====\n{raw.decode()}\n"
    for eid, raw in sorted(context.items(), key=lambda pair: int(pair[0]))
])
for eid, raw in context.items():
    (context_dir / (eid + ".xml")).write_bytes(raw)
record(context_dir / "inventory.json", {
    "baseCommit": BASE, "dictionaryGzipSha256": sha(pin.read_bytes()), "entriesScanned": entries,
    "articles": [{k: v for k, v in row.items() if k != "text"} | {"candidateFamilyIds": context_ids[word]}
                 for word, row in compared.items()],
    "familyBindings": {eid: {"sha256": sha(raw), "bytes": len(raw)} for eid, raw in context.items()},
    "inspection": "Mechanical capture only. Complete author reads and primary-family adjudication are still pending.",
    "serialization": "ElementTree UTF-8 after the next parser event supplies each completed entry's tail; no manufactured newline or original-byte claim.",
})
record(OUT / "proposed-words.json", proposed_words)
record(OUT / "proposed-kanji.json", proposed_kanji)
record(OUT / "receipt.json", {
    "baseCommit": BASE, "authorSelectionSha256": sha((RESEARCH / "author-selection.json").read_bytes()),
    "sourceIndexGitSha256": sha(blob("docs/n1-sources/source-index.json")),
    "completeTargetFamilies": 93, "primaryArticlesScanned": count,
    "selectedFamilyPrimaryHits": primary_hits, "selectedFamilyBodyHits": body_hits,
    "newKanji": 6, "newWords": 7, "frozenReadings": 18,
    "selectedRawReadings": sum(len(v["quizOnyomi"]) + len(v["quizKunyomi"]) for v in proposed_kanji.values()),
    "nativeProjectionKeys": {
        c: {"on": offered_keys(row["quizOnyomi"]), "kun": offered_keys(row["quizKunyomi"])}
        for c, row in proposed_kanji.items()
    },
    "comparisonArticles": len(compared), "comparisonFamilies": len(context),
    "comparisonArticleChunks": article_chunks, "comparisonFamilyChunks": family_chunks,
    "retainedCurationChanges": selection["retainedCurationChanges"],
    "limits": "Private reading-only fixtures, not learner drafts, linguistic acceptance, native results or publication.",
})
assert not subprocess.check_output(["git", "status", "--porcelain"])
print(json.dumps({
    "proposedKanji": len(proposed_kanji), "proposedWords": len(proposed_words),
    "primaryScan": count, "identityHits": len(primary_hits), "bodyHits": len(body_hits),
    "comparisonArticles": len(compared), "comparisonFamilies": len(context),
    "articleChunks": article_chunks, "familyChunks": family_chunks, "published": False,
}, ensure_ascii=False))
