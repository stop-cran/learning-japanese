"""Render one bounded B184 draft from the exact clean accepted base."""
from pathlib import Path
import hashlib
import json
import re
import subprocess
import sys
import xml.etree.ElementTree as ET

import yaml
from b184_content import (
    ADDITIONAL_IDS, BASE, COMMON_EXTRA, MEMBERS, REUSES, ROW_DISPLAY, ROW_NOTES, SUPPORT_SPELLINGS, WEBLIO_WORDS, cards, words,
)

ROOT = Path.cwd()
FILES = Path(__file__).parent
EVIDENCE = FILES / "b184-evidence"
SOURCE = ROOT / "docs" / "n1-sources"
JM_URL = "https://www.edrdg.org/wiki/index.php/JMdict-EDICT_Dictionary_Project"
KD_URL = "https://www.edrdg.org/wiki/index.php/KANJIDIC_Project"
JM = f"[JMdict]({JM_URL})"
QUAL = {"ichi1", "spec1", "news1", "gai1", "news2", "spec2"}
sys.path.insert(0, str(ROOT / "tools"))
from audit_n1_batch import lexical_pair, teachable_lexical_pair
from audit_n1_pilot import offered_keys


def git(*args):
    return subprocess.check_output(["git", "-c", "core.longpaths=true", *args], cwd=ROOT)


def dump(value):
    return json.dumps(value, ensure_ascii=False, indent=2) + "\n"


def arr(values):
    return "[" + ", ".join(values) + "]"


assert git("rev-parse", "HEAD").decode().strip() == BASE
previous = None
assert not sys.argv[1:]
assert not git("status", "--porcelain"), "Render requires the clean accepted base"
index = json.loads((SOURCE / "source-index.json").read_bytes())
frozen = {row["kanji"]: row for row in index}
baseline_kanji = set(git("-c", "core.quotepath=false", "ls-tree", "-r", "--name-only", BASE, "--", "kanji").decode("utf-8").splitlines())
absent = [row for row in index if row["article"] not in baseline_kanji]
assert len(absent) == 370
assert MEMBERS == [row["kanji"] for row in absent if int(row["metadata"]["grade"]) <= 8][:10]
assert len(words) == 17 and len(REUSES) == 1
selection = json.loads((EVIDENCE / "final" / "selection.json").read_bytes())
packet = (EVIDENCE / "final" / "families.xml").read_bytes()
families = {entry.findtext("ent_seq"): entry for entry in ET.fromstring(packet)}
assert list(families) == selection["entryIds"] and len(families) == 216
selection["inspection"] = {
    "completeFamiliesRead": 216, "initialPartsFullyRead": 9, "expansionPartsFullyRead": 1,
    "limits": "Full pinned family inspection, not proof of frequency, invented collocation naturalness, or native acceptance.",
}
selection["limits"] = (
    "All 216 complete families inspected, including restrictions and sense-local flags. "
    "Exact-query no-matches are not assertions of nonexistence; Kanjipedia independently verifies 祥い and 禅る."
)
character_entries = json.loads((EVIDENCE / "kanjipedia-readings.json").read_bytes())
stroke_rows = json.loads((EVIDENCE / "final" / "stroke-evidence.json").read_bytes())
out, old, changes, mapped = {}, {}, [], {}


def original(name):
    return git("show", BASE + ":" + name).decode("utf-8").replace("\r\n", "\n")


def read(name):
    return out[name] if name in out else original(name)


def metadata(name):
    return yaml.safe_load(read(name).split("---", 2)[1])


def edit(name, before, after):
    text = read(name)
    assert text.count(before) == 1, (name, before)
    assert before != after
    old.setdefault(name, original(name))
    changes.append({"article": name, "before": before, "after": after})
    out[name] = text.replace(before, after, 1)


def fmt(text, directory):
    for symbol, folder, pattern in [("@", "kanji", "[一-鿿]"), ("&", "words", "[ぁ-ヿ一-鿿]+")]:
        def link(match):
            name = match[1]
            assert (ROOT / folder / (name + ".md")).exists() or name in (
                MEMBERS if folder == "kanji" else words
            ), (folder, name)
            prefix = "" if folder == directory else "../" + folder + "/"
            return f"[{name}]({prefix}{name}.md)"
        text = re.sub(symbol + "(" + pattern + ")", link, text)
    return text


