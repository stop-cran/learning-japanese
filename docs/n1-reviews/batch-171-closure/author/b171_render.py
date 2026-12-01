"""Render the bounded B171 draft; refuse to overwrite unrelated working changes."""
from pathlib import Path
from urllib.parse import quote
import collections
import gzip
import hashlib
import json
import re
import subprocess
import sys
import xml.etree.ElementTree as ET

import yaml

from b171_content import cards, chars, words, EXTRA_MAP

ROOT = Path.cwd()
ARTIFACTS = Path(__file__).parent
BASE = "3928f407940dfaadea158200456a35d40ca327c9"
HANDOFF = ROOT / "docs" / "n1-handoffs" / "2026-11-25"
SRC = ROOT / "docs" / "n1-sources"
RAW = ARTIFACTS / "n1-inputs" / "JMdict_e.gz"
QUAL = {"ichi1", "spec1", "news1", "gai1", "news2", "spec2"}
JM_URL = "https://www.edrdg.org/wiki/index.php/JMdict-EDICT_Dictionary_Project"
KD_URL = "https://www.edrdg.org/wiki/index.php/KANJIDIC_Project"
JM = f"[JMdict]({JM_URL})"

sys.path.insert(0, str(ROOT / "tools"))
from audit_n1_pilot import offered_keys
from extract_n1_jmdict import extract, pinned_hash


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def dump(value):
    return json.dumps(value, ensure_ascii=False, indent=2) + "\n"


def arr(values):
    return "[" + ", ".join(values) + "]"


assert git("rev-parse", "HEAD").decode().strip() == BASE
assert not git("status", "--porcelain"), "Render requires the clean accepted base"
membership = json.loads((HANDOFF / "b171-draft" / "docs" / "n1-sources" / "batch-171-membership.json").read_bytes())
membership["baseCommit"] = BASE
members = membership["membership"]
idx = json.loads((SRC / "source-index.json").read_bytes())
source = {row["kanji"]: row["metadata"] for row in idx}
absent = [row["kanji"] for row in idx if not (ROOT / row["article"]).exists()]
assert members == [row[0] for row in cards] == [k for k in absent if int(source[k]["grade"]) <= 8][:9] + ["露"]
assert len(absent) == 500
km = json.loads((HANDOFF / "evidence" / "b171" / "b171-readings.json").read_bytes())
raw = RAW.read_bytes()
pin = pinned_hash("continuation-20261201")
assert hashlib.sha256(raw).hexdigest() == pin
primary = {row[3] for row in cards} | {"1151580"}
families = {}
forms = collections.defaultdict(set)
with gzip.open(RAW) as stream:
    for _, entry in ET.iterparse(stream, events=["end"]):
        if entry.tag != "entry":
            continue
        eid = entry.findtext("ent_seq")
        for node in entry.findall("k_ele"):
            forms[node.findtext("keb")].add(eid)
        if eid in primary:
            families[eid] = ET.fromstring(ET.tostring(entry))
        entry.clear()

FIX = {
    "悪戯": "1151580", "露": "1560070", "把": "1607320", "抑える": "2836285",
    "助ける": "1344410", "戯れる": "1224970", "戒め": "1609250",
}
EXTRA_IDS = {
    "扶養": {"1690990"}, "扉": {"1536270"}, "抄本": {"1651120", "1651110", "1450020"},
    "披露": {"1483500", "1483780"},
}
out = {}
old = {}
changes = []
maps = []
supp = []
disp = []
projections = []
labels = {}
kex = []
wex = []
ids = set()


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
    for sym, folder, pattern in [("@", "kanji", "[一-鿿]"), ("&", "words", "[ぁ-ヿ一-鿿]+")]:
        def link(match):
            name = match[1]
            assert (ROOT / folder / (name + ".md")).exists() or name in (members if folder == "kanji" else words), (folder, name)
            prefix = "" if folder == directory else "../" + folder + "/"
            return f"[{name}]({prefix}{name}.md)"
        text = re.sub(sym + "(" + pattern + ")", link, text)
    return text


def cite(text, pre):
    found = set(pre)
    text = re.sub(r"\]\([^)]*\)", "]", text)
    for spelling in re.findall(r"[ぁ-ヿ一-鿿々ー]+", text):
        if len(spelling) < 2:
            continue
        match = forms.get(spelling, set())
        if match & found or not match:
            continue
        if spelling in FIX:
            assert FIX[spelling] in match
            found.add(FIX[spelling])
        elif len(match) == 1:
            found.update(match)
        else:
            raise ValueError(f"Choose actual dictionary family: {spelling}: {sorted(match)}")
    return found


