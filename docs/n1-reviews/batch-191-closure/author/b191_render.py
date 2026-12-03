"""Render the bounded B191 draft from its exact accepted base."""
from pathlib import Path
import hashlib
import json
import re
import subprocess
import sys
import xml.etree.ElementTree as ET

import yaml
from b191_content import (
    ADDITIONAL_IDS, BASE, CARD_EXTRA_FORMS, COMMON_EXTRA, MEMBERS, ORIGINS,
    REUSES, ROW_DISPLAY, ROW_NOTES, SUPPORT_SENSES, SUPPORT_SPELLINGS,
    WORD_EXTRA_FORMS, cards, words,
)

ROOT = Path.cwd()
FILES = Path(__file__).parent
EVIDENCE = FILES / "b191-evidence" / "final"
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
if sys.argv[1:]:
    assert len(sys.argv) == 3 and sys.argv[1] == "--refresh"
    capture = json.loads((FILES / f"b191-author-draft-{sys.argv[2]}.json").read_bytes())
    assert capture["baseCommit"] == BASE
    for name, digest in capture["files"].items():
        assert hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == digest, name
    actual = set(git("-c", "core.quotepath=false", "ls-files", "-m", "-o",
                     "--exclude-standard").decode("utf-8").splitlines())
    assert actual == set(capture["files"])
    previous = set(capture["files"])
else:
    assert not git("status", "--porcelain"), "Render requires the clean accepted base"
index = json.loads((SOURCE / "source-index.json").read_bytes())
frozen = {row["kanji"]: row for row in index}
baseline_kanji = set(git("-c", "core.quotepath=false", "ls-tree", "-r", "--name-only",
                         BASE, "--", "kanji").decode("utf-8").splitlines())
absent = [row for row in index if row["article"] not in baseline_kanji]
assert len(absent) == 300
assert MEMBERS == [row["kanji"] for row in absent if int(row["metadata"]["grade"]) <= 8][:10]
assert len(words) == 17 and len(REUSES) == 3
selection = json.loads((EVIDENCE / "selection.json").read_bytes())
packet = (EVIDENCE / "families.xml").read_bytes()
families = {entry.findtext("ent_seq"): entry for entry in ET.fromstring(packet)}
assert list(families) == selection["entryIds"] and len(families) == 172
selection["inspection"] = {
    "completeFamiliesRead": 172, "initialPartsFullyRead": 6,
    "additionalFamiliesRead": 45, "additionalPartsFullyRead": 3,
    "finalSupplementRead": ["1251750"],
    "limits": "Complete pinned-family author inspection, not frequency measurement or native acceptance.",
}
selection["limits"] = (
    "All 172 complete families inspected, including spelling/reading restrictions and sense-local flags. "
    "No-match forms are discovery limits, not claims that a word does not exist."
)
candidates = json.loads((FILES / "b191-candidates.json").read_bytes())
assert candidates["baseCommit"] == BASE
assert candidates["dictionarySha256"] == "b73d8e46647f8183fa92ebe419f016b278223fb4db2b7458edfffc2bb0a86417"
external = json.loads((FILES / "b191-external-observations.json").read_bytes())
character_entries = {
    ch: dict(row, readings=row["on"] + row["kun"],
             additionalOutsideTable=row["outsideTable"])
    for ch, row in external["characterEntries"].items()
}
stroke_rows = json.loads((EVIDENCE / "stroke-evidence.json").read_bytes())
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
        matching = {
            eid for eid in selection["requestedForms"].get(word, [])
            if lexical_pair(families[eid], word, meta["reading"])
            or (word == meta["reading"]
                and any(row.findtext("reb") == meta["reading"]
                        for row in families[eid].findall("r_ele")))
        }
        assert matching, (word, meta["reading"])
        ids.update(matching)
    assert ids <= families.keys(), ids - families.keys()
    return ids


def extra_ids(forms):
    result = set()
    for form in forms:
        assert selection["requestedForms"].get(form), form
        result.update(selection["requestedForms"][form])
    return result


def spelling_for(c, word):
    alternate = REUSES.get(word, {}).get("spelling")
    return SUPPORT_SPELLINGS.get((c, word), alternate if alternate and c in alternate else word)