def info(word):
    if word in words:
        reading, eid, senses, title = words[word][:4]
        return reading, eid, senses, title
    row = REUSES[word]
    meta = metadata(f"words/{word}.md")
    return meta["reading"], row["entryId"], row["senses"], meta["title"]


def reference_ids(text, initial):
    ids = set(initial)
    for word in re.findall(r"&([ぁ-ヿ一-鿿]+)", text):
        if word in words or word in REUSES:
            ids.add(info(word)[1])
            ids.update(ADDITIONAL_IDS.get(word, []))
            continue
        meta = metadata(f"words/{word}.md")
        candidates = selection["requestedForms"].get(word, [])
        matching = {
            eid for eid in candidates
            if lexical_pair(families[eid], word, meta["reading"])
            or (word == meta["reading"]
                and any(row.findtext("reb") == meta["reading"]
                        for row in families[eid].findall("r_ele")))
        }
        assert matching, (word, meta["reading"])
        ids.update(matching)
    assert ids <= families.keys(), ids - families.keys()
    return ids


def spelling_for(c, word):
    alternate = REUSES.get(word, {}).get("spelling")
    return SUPPORT_SPELLINGS.get((c, word), alternate if alternate and c in alternate else word)


def mapping(c, word):
    reading, eid, senses, _ = info(word)
    entry = families[eid]
    spelling = spelling_for(c, word)
    assert c in spelling, (c, word, spelling)
    written = next(row for row in entry.findall("k_ele") if row.findtext("keb") == spelling)
    read_row = next(row for row in entry.findall("r_ele") if row.findtext("reb") == reading)
    assert lexical_pair(entry, spelling, reading), (word, spelling, reading)
    for sense in senses:
        assert teachable_lexical_pair(entry, spelling, reading, sense), (word, sense)
    flags = [node.text for node in written.findall("ke_inf")]
    assert not any("search-only" in flag for flag in flags)
    tags = [node.text for node in written.findall("ke_pri") if node.text in QUAL]
    if word in words:
        primary = next(row for row in entry.findall("k_ele") if row.findtext("keb") == word)
        primary_tags = [node.text for node in primary.findall("ke_pri") if node.text in QUAL]
        assert primary_tags and not flags and not read_row.findall("re_inf")
        assert read_row.find("re_nokanji") is None
    row = {
        "kanji": c, "article": f"words/{word}.md", "newArticle": word in words,
        "primaryReading": reading, "entryIds": [eid], "senseNumbers": senses,
        "priorityTags": tags, "readingPriorityTags": [node.text for node in read_row.findall("re_pri")],
    }
    if spelling != word:
        row.update(spelling=spelling, senseNumber=REUSES.get(word, {}).get("senseNumber", senses[0]),
                   recognitionOnly=word in REUSES)
        if flags:
            row["spellingFlags"] = flags
    if word in {"硫黄"}:
        row["readingAllocation"] = "Whole-word spelling and reading; no independent character reading is inferred."
    key = (c, row["article"])
    if key in mapped:
        assert mapped[key] == row
    else:
        mapped[key] = row
    return row


def word_cell(c, word):
    reading, _, _, title = info(word)
    spelling = spelling_for(c, word)
    qualifier = " (rare recognition spelling)" if REUSES.get(word, {}).get("rare") else ""
    whole = " (whole-word reading)" if word in {"硫黄"} else ""
    return f"[{spelling}](../words/{word}.md) {reading} — {title}{qualifier}{whole}"