def senses(word):
    value = words[word][4]
    return list(range(1, int(value.split("–")[-1]) + 1))


def mapping(kanji, word, reading, eid):
    entry = families[eid]
    k = next(x for x in entry.findall("k_ele") if x.findtext("keb") == word)
    r = next(x for x in entry.findall("r_ele") if x.findtext("reb") == reading)
    assert not k.findall("ke_inf") and not r.findall("re_inf")
    assert not r.findall("re_restr") or word in [x.text for x in r.findall("re_restr")]
    taught = senses(word)
    assert set(taught) <= set(range(1, len(entry.findall("sense")) + 1))
    for n in taught:
        sense = entry.findall("sense")[n - 1]
        assert not sense.findall("stagk") or word in [x.text for x in sense.findall("stagk")]
        assert not sense.findall("stagr") or reading in [x.text for x in sense.findall("stagr")]
    priorities = [x.text for x in k.findall("ke_pri") if x.text in QUAL]
    assert priorities, word
    result = dict(kanji=kanji, article=f"words/{word}.md", newArticle=True, primaryReading=reading,
                  entryIds=[eid], senseNumbers=taught, priorityTags=priorities,
                  readingPriorityTags=[x.text for x in r.findall("re_pri")])
    if word == "戯曲":
        result["note"] = "JMdict sense 2 (Chinese opera) is not taught."
    return result


titles = {row[0]: row[5] for row in cards}
for row in cards:
    for ch in row[6] + row[7]:
        assert ch in titles or (ROOT / "kanji" / (ch + ".md")).exists(), ch
for word, value in words.items():
    for candidate in value[3]:
        assert candidate in words or (ROOT / "words" / (candidate + ".md")).exists(), candidate

