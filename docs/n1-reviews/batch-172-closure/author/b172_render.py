"""Render B172 once from its accepted base, with exact reused-passage records."""
from pathlib import Path
from urllib.parse import quote
import hashlib
import json
import re
import subprocess
import sys
import xml.etree.ElementTree as ET

import yaml
from b172_content import ADDITIONAL_IDS, BASE, MEMBERS, WEBLIO_WORDS, cards, words

ROOT = Path.cwd()
FILES = Path(__file__).parent
EVIDENCE = FILES / "b172-evidence"
SRC = ROOT / "docs" / "n1-sources"
JM_URL = "https://www.edrdg.org/wiki/index.php/JMdict-EDICT_Dictionary_Project"
KD_URL = "https://www.edrdg.org/wiki/index.php/KANJIDIC_Project"
JM = f"[JMdict]({JM_URL})"
QUAL = {"ichi1", "spec1", "news1", "gai1", "news2", "spec2"}
COMPARISONS = {
    "誘う": "1541900", "断る": "1419570", "否定": "1482990", "開墾": "1202690",
    "耕す": "1280950", "制限": "1374700", "抑制": "1547290", "幼稚": "1545250",
    "下手": "1185200", "理由": "1550140", "証明": "1351680", "ピストル": "1106660",
    "銃": "1337000", "鉄砲": "1438010", "骨": "1288550", "苦痛": "1244560",
    "試す": "1312260", "置く": "1421850", "座る": "1291800", "関わる": "1589880",
}
CARD_EXTRA_IDS = {"拓": ["1202440", "1415840"]}
sys.path.insert(0, str(ROOT / "tools"))
from audit_n1_pilot import offered_keys


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def dump(value):
    return json.dumps(value, ensure_ascii=False, indent=2) + "\n"


def arr(values):
    return "[" + ", ".join(values) + "]"


assert git("rev-parse", "HEAD").decode().strip() == BASE
assert not git("status", "--porcelain"), "Render requires a clean accepted base"
index = json.loads((SRC / "source-index.json").read_bytes())
source = {row["kanji"]: row for row in index}
absent = [row for row in index if not (ROOT / row["article"]).exists()]
assert len(absent) == 490
assert MEMBERS == [row["kanji"] for row in absent if int(row["metadata"]["grade"]) <= 8][:10]
membership = dict(schemaVersion=1, batch="172", selectionBase=BASE, baseCommit=BASE,
                  membership=MEMBERS,
                  members=[dict(kanji=c, sourceRow=source[c]["sourceRow"]) for c in MEMBERS])
selection = json.loads((EVIDENCE / "expanded" / "selection.json").read_bytes())
packet = (EVIDENCE / "expanded" / "families.xml").read_bytes()
families = {e.findtext("ent_seq"): e for e in ET.fromstring(packet)}
assert list(families) == selection["entryIds"]
km = json.loads((EVIDENCE / "kanjipedia-readings.json").read_bytes())
strokes = json.loads((EVIDENCE / "expanded" / "stroke-evidence.json").read_bytes())
out, old, changes, maps, supplementary, dispositions, projections, labels = {}, {}, [], [], [], [], [], {}


def original(name):
    return git("show", BASE + ":" + name).decode("utf-8").replace("\r\n", "\n")


def read(name):
    return out[name] if name in out else original(name)


def head(name):
    return yaml.safe_load(read(name).split("---", 2)[1])


def edit(name, before, after):
    text = read(name)
    assert text.count(before) == 1, (name, before)
    old.setdefault(name, original(name))
    changes.append(dict(article=name, before=before, after=after))
    out[name] = text.replace(before, after)


def fmt(text, directory):
    for symbol, folder, pattern in [("@", "kanji", "[一-鿿]"), ("&", "words", "[ぁ-ヿ一-鿿]+")]:
        def link(match):
            name = match[1]
            assert (ROOT / folder / (name + ".md")).exists() or name in (MEMBERS if folder == "kanji" else words), (folder, name)
            prefix = "" if folder == directory else "../" + folder + "/"
            return f"[{name}]({prefix}{name}.md)"
        text = re.sub(symbol + "(" + pattern + ")", link, text)
    return text