for word, value in words.items():
    reading, eid, senses, title, kind, tags, exclusions, body = value
    components = list(dict.fromkeys(re.findall("[一-鿿]", word)))
    assert set(components) <= set(MEMBERS) | {path.stem for path in (ROOT / "kanji").glob("*.md")}
    refs = reference_ids(body, {eid} | set(ADDITIONAL_IDS.get(word, [])))
    out[f"words/{word}.md"] = (
        f"---\nword: {word}\nreading: {reading}\ntitle: {title}\ntype: {kind}\n"
        f"kanji: {arr(components)}\ntags: [{kind}, {tags}]\nquiz_exclusions: {arr(exclusions)}\n---\n\n"
        f"# {word} ({reading}) — {title}\n\n" + fmt(body, "words").strip() + "\n\n"
        f"Dictionary: {JM}, entry {eid}, {'sense' if len(senses) == 1 else 'senses'} "
        + ", ".join(map(str, senses))
        + ("; related entries " + ", ".join(sorted(refs - {eid})) if refs - {eid} else "") + ".\n"
    )


    if word in WEBLIO_WORDS:
        out[f"words/{word}.md"] += (
            f"Further reading: [Digital Daijisen, {word}](https://www.weblio.jp/content/{word}).\n"
        )
    elif word == "秩序":
        out[f"words/{word}.md"] += (
            "Further reading: [Digital Daijisen, 秩序](https://kotobank.jp/word/%E7%A7%A9%E5%BA%8F-96298).\n"
        )

edit("words/ほめる.md",
     "The native word is the same; no two-kanji compound needs to be decomposed.",
     "Rare [称](../kanji/称.md)める is also listed in the same dictionary family. In that spelling, 称 writes ほ and める remains kana. "
     "These are spellings of the same native word, not different praise verbs; this article retains its usual kana identity. "
     "No two-kanji compound needs to be decomposed.")
edit("words/ほめる.md",
     "## Synonyms and antonyms",
     "## Synonyms and antonyms\n\n[称賛](称賛.md) (しょうさん) means praise or admiration; 称賛する overlaps with ほめる.")
edit("kanji/黄.md",
     "| オウ | on | 硫黄 いおう - sulfur; learn the complete word reading |",
     "| オウ | on | [硫黄](../words/硫黄.md) いおう - sulfur; a special whole-word reading, not a productive allocation to its individual characters |")

dispositions, projections, quiz_labels = [], [], {}
for c, value in cards.items():
    title, distractors, excluded, examples, meaning, cue, notes, source_only = value
    meta = frozen[c]["metadata"]
    assert set(examples).isdisjoint(source_only)
    assert set(examples) | set(source_only) == set(meta["onyomi"]) | set(meta["kunyomi"])
    table, common, refs = [], [], set()
    projection = {"kanji": c}
    for kind, field, cap in [("on", "onyomi", "Onyomi"), ("kun", "kunyomi", "Kunyomi")]:
        selected = [reading for reading in meta[field] if reading in examples]
        projection["quiz" + cap] = selected
        projection[kind + "Keys"] = offered_keys(selected)
        for reading in meta[field]:
            decision = {"kanji": c, "kind": kind, "reading": reading, "selected": reading in examples}
            if reading in examples:
                rows = [mapping(c, word) for word in examples[reading]]
                cells = [word_cell(c, word) for word in examples[reading]]
                shown = ROW_DISPLAY.get((c, reading), "; ".join(cells))
                common.extend(cells)
                ids = sorted({eid for row in rows for eid in row["entryIds"]})
                note = ROW_NOTES.get((c, reading))
                if note:
                    shown += ". " + note
                decision.update(article=rows[0]["article"], entryIds=ids,
                                reason=note or "Exact spelling, reading, selected sense and allocation are taught by the linked article.")
                row_kind = kind
            else:
                shown, ids = source_only[reading]
                row_kind = kind + ", source-only here"
                decision.update(entryIds=ids, reason=shown, sourceOnly=True)
            refs.update(ids)
            table.append(f"| {reading} | {row_kind} | {shown} |")
            dispositions.append(decision)
    for word in COMMON_EXTRA.get(c, []):
        row = mapping(c, word)
        common.append(word_cell(c, word))
        refs.update(row["entryIds"])
    projections.append(projection)
    quiz_labels[c] = {
        "title": title, "distractors": distractors,
        "labels": [cards[d][0] if d in cards else metadata(f"kanji/{d}.md")["title"] for d in distractors],
    }
    text = (
        f"# {c} — {title}\n\n**Strokes:** {meta['strokes']} · **Key (radical):** {meta['radical']} "
        f"(no. {meta['radicalNumber']}) · **JLPT:** N1 (community list)\n\n"
        f"## Meaning and origin\n\n{meaning}\n\n**Modern-shape mnemonic, not etymology:** {cue}\n\n"
        "## Readings\n\n| Reading | Type | Typical words |\n| --- | --- | --- |\n"
        + "\n".join(table) + "\n\n## Common words\n\n"
        + "\n".join("- " + cell for cell in dict.fromkeys(common)) + "\n\n## Notes\n\n" + notes
    )
    refs = reference_ids(text, refs)
    out[f"kanji/{c}.md"] = (
        f"---\nkanji: {c}\ntitle: {title}\njlpt: 1\ntags: [jlpt-n1, grade-{meta['grade']}, structure-unclassified]\n"
        f"strokes: {meta['strokes']}\nradical: {meta['radical']}\nradicalNumber: {meta['radicalNumber']}\n"
        f"onyomi: {arr(meta['onyomi'])}\nkunyomi: {arr(meta['kunyomi'])}\n"
        f"quizOnyomi: {arr(projection['quizOnyomi'])}\nquizKunyomi: {arr(projection['quizKunyomi'])}\n"
        f"distractors: {arr(distractors)}\nquiz_exclusions: {arr(excluded)}\n---\n\n"
        + fmt(text, "kanji")
        + f"\n\nMetadata: [KANJIDIC2]({KD_URL}), frozen 2026-11-02; "
        + f"[Kanjipedia, {c}]({character_entries[c]['url']}); {JM}, continuation snapshot 2026-12-01, "
        + "entries " + ", ".join(sorted(refs)) + ".\n"
    )