for c, word, reading, eid, selected, title, distractors, excluded in cards:
    name = f"kanji/{c}.md"
    wp = f"words/{word}.md"
    meta = source[c]
    linked = {}
    pre = {eid}
    for w, y, i, rd in [(word, reading, eid, selected)] + EXTRA_MAP.get(c, []):
        mapped = mapping(c, w, y, i)
        maps.append(mapped)
        linked.setdefault(rd, []).append(mapped)
        pre.add(i)
    main_map = mapping(c, word, reading, eid)
    for component in dict.fromkeys(re.findall("[一-鿿]", word)):
        if component not in members:
            supp.append({**main_map, "kanji": component})
            if component not in "警握暴":
                n = f"kanji/{component}.md"
                last = read(n).split("## Common words\n", 1)[1].split("\n## ", 1)[0].strip().splitlines()[-1]
                edit(n, last, last + f"\n- [{word}](../{wp}) {reading} — {words[word][0]}")

    gloss, kind, tags, exclusions, sense_text, intro, a, b, formation, comparison, usage = words[word]
    components = list(dict.fromkeys(re.findall("[一-鿿]", word)))
    wex.append(dict(word=word, exclude=exclusions))
    out[wp] = (
        f"---\nword: {word}\nreading: {reading}\ntitle: {gloss}\ntype: {kind}\n"
        f"kanji: {arr(components)}\ntags: [{kind}, {tags}]\nquiz_exclusions: {arr(exclusions)}\n---\n\n"
        f"# {word} ({reading}) — {gloss}\n\n"
        + fmt(f"## Meaning\n\n{intro}\n\n- {a}\n- {b}\n\n## How the kanji combine\n\n{formation}\n\n"
              f"## Synonyms and antonyms\n\n{comparison}\n\n## Distinctive meaning\n\n{usage}\n", "words")
    )
    refs = cite(out[wp].split("---", 2)[-1], {eid} | EXTRA_IDS.get(word, set()))
    ids.update(refs)
    extra = sorted(refs - {eid})
    out[wp] += (f"\nDictionary: {JM}, entry {eid}, {'sense' if len(senses(word)) == 1 else 'senses'} {sense_text}"
                + ("; related entries " + ", ".join(extra) if extra else "")
                + f"; [Digital Daijisen, {word}](https://www.weblio.jp/content/{quote(word)}).\n")

    intro, cue, notes, other = chars[c]
    table = []
    common = []
    projection = dict(kanji=c)
    for kind, field, cap in [("on", "onyomi", "Onyomi"), ("kun", "kunyomi", "Kunyomi")]:
        picked = [value for value in meta[field] if value in linked]
        projection["quiz" + cap] = picked
        projection[kind + "Keys"] = offered_keys(picked)
        for value in meta[field]:
            decision = dict(kanji=c, kind=kind, reading=value, selected=value in linked)
            if value in linked:
                rows = linked[value]
                cells = [f"[{m['article'][6:-3]}](../{m['article']}) {m['primaryReading']} — {words[m['article'][6:-3]][0]}" for m in rows]
                shown = "; ".join(cells)
                common.extend("- " + cell for cell in cells)
                decision.update(article=rows[0]["article"], entryIds=[i for m in rows for i in m["entryIds"]],
                                reason="The mapped spelling and sense exemplify this reading; compound sound changes are explained.")
            else:
                shown, es = other[value]
                decision.update(reason=shown, entryIds=es.split())
                pre.update(es.split())
            table.append(f"| {value} | {kind} | {shown} |")
            disp.append(decision)
    assert set(other) | set(linked) == set(meta["onyomi"]) | set(meta["kunyomi"])
    assert not set(other) & set(linked)
    if c == "戯":
        common.append("- [悪戯](../words/悪戯.md) いたずら — mischief; prank; a whole-word reading, usually written in kana")
        pre.add("1151580")
    projections.append(projection)
    kex.append(dict(kanji=c, exclude=list(excluded)))
    labels[c] = dict(title=title, distractors=list(distractors),
                     labels=[titles[d] if d in titles else head(f"kanji/{d}.md")["title"] for d in distractors])
    body = fmt(
        f"\n# {c} — {title}\n\n**Strokes:** {meta['strokes']} · **Key (radical):** {meta['radical']} "
        f"(no. {meta['radicalNumber']}) · **JLPT:** N1 (community list)\n\n## Meaning and origin\n\n{intro}\n\n"
        f"**Shape mnemonic, not etymology:** {cue}\n\n## Readings\n\n"
        "| Reading | Type | Typical words |\n| --- | --- | --- |\n"
        + "\n".join(table) + "\n\n## Common words\n\n" + "\n".join(common) + f"\n\n## Notes\n\n{notes}\n", "kanji")
    refs = cite(body, pre)
    ids.update(refs)
    out[name] = (
        f"---\nkanji: {c}\ntitle: {title}\njlpt: 1\ntags: [jlpt-n1, grade-{meta['grade']}, structure-unclassified]\n"
        f"strokes: {meta['strokes']}\nradical: {meta['radical']}\nradicalNumber: {meta['radicalNumber']}\n"
        f"onyomi: {arr(meta['onyomi'])}\nkunyomi: {arr(meta['kunyomi'])}\n"
        f"quizOnyomi: {arr(projection['quizOnyomi'])}\nquizKunyomi: {arr(projection['quizKunyomi'])}\n"
        f"distractors: {arr(distractors)}\nquiz_exclusions: {arr(excluded)}\n---\n" + body
        + f"\nMetadata: [KANJIDIC2]({KD_URL}), frozen 2026-11-02; [Kanjipedia, {c}]({km[c]['url']}); "
        f"{JM}, entries {', '.join(sorted(refs))}; [Digital Daijisen, {c}](https://www.weblio.jp/content/{quote(c)}).\n"
    )

for c, before, after in [
    ("警", "警戒 けいかい — vigilance", "[警戒](../words/警戒.md) けいかい — vigilance"),
    ("警", "- 警戒 けいかい — being on guard", "- [警戒](../words/警戒.md) けいかい — being on guard"),
    ("握", "- 把握 はあく - grasp; understanding", "- [把握](../words/把握.md) はあく - grasp; understanding"),
    ("暴", "| バク | on | 暴露 ばくろ - disclosure; revelation |", "| バク | on | [暴露](../words/暴露.md) ばくろ - disclosure; revelation |"),
    ("暴", "- 暴露 ばくろ - disclosure; revelation", "- [暴露](../words/暴露.md) ばくろ - disclosure; revelation"),
]:
    edit(f"kanji/{c}.md", before, after)
edit("words/悪戯.md", "and 戯 suggests play.", "and [戯](../kanji/戯.md) suggests play.")
maps.append(dict(kanji="戯", article="words/悪戯.md", newArticle=False, primaryReading="いたずら",
                 entryIds=["1151580"], senseNumbers=[1, 2, 4, 5], priorityTags=["ichi1"],
                 readingPriorityTags=["ichi1"],
                 note="Existing N3 identity, reading, title and type preserved. Whole-word jukujikun; usually kana. "
                      "No allocation of いたずら to 戯. Common-words backlink, not a reading-table example."))