def references(text, initial):
    result = set(initial)
    for word in re.findall(r"&([ぁ-ヿ一-鿿]+)", text):
        result.add(words[word][1] if word in words else COMPARISONS[word])
    assert result <= families.keys(), result - families.keys()
    return result


def mapping(c, word):
    reading, eid, senses = words[word][:3]
    entry = families[eid]
    k = next(x for x in entry.findall("k_ele") if x.findtext("keb") == word)
    r = next(x for x in entry.findall("r_ele") if x.findtext("reb") == reading)
    assert not k.findall("ke_inf") and not r.findall("re_inf") and r.find("re_nokanji") is None
    assert not r.findall("re_restr") or word in [x.text for x in r.findall("re_restr")]
    assert set(senses) <= set(range(1, len(entry.findall("sense")) + 1))
    for n in senses:
        sense = entry.findall("sense")[n - 1]
        assert not sense.findall("stagk") or word in [x.text for x in sense.findall("stagk")]
        assert not sense.findall("stagr") or reading in [x.text for x in sense.findall("stagr")]
    priorities = [x.text for x in k.findall("ke_pri") if x.text in QUAL]
    assert priorities, word
    return dict(kanji=c, article=f"words/{word}.md", newArticle=True, primaryReading=reading,
                entryIds=[eid], senseNumbers=senses, priorityTags=priorities,
                readingPriorityTags=[x.text for x in r.findall("re_pri")])


for c, value in cards.items():
    for candidate in value[1] + value[2]:
        assert candidate in MEMBERS or (ROOT / "kanji" / (candidate + ".md")).exists(), candidate
for word, value in words.items():
    for candidate in value[6]:
        assert candidate in words or (ROOT / "words" / (candidate + ".md")).exists(), candidate
    reading, eid, senses, title, kind, tags, excluded, body = value
    components = list(dict.fromkeys(re.findall("[一-鿿]", word)))
    assert set(components) <= set(MEMBERS) | {p.stem for p in (ROOT / "kanji").glob("*.md")}
    refs = references(body, {eid} | set(ADDITIONAL_IDS.get(word, [])))
    out[f"words/{word}.md"] = (
        f"---\nword: {word}\nreading: {reading}\ntitle: {title}\ntype: {kind}\n"
        f"kanji: {arr(components)}\ntags: [{kind}, {tags}]\nquiz_exclusions: {arr(excluded)}\n---\n\n"
        f"# {word} ({reading}) — {title}\n\n" + fmt(body, "words").rstrip() + "\n\n"
        f"Dictionary: {JM}, entry {eid}, {'sense' if len(senses) == 1 else 'senses'} "
        + ", ".join(map(str, senses))
        + ("; related entries " + ", ".join(sorted(refs - {eid})) if refs - {eid} else "")
        + (f"; [Digital Daijisen, {word}](https://www.weblio.jp/content/{quote(word)})" if word in WEBLIO_WORDS else "")
        + ".\n"
    )
    for c in components:
        if c in MEMBERS:
            continue
        supplementary.append(mapping(c, word))
        name = f"kanji/{c}.md"
        last = read(name).split("## Common words\n", 1)[1].split("\n## ", 1)[0].strip().splitlines()[-1]
        edit(name, last, last + f"\n- [{word}](../words/{word}.md) {reading} — {title}")