# Account for every actual primary and explicitly mapped alternate spelling,
# including the explicitly mapped rare spelling of the reused kana article.
for word in list(words) + list(REUSES):
    primary = metadata(f"words/{word}.md")["word"]
    spellings = [primary] + ([REUSES[word]["spelling"]] if word in REUSES else [])
    for c in dict.fromkeys(re.findall("[一-鿿]", "".join(spellings))):
        assert c in MEMBERS or (ROOT / "kanji" / (c + ".md")).exists(), (word, c)
        mapping(c, word)
        name = f"kanji/{c}.md"
        if c in MEMBERS:
            assert f"(../words/{word}.md)" in out[name], (c, word)
            continue
        common = read(name).split("## Common words\n", 1)[1].split("\n## ", 1)[0].strip()
        if f"(../words/{word}.md)" not in common:
            old_line = next((line for line in common.splitlines() if line.startswith("- " + word + " ")), None)
            new_line = "- " + word_cell(c, word)
            if old_line:
                edit(name, old_line, new_line)
            else:
                last = common.splitlines()[-1]
                edit(name, last, last + "\n" + new_line)

all_mappings = list(mapped.values())
support = [row for row in all_mappings if row["kanji"] in MEMBERS]
supplementary = [row for row in all_mappings if row["kanji"] not in MEMBERS]
for c in dict.fromkeys(row["kanji"] for row in supplementary):
    name = f"kanji/{c}.md"
    text = read(name)
    added = {eid for row in supplementary if row["kanji"] == c for eid in row["entryIds"]}
    match = re.search(r"(?m)^Metadata:[^\n]*(?:\n(?!\n).*)*", text)
    if match:
        before = match[0]
        line = " ".join(part.strip() for part in before.splitlines())
        missing = added - set(re.findall(r"\b\d{7}\b", line))
        if missing:
            line += f" Additional word pair: {JM}, continuation snapshot 2026-12-01, entries {', '.join(sorted(missing))}."
        if line != before:
            edit(name, before, line)
    else:
        existing = set(re.findall(r"\b\d{7}\b", text))
        last = text.rstrip().splitlines()[-1]
        line = f"\n\nMetadata: Word pairs: {JM}, continuation snapshot 2026-12-01, entries {', '.join(sorted(added))}."
        if existing - added:
            line += " Existing references retained: " + ", ".join(sorted(existing - added)) + "."
        edit(name, last, last + line)