def mapping(c, word):
    reading, eid, senses, _ = info(word)
    senses = SUPPORT_SENSES.get((c, word), senses)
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
        assert tags and not flags and not read_row.findall("re_inf")
        assert read_row.find("re_nokanji") is None
    row = {
        "kanji": c, "article": f"words/{word}.md", "newArticle": word in words,
        "primaryReading": reading, "entryIds": [eid], "senseNumbers": senses,
        "priorityTags": tags, "readingPriorityTags": [node.text for node in read_row.findall("re_pri")],
    }
    if spelling != word:
        row.update(spelling=spelling, senseNumber=REUSES[word]["senseNumber"],
                   recognitionOnly=REUSES[word]["recognitionOnly"])
        if flags:
            row["spellingFlags"] = flags
    key = (c, row["article"])
    if key in mapped:
        assert mapped[key] == row
    else:
        mapped[key] = row
    return row


def word_cell(c, word):
    reading, _, _, title = info(word)
    spelling = spelling_for(c, word)
    if spelling != word:
        title = REUSES[word]["supportGloss"]
    return f"[{spelling}](../words/{word}.md) {reading} — {title}"


def lexical_links(forms):
    return [
        f"[{row.get('dictionary', 'Kanjipedia')}, {row['form']}]({row['url']})"
        for row in external["wordEntries"] if row["form"] in forms
    ]


for word, value in words.items():
    reading, eid, senses, title, kind, tags, exclusions, body = value
    components = list(dict.fromkeys(re.findall("[一-鿿]", word)))
    assert all(c in MEMBERS or f"kanji/{c}.md" in baseline_kanji for c in components)
    refs = reference_ids(body, {eid} | set(ADDITIONAL_IDS.get(word, []))
                         | extra_ids(WORD_EXTRA_FORMS.get(word, [])))
    out[f"words/{word}.md"] = (
        f"---\nword: {word}\nreading: {reading}\ntitle: {title}\ntype: {kind}\n"
        f"kanji: {arr(components)}\ntags: [{kind}, {tags}]\nquiz_exclusions: {arr(exclusions)}\n---\n\n"
        f"# {word} ({reading}) — {title}\n\n" + fmt(body, "words").strip() + "\n\n"
        f"Dictionary: {JM}, entry {eid}, {'sense' if len(senses) == 1 else 'senses'} "
        + ", ".join(map(str, senses))
        + ("; related entries " + ", ".join(sorted(refs - {eid})) if refs - {eid} else "") + ".\n"
    )
    forms = {"胸襟": ["胸襟", "胸襟を開く"], "託す": ["託する"]}.get(word, [word])
    links = lexical_links(forms)
    if links:
        out[f"words/{word}.md"] += "Additional dictionary evidence: " + "; ".join(links) + ".\n"

edit("words/ほめる.md", "The usual kanji form is 褒める, and 誉める is another recognized spelling.",
     "The usual kanji form is [褒める](../kanji/褒.md): 褒 writes ほ and める remains kana. "
     "誉める is another recognized spelling.")
edit("words/言付ける.md",
     "The related spelling 託ける is also recorded for this reading.",
     "The related spelling 託ける is also recorded for this reading: "
     "[託](../kanji/託.md) writes ことづ and ける remains kana. "
     "Recognize this alternate without changing the primary spelling or its reading. "
     "The separate 託ける (かこつける), use as a pretext, belongs to another dictionary entry.")
edit("words/言付ける.md", "entry 1593330, sense 1 and archaic sense 2;",
     "entry 1593330, sense 1 and archaic sense 2; separate pretext entry 1415890;")