for c, value in cards.items():
    title, distractors, excluded, examples, meaning, cue, notes, other = value
    meta = source[c]["metadata"]
    assert set(examples).isdisjoint(other)
    assert set(examples) | set(other) == set(meta["onyomi"]) | set(meta["kunyomi"])
    table, common, refs = [], [], set(CARD_EXTRA_IDS.get(c, []))
    projection = dict(kanji=c)
    for kind, field, cap in [("on", "onyomi", "Onyomi"), ("kun", "kunyomi", "Kunyomi")]:
        picked = [r for r in meta[field] if r in examples]
        projection["quiz" + cap] = picked
        projection[kind + "Keys"] = offered_keys(picked)
        for reading in meta[field]:
            decision = dict(kanji=c, kind=kind, reading=reading, selected=reading in examples)
            if reading in examples:
                rows = [mapping(c, w) for w in examples[reading]]
                maps.extend(rows)
                cells = [f"[{w}](../words/{w}.md) {words[w][0]} — {words[w][3]}" for w in examples[reading]]
                shown = "; ".join(cells)
                common.extend("- " + cell for cell in cells)
                ids = [row["entryIds"][0] for row in rows]
                decision.update(article=rows[0]["article"], entryIds=ids,
                                reason="The exact spelling, reading and selected sense are verified; the linked article teaches their allocation.")
                row_kind = kind
            else:
                shown, ids = other[reading]
                row_kind = kind + ", source-only here"
                decision.update(entryIds=ids, reason=shown, sourceOnly=True)
            refs.update(ids)
            table.append(f"| {reading} | {row_kind} | {shown} |")
            dispositions.append(decision)
    projections.append(projection)
    labels[c] = dict(title=title, distractors=list(distractors),
                     labels=[cards[d][0] if d in cards else head(f"kanji/{d}.md")["title"] for d in distractors])
    text = (f"# {c} — {title}\n\n**Strokes:** {meta['strokes']} · **Key (radical):** {meta['radical']} "
            f"(no. {meta['radicalNumber']}) · **JLPT:** N1 (community list)\n\n"
            f"## Meaning and origin\n\n{meaning}\n\n**Modern-shape mnemonic, not etymology:** {cue}\n\n"
            "## Readings\n\n| Reading | Type | Typical words |\n| --- | --- | --- |\n"
            + "\n".join(table) + "\n\n## Common words\n\n" + "\n".join(common) + "\n\n## Notes\n\n" + notes)
    refs = references(text, refs)
    out[f"kanji/{c}.md"] = (
        f"---\nkanji: {c}\ntitle: {title}\njlpt: 1\ntags: [jlpt-n1, grade-{meta['grade']}, structure-unclassified]\n"
        f"strokes: {meta['strokes']}\nradical: {meta['radical']}\nradicalNumber: {meta['radicalNumber']}\n"
        f"onyomi: {arr(meta['onyomi'])}\nkunyomi: {arr(meta['kunyomi'])}\n"
        f"quizOnyomi: {arr(projection['quizOnyomi'])}\nquizKunyomi: {arr(projection['quizKunyomi'])}\n"
        f"distractors: {arr(distractors)}\nquiz_exclusions: {arr(excluded)}\n---\n\n" + fmt(text, "kanji")
        + f"\n\nMetadata: [KANJIDIC2]({KD_URL}), frozen 2026-11-02; [Kanjipedia, {c}]({km[c]['url']}); "
        f"{JM}, continuation snapshot 2026-12-01, entries {', '.join(sorted(refs))}; "
        f"[Digital Daijisen, {c}](https://www.weblio.jp/content/{quote(c)}).\n"
    )

edit("kanji/稚.md",
     '- The other kanji in the common words are [幼](幼.md), "early childhood; immature," in 幼稚 and 幼稚園, supplying ヨウ, and [園](園.md), "park; garden," in 幼稚園, supplying エン.',
     '- The other kanji in the common words are [幼](幼.md), "early childhood; immature," in 幼稚 and 幼稚園, supplying ヨウ; [園](園.md), "park; garden," in 幼稚園, supplying エン; and [拙](拙.md), "unskillful; clumsy," in 稚拙, supplying セツ.')
for name, before, after in [
    ("words/ピストル.md", "拳銃 (けんじゅう) is", "[拳銃](拳銃.md) (けんじゅう) is"),
    ("words/銃.md", "拳銃 (けんじゅう) specifies", "[拳銃](拳銃.md) (けんじゅう) specifies"),
    ("words/証明.md", '証拠 (しょうこ), "evidence,"', '[証拠](証拠.md) (しょうこ), "evidence,"'),
]:
    edit(name, before, after)

for c in dict.fromkeys(row["kanji"] for row in supplementary):
    name = f"kanji/{c}.md"
    text = read(name)
    existing = set(re.findall(r"\b\d{7}\b", text))
    added = {row["entryIds"][0] for row in supplementary if row["kanji"] == c}
    lines = [line for line in text.splitlines() if line.startswith("Metadata:")]
    assert len(lines) <= 1
    if lines:
        line = lines[0]
        missing = added - set(re.findall(r"\b\d{7}\b", line))
        if missing:
            edit(name, line, line + f" Additional word pair: {JM}, continuation snapshot 2026-12-01, entries {', '.join(sorted(missing))}.")
    else:
        last = text.rstrip().splitlines()[-1]
        edit(name, last, last + f"\n\nMetadata: Additional word pair: {JM}, continuation snapshot 2026-12-01, entries {', '.join(sorted(added))}."
             + (" Existing word references retained: " + ", ".join(sorted(existing - added)) + "." if existing - added else ""))