assert len(support) == 18 and len(supplementary) == 17
assert len(dispositions) == 26
assert len({(row["kanji"], row["article"]) for row in all_mappings}) == 35
for row in all_mappings:
    c, name = row["kanji"], row["article"]
    assert f"(../kanji/{c}.md)" in read(name), (c, name)
    assert f"(../{name})" in read(f"kanji/{c}.md"), (c, name)
    assert not row["newArticle"] or "jlpt:" not in read(name).split("---", 2)[1]

membership = {
    "schemaVersion": 1, "batch": "184", "selectionBase": BASE, "baseCommit": BASE,
    "membership": MEMBERS, "members": [{"kanji": c, "sourceRow": frozen[c]["sourceRow"]} for c in MEMBERS],
}

ledger = {
    "schemaVersion": 1, "batch": "184", "governingIssue": 60, "base": BASE,
    "baseCommit": BASE, "selectionBase": BASE, "members": MEMBERS, "membership": MEMBERS,
    "drafted": MEMBERS, "runtimePublished": False, "status": "unreviewed draft",
    "selectionReason": "Next ten absent Joyo rows after the verified B183 receipt; no name-use or out-of-scope constituents added.",
    "supportMappings": support, "supplementaryMappings": supplementary,
    "requiredReciprocalPairs": [[row["kanji"], row["article"]] for row in all_mappings],
    "changedReusedPassages": changes,
    "wordQuizAudit": {
        "directExclusions": [{"word": word, "exclude": value[6]} for word, value in words.items()],
        "evidence": "Direct draft meaning comparisons from complete pinned families and actual articles; bounded option proofs and independent review pending.",
    },
    "kanjiQuizAudit": {"directExclusions": [{"kanji": c, "exclude": value[2]} for c, value in cards.items()]},
    "dictionaryPackets": [{"selection": "batch-184-jmdict-selection.json", "xml": "batch-184-jmdict.xml"}],
    "readingDispositions": dispositions, "curatedProjection": projections, "quizAudit": quiz_labels,
    "sources": {'dictionaryPin': 'continuation-20261201-inputs.json', 'dictionaryChecks': 'All 216 complete families were read in nine initial and one expansion part, including restrictions and sense-local flags. Existing identities and levels are preserved. Exact-query no-matches do not prove nonexistence.', 'externalEvidence': 'batch-184-external-evidence.json', 'strokeEvidence': 'batch-184-stroke-evidence.json', 'priorityDecision': 'news2/spec2 qualify under issue #60 comment 7112026459; 硫酸, 禍根 and 戦禍 use news2/spec2. New support articles have no guessed JLPT level.', 'readingSafetyAdditions': {'硫': ['ル'], '礁': ['かくれいわ'], '祉': ['さいわい', 'チ'], '祥': ['さち', 'さいわ.い', 'きざ.し'], '禅': ['ゆず.る'], '禍': ['まが'], '租': ['みつぎ', 'ちんがり'], '秩': ['ついで', 'ふち'], '称': ['ほ.める']}, 'readingSafetyEvidence': {'硫': "Kanjipedia's character header records ル in addition to リュウ. 硫黄/いおう is treated only as a special whole-word reading.", '礁': "Kanjipedia's character header records かくれいわ.", '祉': 'Kanjipedia records さいわい. チ is a conservative safety inventory inferred from actual pinned 福祉/ふくち and 福/フク; no fresh character entry is claimed to list チ. It is not promoted into frozen metadata or a teaching key.', '祥': 'Kanjipedia records さち and きざし; its lexical entry verifies 祥い/さいわい. Historical よい/つまびらか evidence is Jitsu, not this character header.', '禅': "Kanjipedia's lexical entry verifies 禅る/ゆずる with written kana る. 禅譲/ぜんじょう is not a セン example.", '禍': "Kanjipedia records まが, and JMdict's matching whole-word family is archaic.", '租': 'Kanjipedia records みつぎ and ちんがり.', '秩': 'Kanjipedia records ついで and ふち.', '称': 'JMdict verifies rare 称める/ほめる, with actual boundary ほ-める. The frozen ほめ.る string remains unchanged but does not override the written spelling.'}, 'reuseDecisions': {'falseCandidate': 'Existing 曲/きょく1239700 is unrelated to archaic 禍/曲/まが2261020; shared spelling is not verified coverage.', 'recognition': 'Existing ほめる1603550 supports rare 称める. Its primary kana identity, reading, N4 level, empty kanji array and other spellings are preserved.', 'wholeWord': '硫黄1552840 selects いおう as a whole special reading, with ゆおう recognized. No 硫=い or productive 黄=おう allocation is inferred from that word.', 'alternateReadings': '碑1702990 selects いしぶみ while recording ひ; 福祉1501060 selects ふくし without declaring ふくち wrong.', 'separateVerbs': '称える1351230/たたえる and1351240/となえる are separate families; 唱える1347490 has chanting/advocacy senses and is not merged.', 'senseSelection': '発祥1477520 selects modern origin sense1, not archaic imperial senses2-3. 座禅1291910 is tagged noun, not automatically a suru-verb.', 'historicalGlosses': '祥/よい/つまびらか, 禅/しずか and 称/はかり/あげる/かなう retain qualified historical character-gloss evidence, without invented modern word spellings.', 'externalSpellings': 'Actual Kanjipedia lexical entries verify 祥い/さいわい and imperial 禅る/ゆずる despite exact pinned no-matches.', 'missingFutureCards': 'No 無秩序 or 詐称 support article is added: 無 and 詐 are absent. No constituents outside the selected ten are introduced.'}},
    "accounting": {
        "frozenPendingRecords": 1228, "publishedPendingRecordsWithCards": 858, "publishedN1Additions": 852,
        "n2Placements": 6, "undelivered": 370, "localUnreviewedDrafts": 10, "notStarted": 360,
        "overallN1TaskComplete": False,
    },
    "limits": [
        "Unpublished, unreviewed draft; not native-speaker, phone or Android acceptance.",
        "Dictionary reading restrictions and whole-word exceptions are explicit; source-backed extra readings do not alter frozen metadata.",
        "Quiz proofs and independent reviews are pending; no native execution is claimed.",
        "Android #147's existing rare-glyph compatibility gap remains separate. Package limits, not legacy ZIP aggregates, are hard gates.",
    ],
}