edit("words/歌う.md",
     "The word can also concern expressing something in poetry, but ordinary beginner use is singing.",
     "The word can also concern expressing something in poetry, but ordinary beginner use is singing. "
     "The same dictionary family records 詠う (うたう), an alternate spelling used for recognition here: "
     "[詠](../kanji/詠.md) writes うた and う remains kana. "
     "This alternate is not marked rare merely because it lacks priority tags. "
     "It does not change the reading of the separate verb [詠む](詠む.md) (よむ)."
     f"\n\nDictionary: {JM}, entry 1588120, senses 1–2; "
     "the explicit 詠う comparison uses the poetry-related sense 2.")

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
    structure, phonetic, origin = ORIGINS[c]
    phonetic_fact = f" · **Phonetic:** {phonetic}" if phonetic else ""
    text = (
        f"# {c} — {title}\n\n**Strokes:** {meta['strokes']} · **Key (radical):** {meta['radical']} "
        f"(no. {meta['radicalNumber']}){phonetic_fact} · **JLPT:** N1 (community list)\n\n"
        f"## Meaning and origin\n\n{meaning}\n\n{origin}\n\n**Modern-shape mnemonic, not etymology:** {cue}\n\n"
        "## Readings\n\n| Reading | Type | Typical words |\n| --- | --- | --- |\n"
        + "\n".join(table) + "\n\n## Common words\n\n"
        + "\n".join("- " + cell for cell in dict.fromkeys(common)) + "\n\n## Notes\n\n" + notes
    )
    refs = reference_ids(text, refs | extra_ids(CARD_EXTRA_FORMS.get(c, [])))
    out[f"kanji/{c}.md"] = (
        f"---\nkanji: {c}\ntitle: {title}\njlpt: 1\ntags: [jlpt-n1, grade-{meta['grade']}, {structure}]\n"
        f"strokes: {meta['strokes']}\nradical: {meta['radical']}\nradicalNumber: {meta['radicalNumber']}\n"
        + (f"phonetic: {phonetic}\n" if phonetic else "")
        + f"onyomi: {arr(meta['onyomi'])}\nkunyomi: {arr(meta['kunyomi'])}\n"
        f"quizOnyomi: {arr(projection['quizOnyomi'])}\nquizKunyomi: {arr(projection['quizKunyomi'])}\n"
        f"distractors: {arr(distractors)}\nquiz_exclusions: {arr(excluded)}\n---\n\n"
        + fmt(text, "kanji")
        + f"\n\nMetadata: [KANJIDIC2]({KD_URL}), frozen 2026-11-02; "
        + f"[Kanjipedia, {c}]({character_entries[c]['url']}); {JM}, continuation snapshot 2026-12-01, "
        + "entries " + ", ".join(sorted(refs)) + ".\n"
    )
    links = lexical_links(CARD_EXTRA_FORMS.get(c, []))
    if links:
        out[f"kanji/{c}.md"] += "Lexical recognition evidence: " + "; ".join(links) + ".\n"

edit("kanji/欺.md",
     "| ギ | on, source-only here | 欺瞞 ぎまん — deception. ギ is verified in this compound, but no linked support article is activated: 瞞 is outside this batch's available constituent set. Recognition-only here. |",
     "| ギ | on, not selected here | [詐欺](../words/詐欺.md) さぎ — fraud; scam. 欺 supplies ギ. The separate compound 欺瞞 (ぎまん), deception, remains recognition-only without its own word article. |")
edit("kanji/朗.md",
     "| ロウ | on | 朗々 ろうろう — clear; sonorous; full-sounding; resonant; no word article yet, not selected for questions here |",
     "| ロウ | on, not selected here | [朗詠](../words/朗詠.md) ろうえい — chanting; reciting poetry. 朗 supplies ロウ. Also 朗々 (ろうろう), clear or resonant, without its own word article. |")
edit("kanji/朗.md",
     "Practice selects ほが.らか, the reading with a linked word article.",
     "Practice selects ほが.らか in 朗らか. ロウ has the linked example 朗詠, but it is not selected for practice.")
edit("kanji/訴.md",
     "| ソ | on | 訴訟 そしょう — lawsuit; suit; (legal) action; JMdict entry 1397740. Not selected for questions here. |",
     "| ソ | on, not selected here | [訴訟](../words/訴訟.md) そしょう — lawsuit; litigation; JMdict entry 1397740. 訴 supplies ソ. |")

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

assert len(support) == 20 and len(supplementary) == 15
assert len(dispositions) == 24 and sum(row["selected"] for row in dispositions) == 15
assert len({(row["kanji"], row["article"]) for row in all_mappings}) == 35
for row in all_mappings:
    c, name = row["kanji"], row["article"]
    assert f"(../kanji/{c}.md)" in read(name), (c, name)
    assert f"(../{name})" in read(f"kanji/{c}.md"), (c, name)
    assert not row["newArticle"] or "jlpt:" not in read(name).split("---", 2)[1]
for word in REUSES:
    name = f"words/{word}.md"
    assert metadata(name) == yaml.safe_load(original(name).split("---", 2)[1]), name
for name in old:
    if name.startswith("kanji/"):
        assert metadata(name) == yaml.safe_load(original(name).split("---", 2)[1]), name

inspected_kanji = set(json.loads((EVIDENCE.parent / "pre-render" / "affected-baseline-kanji.json").read_bytes())) | {"雪", "打", "灯", "休", "社", "木"}
assert len(inspected_kanji) == 82
needed = {c for row in cards.values() for c in row[1] + row[2]}
for text in [row[7] for row in words.values()] + [" ".join(row[4:7]) for row in cards.values()] + [row[2] for row in ORIGINS.values()]:
    needed.update(re.findall(r"@([一-鿿])", text))