for c in dict.fromkeys(row["kanji"] for row in supp):
    name = f"kanji/{c}.md"
    text = read(name)
    pre = set(re.findall(r"\b\d{7}\b", text))
    pre.update(i for row in supp if row["kanji"] == c for i in row["entryIds"])
    refs = cite(text.split("---", 2)[-1], pre)
    ids.update(refs)
    lines = [line for line in text.splitlines() if line.startswith("Metadata:")]
    assert len(lines) <= 1
    if lines:
        line = lines[0]
        missing = refs - set(re.findall(r"\b\d{7}\b", line))
        if missing:
            edit(name, line, line + f" Word pairs: {JM}, entries {', '.join(sorted(missing))}.")
    else:
        last = text.rstrip().splitlines()[-1]
        edit(name, last, last + f"\n\nMetadata: Word pairs: {JM}, entries {', '.join(sorted(refs))}.")

assert len(words) == 10 and len(set(x["article"] for x in changes)) == 9
assert len(maps + supp) == 20
ledger = dict(
    schemaVersion=1, batch="171", governingIssue=60, base=BASE, baseCommit=BASE,
    selectionBase=membership["selectionBase"], members=members, membership=members, drafted=members,
    runtimePublished=False, status="unreviewed draft",
    selectionReason="First nine absent Joyo rows after B170 plus 露 (row 1177), pulled forward for 披露. 拐 moves to B172. "
                    "The selection remains the saved B171 selection; source recovery changed no runtime content.",
    selectionNotes={c: f"Selected {rd} through {word} ({reading}), JMdict {eid}; other metadata readings retained with explicit word evidence."
                    for c, word, reading, eid, rd, *_ in cards},
    supportMappings=maps, supplementaryMappings=supp,
    requiredReciprocalPairs=[[m["kanji"], m["article"]] for m in maps + supp],
    changedReusedPassages=changes, wordQuizAudit=dict(directExclusions=wex, evidence="Pending draft gates and editorial review."),
    kanjiQuizAudit=dict(directExclusions=kex),
    dictionaryPackets=[dict(selection="batch-171-jmdict-selection.json", xml="batch-171-jmdict.xml")],
    readingDispositions=disp, curatedProjection=projections, quizAudit=labels,
    sources=dict(dictionaryPin="continuation-20261201-inputs.json", characterEntries=km,
                 dictionaryChecks="The current author read complete primary and unselected-reading JMdict families, actual Digital "
                                  "Daijisen word entries for all ten support words, member character entries and 曲/抹 constituent senses. "
                                  "Other handoff evidence is retained as historical evidence, not relabelled as a fresh read. "
                                  "The extracted packet also includes reused-card citation families for subsequent review.",
                 priorityDecision="news2 and spec2 qualify under issue #60 comment 7112026459; both apply to 抄本 and 抹茶."),
    accounting=dict(frozenPendingRecords=1228, publishedPendingRecordsWithCards=728, publishedN1Additions=722,
                    n2Placements=6, undelivered=500, localUnreviewedDrafts=10, notStarted=490, overallN1TaskComplete=False),
    limits=["Unpublished, unreviewed draft; not native-speaker, phone or Android acceptance.",
            "Android #147's existing rare-glyph compatibility gap remains separate."])
out["docs/n1-sources/batch-171-membership.json"] = dump(membership)
out["docs/n1-sources/batch-171-progress.json"] = dump(ledger)
out["docs/n1-sources/batch-171-jmdict-selection.json"] = dump(dict(schemaVersion=1, batch="171", entryIds=sorted(ids)))
for name in out:
    assert (name in old and (ROOT / name).read_text("utf-8") == old[name]) or not (ROOT / name).exists(), name
stroke_bytes = {}
for c in members:
    payload = (HANDOFF / "b171-draft" / "strokes" / f"{c}.json").read_bytes()
    value = json.loads(payload)
    assert value["kanji"] == c and value["strokeCount"] == len(value["strokes"]) == source[c]["strokes"]
    stroke_bytes[c] = payload
packet = extract(raw, pin, sorted(ids))
for name, text in out.items():
    crlf = name in old and b"\r\n" in git("show", BASE + ":" + name)
    (ROOT / name).write_bytes(text.replace("\n", "\r\n" if crlf else "\n").encode("utf-8"))
for c, payload in stroke_bytes.items():
    (ROOT / "strokes" / f"{c}.json").write_bytes(payload)
(SRC / "batch-171-jmdict.xml").write_bytes(packet)
print(f"B171 draft: {len(members)} kanji, {len(words)} words, {len(ids)} dictionary families, "
      f"{len(disp)} reading rows, {len(maps + supp)} reciprocal pairs, {len(changes)} recorded reused edits.")