ledger["sources"]["characterEntries"] = character_entries

out["docs/n1-sources/batch-184-membership.json"] = dump(membership)
out["docs/n1-sources/batch-184-progress.json"] = dump(ledger)
out["docs/n1-sources/batch-184-jmdict-selection.json"] = dump(selection)
out["docs/n1-sources/batch-184-external-evidence.json"] = (EVIDENCE / "external-observations.json").read_text("utf-8")
out["docs/n1-sources/batch-184-stroke-evidence.json"] = dump(stroke_rows)
binary = {"docs/n1-sources/batch-184-jmdict.xml": packet}
for row in stroke_rows:
    payload = (EVIDENCE / "final" / "strokes" / f"{row['kanji']}.json").read_bytes()
    assert hashlib.sha256(payload).hexdigest() == row["runtimeSha256"]
    binary[f"strokes/{row['kanji']}.json"] = payload
for name in out:
    assert (previous and name in previous["files"]) or (name in old and (ROOT / name).read_text("utf-8") == old[name]) or not (ROOT / name).exists(), name
for name in binary:
    assert (previous and name in previous["files"]) or not (ROOT / name).exists(), name
for name, text in out.items():
    crlf = name in old and b"\r\n" in git("show", BASE + ":" + name)
    (ROOT / name).write_bytes(text.replace("\n", "\r\n" if crlf else "\n").encode("utf-8"))
for name, payload in binary.items():
    (ROOT / name).write_bytes(payload)
print(dump({
    "batch": 184, "kanji": 10, "newWords": 17, "reusedWords": 1,
    "changedReusedArticles": len(old), "reciprocalPairs": len(all_mappings),
    "readingRows": len(dispositions),
    "selectedRows": sum(row["selected"] for row in dispositions),
    "offeredKeys": sum(len(row["onKeys"]) + len(row["kunKeys"]) for row in projections),
    "completeFamilies": len(families), "publication": False,
    "retireAfterRender": [],
}))