needed.update(row["kanji"] for row in supplementary)
assert needed - set(MEMBERS) <= inspected_kanji
baseline_words = json.loads((EVIDENCE / "referenced-baseline-words.json").read_bytes())
assert len(baseline_words) == 51
baseline_words = sorted(set(baseline_words) | {"送る"})
membership = {
    "schemaVersion": 1, "batch": "191", "selectionBase": BASE, "baseCommit": BASE,
    "membership": MEMBERS, "members": [{"kanji": c, "sourceRow": frozen[c]["sourceRow"]} for c in MEMBERS],
}
ledger = {
    "schemaVersion": 1, "batch": "191", "governingIssue": 60, "base": BASE,
    "baseCommit": BASE, "selectionBase": BASE, "members": MEMBERS, "membership": MEMBERS,
    "drafted": MEMBERS, "runtimePublished": False, "status": "unreviewed draft",
    "selectionReason": "Next ten absent Joyo rows after the verified B190 receipt; no name-use or out-of-scope constituents added.",
    "supportMappings": support, "supplementaryMappings": supplementary,
    "requiredReciprocalPairs": [[row["kanji"], row["article"]] for row in all_mappings],
    "changedReusedPassages": changes, "reusedDistractorChanges": {},
    "wordQuizAudit": {
        "directExclusions": [{"word": word, "exclude": value[6]} for word, value in words.items()],
        "evidence": "Actual comparison articles and complete families were inspected for rewards, collars, feelings, attack and succession, conquest, correction, entrusting, litigation, deception, edicts and poetry. Direct protections are not unrestricted substitution rules. Rendered-tree selector proofs and independent review remain pending.",
    },
    "kanjiQuizAudit": {"directExclusions": [{"kanji": c, "exclude": value[2]} for c, value in cards.items()]},
    "dictionaryPackets": [{"selection": "batch-191-jmdict-selection.json", "xml": "batch-191-jmdict.xml"}],
    "readingDispositions": dispositions, "curatedProjection": projections, "quizAudit": quiz_labels,
    "sources": {
        "dictionaryPin": "continuation-20261201-inputs.json",
        "dictionaryChecks": "All 172 complete families inspected in six initial parts, three expansion parts and one complete final supplement (1251750). All 76 initially inventoried baseline kanji were read completely, plus 雪, 打, 灯, 休, 社 and 木 while checking choice corrections. All 51 initially referenced baseline word articles, including three reuses, were read completely; the later review correction also inspected the complete 送る article at the accepted base, bringing the recorded word articles to 52. This is author inspection, not independent review.",
        "baselineKanjiInspected": sorted(inspected_kanji),
        "baselineKanjiCurrentlyReferenced": sorted(needed - set(MEMBERS)),
        "baselineWordsInspected": baseline_words,
        "baselineInspectionHashes": {
            name: hashlib.sha256(git("show", BASE + ":" + name)).hexdigest()
            for name in sorted([f"kanji/{c}.md" for c in inspected_kanji]
                               + [f"words/{word}.md" for word in baseline_words])
        },
        "externalEvidence": "batch-191-external-evidence.json",
        "strokeEvidence": "batch-191-stroke-evidence.json",
        "priorityDecision": "news2/spec2 qualify under issue 60 comment 7112026459. All 17 new primary spellings have qualifying tags; no JLPT level is inferred. Untagged recognition alternates do not inherit priority tags and are not called rare without a spelling flag.",
        "priorityExceptions": {},
        "readingSafetyAdditions": {"襲": ["つ.ぐ", "かさ.ねる"], "託": ["ことづ.ける"]},
        "supplementalWordReadings": external["supplementalWordReadings"],
        "readingSafetyEvidence": {
            "all": "Actual character headers plus complete pinned families supply supplementary safety inventories without changing frozen metadata.",
            "襲": "The complete final supplement 1251750 records rare 襲ぐ/つぐ in the succession sense. Its patching, replenishing and go-game senses are restricted to 継ぐ. Kanjipedia's character entry links 襲ねる/かさねる and the whole noun 襲/かさね. Do not invent a noun spelled 襲ね from the frozen dot placement.",
            "覇": "Kanjipedia independently verifies はたがしら. A historical sound element is not a verified ハク practice word. 旗頭 tags and senses are not transferred to 覇.",
            "託": "託ける/ことづける in 1593330 writes ことづ with 託. Separate usually-kana かこつける and かこつ families retain their spelling boundaries and conjugations. Character-header ことづかる is not ことづける.",
            "詔": "1604470 licenses しょう for 詔 and restricts ちょく to 勅. The primary article teaches みことのり without declaring it the only legitimate reading.",
            "詠": "1588120 recognizes 詠う/うたう, with sense 2 selected for the explicit alternate mapping. Digital Daijisen separately records classical 詠む/ながむ; it is not modern よむ conjugation.",
            "世襲": "Digital Daijisen explicitly records せいしゅう as the same word. It belongs in the independent accepted-answer inventory, not as an unmarked addition to a JMdict-only client cache.",
        },
        "reuseDecisions": {
            "ほめる": "Primary spelling, reading, N4, empty kanji array and all existing metadata remain unchanged. The ordinary 褒める spelling gains its explicit component link and allocation.",
            "言付ける": "Primary identity, reading, N2, [言,付] and exclusions remain unchanged. 託ける/ことづける is recognition-only; the separate かこつける family is distinguished.",
            "歌う": "Primary identity, reading, N5 and [歌] remain unchanged. The 詠う recognition link uses the poetry-related sense, with no tag transfer or false rarity label.",
            "baselineReadingRows": "Link new support in the existing 欺/ギ, 朗/ロウ and 訴/ソ rows without changing any baseline full or quiz reading list. The 欺 row no longer says there is no linked support.",
            "directPairs": "Inspect actual English labels and ordinary secondary senses, including 襲 clothing and 訂 discussion. Exclusions remain direct pairs, not transitive topic cliques.",
            "formation": "Cited Kanjipedia accounts are separate from modern-shape mnemonics. Historical forms do not receive invented modern phonetic fields.",
            "hashConventions": "Raw Git bytes and normalized manifest hashes differ; inherited CRLF and final newlines are preserved.",
            "fontScope": "Do not import rare historical component glyphs from source pages. Android #147 font work remains deferred until all N1 authoring is finished.",
        },
        "authorCorrections": external["authorCorrections"],
        "characterEntries": character_entries,
    },
    "accounting": {
        "frozenPendingRecords": 1228, "publishedPendingRecordsWithCards": 928, "publishedN1Additions": 922,
        "n2Placements": 6, "undelivered": 300, "localUnreviewedDrafts": 10, "notStarted": 290,
        "overallN1TaskComplete": False,
    },
    "limits": [
        "Unpublished, unreviewed draft; not native-speaker, phone or Android acceptance.",
        "Nine frozen reading rows remain source-only here. Absence of a qualifying practice word is not proof of invalidity.",
        "Rendered-tree quiz proofs, rubric/render checks and independent reviews are pending.",
        "External classical and alternative readings are separate from the pinned JMdict runtime-cache experiment.",
        "Android #147 remains separate. Current package limits are hard gates.",
    ],
}
out["docs/n1-sources/batch-191-membership.json"] = dump(membership)
out["docs/n1-sources/batch-191-progress.json"] = dump(ledger)
out["docs/n1-sources/batch-191-jmdict-selection.json"] = dump(selection)
out["docs/n1-sources/batch-191-external-evidence.json"] = dump(external)
out["docs/n1-sources/batch-191-stroke-evidence.json"] = dump(stroke_rows)
binary = {"docs/n1-sources/batch-191-jmdict.xml": packet}
for row in stroke_rows:
    payload = (EVIDENCE / "strokes" / f"{row['kanji']}.json").read_bytes()
    assert hashlib.sha256(payload).hexdigest() == row["runtimeSha256"]
    binary[f"strokes/{row['kanji']}.json"] = payload
if previous:
    assert set(out) | set(binary) | {"manifest.json"} == previous
for name in out:
    assert (previous and name in previous) or (name in old and (ROOT / name).read_text("utf-8") == old[name]) or not (ROOT / name).exists(), name
for name in binary:
    assert (previous and name in previous) or not (ROOT / name).exists(), name
for name, text in out.items():
    crlf = name in old and b"\r\n" in git("show", BASE + ":" + name)
    (ROOT / name).write_bytes(text.replace("\n", "\r\n" if crlf else "\n").encode("utf-8"))
for name, payload in binary.items():
    (ROOT / name).write_bytes(payload)
print(dump({
    "batch": 191, "kanji": 10, "newWords": 17, "reusedWords": 3,
    "changedReusedArticles": len(old), "reciprocalPairs": len(all_mappings),
    "readingRows": len(dispositions), "selectedRows": sum(row["selected"] for row in dispositions),
    "offeredKeys": sum(len(row["onKeys"]) + len(row["kunKeys"]) for row in projections),
    "completeFamilies": len(families), "publication": False,
}))
