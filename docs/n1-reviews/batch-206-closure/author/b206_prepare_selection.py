"""Bind private B206 fixtures and comparison evidence to the integrated baseline."""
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
RESEARCH = F / "b206-research"
OUT = F / "b206-preselection"
BASE = "12d2748770667f2a39a975d090d441b1b11e4733"
SELECTION_BASE = "20e595c19eafc868c33585278e17019ec2756234"
MEMBERS = list("奎嬉孟宏宥")
COMPARISONS = [
    "星", "文学", "うれしい", "喜ぶ", "喜び", "楽しむ",
    "壮大", "広い", "広々", "立派", "大層", "グランド", "膨大",
    "大きい", "大きな", "大", "豪華", "高層", "邸宅",
    "慰める", "鎮める", "落ち着く", "穏やか", "寛大", "許す",
]
SOURCE_ONLY_COMPARISONS = {"星座": "せいざ", "孔子": "こうし"}
sys.path.insert(0, str(ROOT / "tools"))
from audit_n1_batch import teachable_lexical_pair


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def blob(name, commit=BASE):
    return subprocess.check_output(["git", "show", f"{commit}:{name}"], cwd=ROOT)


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
assert selection["baseCommit"] == BASE
assert selection["selectionBase"] == baseline["baseCommit"] == SELECTION_BASE
assert selection["members"] == MEMBERS
for name in ("manifest.json", "docs/n1-sources/source-index.json",
             "docs/n1-sources/baseline-word-candidates.json"):
    assert blob(name) == blob(name, SELECTION_BASE), name
frozen = {row["kanji"]: row for row in json.loads((RESEARCH / "frozen-rows.json").read_bytes())}
manifest = json.loads(blob("manifest.json"))
families = {}
for path in sorted(RESEARCH.glob("families-*.txt")):
    blocks = re.split(r"^===== Complete pinned JMdict family ",
                      path.read_text("utf-8"), flags=re.M)[1:]
    for block in blocks:
        header, xml = block.split("\n", 1)
        eid, expected = re.fullmatch(r"(\d+); SHA256 ([a-f0-9]{64}) =====", header).groups()
        raw = xml.removesuffix("\n").encode()
        assert sha(raw) == baseline["familySha256"][eid] == expected, eid
        assert ET.fromstring(raw).findtext("ent_seq") == eid
        assert eid not in families
        families[eid] = raw
assert len(families) == 55

selected_families, proposed_words, reused_words, proposed_kanji = {}, {}, {}, {}
for chosen in selection["selections"]:
    name, word, eid = chosen["article"], chosen["spelling"], chosen["entryId"]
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
    if chosen.get("reuse"):
        assert name in manifest["files"]
        raw = blob(name)
        meta = metadata(raw)
        assert name == f"words/{meta['word']}.md"
        assert meta["word"] == meta["reading"] == chosen["reading"]
        assert not meta["kanji"] and word in raw.decode("utf-8")
        reused_words[meta["word"]] = meta
    else:
        assert name == f"words/{word}.md" and name not in manifest["files"]
        proposed_words[word] = {
            "word": word, "reading": chosen["reading"], "title": "PRIVATE reading-only fixture",
            "type": "wago" if chosen["kind"] == "kun" else "kango",
            "kanji": constituents, "tags": [],
        }
assert len(proposed_words) == 4 and set(reused_words) == {"うれしい"}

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
assert sum(len(m["onyomi"]) + len(m["kunyomi"]) for m in proposed_kanji.values()) == 14

primary_hits, body_hits, compared, count = [], [], {}, 0
for name, digest in manifest["files"].items():
    if not name.startswith("words/") or not name.endswith(".md"):
        continue
    raw = ROOT.joinpath(*name.split("/")).read_bytes().replace(b"\r\n", b"\n")
    assert sha(raw) == digest, name
    text, meta = raw.decode("utf-8-sig"), metadata(raw)
    count += 1
    for eid, forms in selected_families.items():
        if meta["word"] in forms["written"] or (
            meta["word"] == meta["reading"] and meta["reading"] in forms["readings"]
        ):
            primary_hits.append({"article": name, "family": eid})
        matching = [(i, line) for i, line in enumerate(text.splitlines(), 1)
                    if any(form in line for form in forms["written"])]
        if matching:
            body_hits.append({"article": name, "family": eid,
                              "lines": [{"line": i, "text": line} for i, line in matching]})
    if meta["word"] in COMPARISONS:
        compared[meta["word"]] = {
            "article": name, "sha256": digest, "metadata": meta, "text": text,
        }
assert count == 5808
assert primary_hits == [{"article": "words/うれしい.md", "family": "1219510"}], primary_hits
assert set(compared) == set(COMPARISONS)

pin = F / "n1-inputs" / "JMdict_e.gz"
assert sha(pin.read_bytes()) == "b73d8e46647f8183fa92ebe419f016b278223fb4db2b7458edfffc2bb0a86417"
queries = {word: row["metadata"]["reading"] for word, row in compared.items()}
queries.update(SOURCE_ONLY_COMPARISONS)
context, context_ids, entries = {}, {w: [] for w in queries}, 0