assert len(words) == 15 and len(set(x["article"] for x in changes)) == 14
assert len(maps) == 15 and len(supplementary) == 11 and len(dispositions) == 22
ledger = dict(
    schemaVersion=1, batch="172", governingIssue=60, base=BASE, baseCommit=BASE, selectionBase=BASE,
    members=MEMBERS, membership=MEMBERS, drafted=MEMBERS, runtimePublished=False, status="unreviewed draft",
    selectionReason="First ten absent Joyo rows after the verified B171 publication. No name-use or out-of-scope constituents added.",
    supportMappings=maps, supplementaryMappings=supplementary,
    requiredReciprocalPairs=[[m["kanji"], m["article"]] for m in maps + supplementary],
    changedReusedPassages=changes,
    wordQuizAudit=dict(directExclusions=[dict(word=w, exclude=v[6]) for w, v in words.items()],
                       evidence="Draft proposals; actual options and independent editorial review pending."),
    kanjiQuizAudit=dict(directExclusions=[dict(kanji=c, exclude=list(v[2])) for c, v in cards.items()]),
    dictionaryPackets=[dict(selection="batch-172-jmdict-selection.json", xml="batch-172-jmdict.xml")],
    readingDispositions=dispositions, curatedProjection=projections, quizAudit=labels,
    sources=dict(dictionaryPin="continuation-20261201-inputs.json", characterEntries=km,
                 dictionaryChecks="All 52 complete packet families were read, including the actual support spellings, selected senses, "
                                  "restrictions, homographs and related comparison families. Older unchanged constituent-card citations "
                                  "are preserved, not represented as a fresh review of every historical claim.",
                 externalEvidence="batch-172-external-evidence.json",
                 strokeEvidence="batch-172-stroke-evidence.json",
                 priorityDecision="news2/spec2 qualify under issue #60 comment 7112026459; 稚拙 and 挑む use these tags. "
                                  "New support articles have no JLPT level."),
    accounting=dict(frozenPendingRecords=1228, publishedPendingRecordsWithCards=738, publishedN1Additions=732,
                    n2Placements=6, undelivered=490, localUnreviewedDrafts=10, notStarted=480, overallN1TaskComplete=False),
    limits=["Unpublished, unreviewed draft; not native-speaker, phone or Android acceptance.",
            "Android #147's existing rare-glyph compatibility gap remains separate."])
out["docs/n1-sources/batch-172-membership.json"] = dump(membership)
out["docs/n1-sources/batch-172-progress.json"] = dump(ledger)
out["docs/n1-sources/batch-172-jmdict-selection.json"] = dump(selection)
out["docs/n1-sources/batch-172-external-evidence.json"] = (EVIDENCE / "external-observations.json").read_text("utf-8")
out["docs/n1-sources/batch-172-stroke-evidence.json"] = dump(strokes)
binary = {"docs/n1-sources/batch-172-jmdict.xml": packet}
for row in strokes:
    c = row["kanji"]
    payload = (EVIDENCE / "expanded" / "strokes" / f"{c}.json").read_bytes()
    assert hashlib.sha256(payload).hexdigest() == row["runtimeSha256"]
    binary[f"strokes/{c}.json"] = payload
for name in out:
    assert (name in old and (ROOT / name).read_text("utf-8") == old[name]) or not (ROOT / name).exists(), name
for name in binary:
    assert not (ROOT / name).exists(), name
for name, text in out.items():
    crlf = name in old and b"\r\n" in git("show", BASE + ":" + name)
    (ROOT / name).write_bytes(text.replace("\n", "\r\n" if crlf else "\n").encode("utf-8"))
for name, payload in binary.items():
    (ROOT / name).write_bytes(payload)
print(f"B172 draft: {len(MEMBERS)} kanji, {len(words)} words, {len(families)} dictionary families, "
      f"{len(dispositions)} reading dispositions, {len(maps + supplementary)} reciprocal pairs, "
      f"{len(old)} reused articles and {len(changes)} recorded reused edits.")