def capture(entry):
    global entries
    entries += 1
    eid = entry.findtext("ent_seq")
    written = {k.findtext("keb") for k in entry.findall("k_ele")}
    for word, reading in queries.items():
        for r in entry.findall("r_ele"):
            if r.findtext("reb") != reading:
                continue
            restrictions = {n.text for n in r.findall("re_restr")}
            if word == reading or (word in written and r.find("re_nokanji") is None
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

context_kanji = set("子壮")
for row in selection["cards"].values():
    context_kanji.update(row["distractors"])
    context_kanji.update(row["quiz_exclusions"])
    if row.get("phonetic") and f"kanji/{row['phonetic']}.md" in manifest["files"]:
        context_kanji.add(row["phonetic"])
context_kanji.difference_update(MEMBERS)
kanji_records = []
for c in sorted(context_kanji):
    name = f"kanji/{c}.md"
    raw = blob(name)
    normalized = raw.replace(b"\r\n", b"\n")
    assert sha(normalized) == manifest["files"][name]
    kanji_records.append({
        "article": name, "sha256": sha(normalized), "gitBlobSha256": sha(raw),
        "metadata": metadata(raw), "text": normalized.decode("utf-8-sig"),
    })

OUT.mkdir()
context_dir = OUT / "comparison-context"
context_dir.mkdir()
article_chunks = chunks(context_dir, "articles", [
    f"===== {row['article']}; base {BASE}; SHA256 {row['sha256']} =====\n{row['text']}\n"
    for row in compared.values()
])
kanji_chunks = chunks(context_dir, "kanji", [
    f"===== {row['article']}; base {BASE}; SHA256 {row['sha256']} =====\n{row['text']}\n"
    for row in kanji_records
])
family_chunks = chunks(context_dir, "families", [
    f"===== Complete comparison family {eid}; SHA256 {sha(raw)} =====\n{raw.decode()}\n"
    for eid, raw in sorted(context.items(), key=lambda pair: int(pair[0]))
])
for eid, raw in context.items():
    (context_dir / (eid + ".xml")).write_bytes(raw)
record(context_dir / "inventory.json", {
    "baseCommit": BASE, "dictionaryGzipSha256": sha(pin.read_bytes()), "entriesScanned": entries,
    "articles": [{k: v for k, v in row.items() if k != "text"} |
                 {"candidateFamilyIds": context_ids[word]} for word, row in compared.items()],
    "kanji": [{k: v for k, v in row.items() if k != "text"} for row in kanji_records],
    "sourceOnlyComparisons": {
        word: {"reading": reading, "familyIds": context_ids[word], "articleExists": False}
        for word, reading in SOURCE_ONLY_COMPARISONS.items()
    },
    "familyBindings": {eid: {"sha256": sha(raw), "bytes": len(raw)} for eid, raw in context.items()},
    "inspection": "Mechanical capture only. Complete author reads and primary-family adjudication are pending.",
    "serialization": "Complete expanded ElementTree UTF-8 after each entry's tail arrives; not original XML byte slices.",
})
record(OUT / "proposed-words.json", proposed_words)
record(OUT / "reused-words.json", reused_words)
record(OUT / "proposed-kanji.json", proposed_kanji)
record(OUT / "selected-family-body-hits.json", body_hits)
record(OUT / "receipt.json", {
    "baseCommit": BASE, "selectionBase": SELECTION_BASE,
    "authorSelectionSha256": sha((RESEARCH / "author-selection.json").read_bytes()),
    "sourceIndexGitSha256": sha(blob("docs/n1-sources/source-index.json")),
    "completeTargetFamilies": 55, "primaryArticlesScanned": count,
    "selectedFamilyPrimaryHits": primary_hits, "selectedFamilyBodyHitArticles": len(body_hits),
    "newKanji": 5, "newWords": 4, "reusedWords": 1, "frozenReadings": 14,
    "selectedRawReadings": sum(len(v["quizOnyomi"]) + len(v["quizKunyomi"])
                               for v in proposed_kanji.values()),
    "comparisonArticles": len(compared), "comparisonFamilies": len(context),
    "comparisonKanji": len(kanji_records),
    "comparisonArticleChunks": article_chunks, "comparisonFamilyChunks": family_chunks,
    "comparisonKanjiChunks": kanji_chunks,
    "retainedCurationChanges": selection["retainedCurationChanges"],
    "limits": "Private reading-only fixtures, not learner drafts, native results, linguistic acceptance or publication.",
})
assert not subprocess.check_output(["git", "status", "--porcelain"])
print(json.dumps({
    "proposedKanji": len(proposed_kanji), "newWords": len(proposed_words),
    "reusedWords": list(reused_words), "primaryScan": count,
    "identityHits": len(primary_hits), "bodyHits": len(body_hits),
    "comparisonArticles": len(compared), "comparisonFamilies": len(context),
    "comparisonKanji": len(kanji_records), "articleChunks": article_chunks,
    "familyChunks": family_chunks, "kanjiChunks": kanji_chunks, "published": False,
}, ensure_ascii=False))
