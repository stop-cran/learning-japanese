"""Render one bounded B189 draft from the exact clean accepted base."""
from pathlib import Path
import hashlib
import json
import re
import subprocess
import sys
import xml.etree.ElementTree as ET

import yaml
from b189_content import (
    ADDITIONAL_IDS, BASE, CARD_EXTRA_FORMS, COMMON_EXTRA, MEMBERS, ORIGINS, PRIORITY_EXCEPTIONS, REUSES, ROW_DISPLAY, ROW_NOTES, SUPPORT_SPELLINGS, WEBLIO_WORDS, WORD_EXTRA_FORMS, cards, words,
)

ROOT = Path.cwd()
FILES = Path(__file__).parent
EVIDENCE = FILES / "b189-evidence"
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
    assert len(sys.argv) in (2, 3) and sys.argv[1] == "--refresh"
    label = sys.argv[2] if len(sys.argv) > 2 else "before-corrections"
    capture = json.loads((FILES / f"b189-author-draft-{label}.json").read_bytes())
    assert capture["baseCommit"] == BASE
    for name, digest in capture["files"].items():
        assert hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == digest, name
    actual = set(git("-c", "core.quotepath=false", "ls-files", "-m", "-o", "--exclude-standard").decode("utf-8").splitlines())
    assert actual == set(capture["files"])
    previous = {"files": list(capture["files"])}
else:
    assert not git("status", "--porcelain"), "Render requires the clean accepted base"
index = json.loads((SOURCE / "source-index.json").read_bytes())
frozen = {row["kanji"]: row for row in index}
baseline_kanji = set(git("-c", "core.quotepath=false", "ls-tree", "-r", "--name-only", BASE, "--", "kanji").decode("utf-8").splitlines())
absent = [row for row in index if row["article"] not in baseline_kanji]
assert len(absent) == 320
assert MEMBERS == [row["kanji"] for row in absent if int(row["metadata"]["grade"]) <= 8][:10]
assert len(words) == 16 and len(REUSES) == 1
selection = json.loads((EVIDENCE / "reverse-repair" / "selection.json").read_bytes())
packet = (EVIDENCE / "reverse-repair" / "families.xml").read_bytes()
families = {entry.findtext("ent_seq"): entry for entry in ET.fromstring(packet)}
assert list(families) == selection["entryIds"] and len(families) == 209
selection["inspection"] = {
    "completeFamiliesRead": 209, "initialPartsFullyRead": 7,
    "firstExpansionPartsFullyRead": 1, "secondExpansionPartsFullyRead": 1,
    "reverseRepairPartsFullyRead": 1,
    "limits": "Complete pinned-family inspection, not frequency measurement or native acceptance.",
}
selection["limits"] = (
    "All 209 complete families inspected, including spelling/reading restrictions and sense-local flags. "
    "No-match forms are discovery limits, not claims that a word does not exist. "
    "芳しくない did match1517740; it is not misreported as a no-match."
)
candidates = json.loads((FILES / "b189-candidates.json").read_bytes())
assert candidates["baseCommit"] == BASE
assert candidates["dictionarySha256"] == "b73d8e46647f8183fa92ebe419f016b278223fb4db2b7458edfffc2bb0a86417"
assert candidates["results"]["薫"]["qualifyingCandidates"] == []
assert set(PRIORITY_EXCEPTIONS) == {"薫風"}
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
        if not primary_tags:
            assert word == "薫風" and eid == "1247370" and word in PRIORITY_EXCEPTIONS
        assert not flags and not read_row.findall("re_inf")
        assert read_row.find("re_nokanji") is None
    row = {
        "kanji": c, "article": f"words/{word}.md", "newArticle": word in words,
        "primaryReading": reading, "entryIds": [eid], "senseNumbers": senses,
        "priorityTags": tags, "readingPriorityTags": [node.text for node in read_row.findall("re_pri")],
    }
    if word in PRIORITY_EXCEPTIONS:
        row["priorityException"] = PRIORITY_EXCEPTIONS[word]
    if word in words and spelling != word:
        row["primarySpellingPriorityTags"] = primary_tags
        row["targetSpellingPriorityNote"] = "Primary-spelling tags are not inherited by this alternate spelling."
    if spelling != word:
        row.update(spelling=spelling, senseNumber=REUSES.get(word, {}).get("senseNumber", senses[0]),
                   recognitionOnly=REUSES.get(word, {}).get("recognitionOnly", False))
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
        title = REUSES.get(word, {}).get("supportGloss", title)
    qualifier = " (rare recognition spelling)" if REUSES.get(word, {}).get("rare") else ""
    whole = ""
    return f"[{spelling}](../words/{word}.md) {reading} — {title}{qualifier}{whole}"


for word, value in words.items():
    reading, eid, senses, title, kind, tags, exclusions, body = value
    components = list(dict.fromkeys(re.findall("[一-鿿]", word)))
    assert set(components) <= set(MEMBERS) | {path.stem for path in (ROOT / "kanji").glob("*.md")}
    refs = reference_ids(body, {eid} | set(ADDITIONAL_IDS.get(word, [])) | extra_ids(WORD_EXTRA_FORMS.get(word, [])))
    out[f"words/{word}.md"] = (
        f"---\nword: {word}\nreading: {reading}\ntitle: {title}\ntype: {kind}\n"
        f"kanji: {arr(components)}\ntags: [{kind}, {tags}]\nquiz_exclusions: {arr(exclusions)}\n---\n\n"
        f"# {word} ({reading}) — {title}\n\n" + fmt(body, "words").strip() + "\n\n"
        f"Dictionary: {JM}, entry {eid}, {'sense' if len(senses) == 1 else 'senses'} "
        + ", ".join(map(str, senses))
        + ("; related entries " + ", ".join(sorted(refs - {eid})) if refs - {eid} else "") + ".\n"
    )

    links = {
        "薫風": "https://www.kanjipedia.jp/kotoba/0001737800",
        "香る": "https://www.kanjipedia.jp/kotoba/0001737300",
    }
    if word in links:
        out[f"words/{word}.md"] += f"Further reading and quoted model clause: [Kanjipedia]({links[word]}).\n"

edit("words/香り.md",
     "The dictionary also records 薫り and 馨り as rare written forms; they are not required replacements.",
     "The dictionary also records 薫り and 馨り as rare written forms; they are not required replacements. "
     "In 薫り, [薫](../kanji/薫.md) writes かお and り remains kana. "
     "This rare-spelling flag belongs to the noun, not automatically to the separate verb 薫る, "
     "explained in [香る](香る.md) (かおる).")
edit("kanji/香.md",
     "| かお.る | kun | 香る かおる - be fragrant; smell sweet |",
     "| かお.る | kun | [香る](../words/香る.md) かおる - be fragrant; smell sweet |")
edit("kanji/態.md", "distractors: [急, 能, 息]",
     "distractors: [月, 北, 小]")
edit("kanji/態.md",
     "  but have different tops and meanings.",
     "  but have different tops and meanings.\n"
     "- For smaller shape comparisons, notice the [月](月.md)-like outline\n"
     "  within 能 and the hooked strokes also seen in [北](北.md). The bottom\n"
     "  心 has dots and a curved stroke, unlike [小](小.md)'s central vertical\n"
     "  stroke. These are visual comparisons, not an origin account.")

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


# Account for every actual primary and explicitly mapped alternate spelling,
# including the explicit alternate verb and rare noun spelling.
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

assert len(support) == 18 and len(supplementary) == 11
assert len(dispositions) == 19
assert len({(row["kanji"], row["article"]) for row in all_mappings}) == 29
for row in all_mappings:
    c, name = row["kanji"], row["article"]
    assert f"(../kanji/{c}.md)" in read(name), (c, name)
    assert f"(../{name})" in read(f"kanji/{c}.md"), (c, name)
    assert not row["newArticle"] or "jlpt:" not in read(name).split("---", 2)[1]

membership = {
    "schemaVersion": 1, "batch": "189", "selectionBase": BASE, "baseCommit": BASE,
    "membership": MEMBERS, "members": [{"kanji": c, "sourceRow": frozen[c]["sourceRow"]} for c in MEMBERS],
}

ledger = {
    "schemaVersion": 1, "batch": "189", "governingIssue": 60, "base": BASE,
    "baseCommit": BASE, "selectionBase": BASE, "members": MEMBERS, "membership": MEMBERS,
    "drafted": MEMBERS, "runtimePublished": False, "status": "unreviewed draft",
    "selectionReason": "Next ten absent Joyo rows after the verified B188 receipt; no name-use or out-of-scope constituents added.",
    "supportMappings": support, "supplementaryMappings": supplementary,
    "requiredReciprocalPairs": [[row["kanji"], row["article"]] for row in all_mappings],
    "changedReusedPassages": changes,
    "reusedDistractorChanges": {
        "kanji/態.md": {
            "before": ["急", "能", "息"], "after": ["月", "北", "小"],
            "reason": "艇 newly exposes attested態/てい in Starter-plus-holder practice. Three inspected starter shape comparisons fill the curated reading slots; original comparison prose, frozen readings, curation and meaning exclusions remain unchanged.",
        },
    },
    "wordQuizAudit": {
        "directExclusions": [{"word": word, "exclude": value[6]} for word, value in words.items()],
        "evidence": "Direct comparisons use complete pinned families and actual labels. Boat categories, fragrance/product and good/favorable gloss overlaps are guarded without asserting unrestricted Japanese substitution; modeled option proofs and independent review remain pending.",
    },
    "kanjiQuizAudit": {"directExclusions": [{"kanji": c, "exclude": value[2]} for c, value in cards.items()]},
    "dictionaryPackets": [{"selection": "batch-189-jmdict-selection.json", "xml": "batch-189-jmdict.xml"}],
    "readingDispositions": dispositions, "curatedProjection": projections, "quizAudit": quiz_labels,
    "sources": {
        "dictionaryPin": "continuation-20261201-inputs.json",
        "dictionaryChecks": "All 209 complete families inspected in seven initial parts and three expansion parts. All nine mapped baseline kanji and the retained 香り article were read, along with actual linked/excluded comparison articles. The initial 46 baseline kanji references and six subsequently added comparison cards were read completely. Reverse-repair inspection also read 態,月,北,小 and sixteen complete families; that is source inspection, not independent review.",
        "externalEvidence": "batch-189-external-evidence.json",
        "strokeEvidence": "batch-189-stroke-evidence.json",
        "priorityDecision": "news2/spec2 qualify under issue60 comment7112026459, including 舶来,芳香,芳しい,菌類 and薪炭. No JLPT level is inferred for new words. The exact 薫 scan has zero qualifying target spellings; 薫風 is an explicit untagged fallback, while 香る's primary tags are not assigned to its alternate 薫る.",
        "priorityExceptions": PRIORITY_EXCEPTIONS,
        "readingSafetyAdditions": {
            "舶": ["つむ"],
            "芳": ["かぐわ.しい", "こう.ばしい"],
            "薫": ["た.く", "かお.り"],
        },
        "readingSafetyEvidence": {
            "all": "Actual Kanjipedia headers plus complete lexical families provide supplementary inventories. They protect options, not changes to frozen metadata or frequency claims.",
            "舶": "Archaic 舶/つむ2246850 remains valid recognition evidence; it does not enter the empty frozen kun list.",
            "芳": "Separate 芳しい/かぐわしい2073750 and 芳ばしい/こうばしい1578880 preserve their actual written-kana boundaries. Neither is freely substituted for evaluativeかんばしい.",
            "茎": "Standaloneくき1251950 differs fromなかご1695530. 根茎1803840 verifiesケイ; frozenキョウ has no verified non-name example here.",
            "菌": "茸/菌1416010 hasきのこ/たけ and usually-kana qualification, not evidence that the 菌 spelling inherits 茸's priority.",
            "薪": "1365010 preservesまき andたきぎ with reading-restricted kindling sense2. Primaryまき uses sense1 only; practice selection does not invalidateたきぎ.",
            "薫": "薫る1589830 is unflagged, whereas 薫り1589820 is rare and bare薫 in that noun family is search-only. 薫く2394440 is independently verified by the actual lexical page.",
            "藍": "藍色1549410 hasあいいろ andらんしょく; this is a whole-word recognition example, not a general substitution rule.",
            "藤": "葛藤1208780/かっとう is separate from2464550/つづらふじ; no out-of-scope葛 article or constituent reading is invented. Frozenドウ remains explicitly unverified for a non-name example.",
        },
        "reuseDecisions": {
            "香り": "N3 primary spelling,かおり and[香] retained; rare薫り1589820 sense1 is an explicit recognition-only mapping. No rarity flag transfers to薫る.",
            "香る": "New primary香る1589830 remains one lexical identity; alternate薫る is explicit support for薫/かお.る, not a duplicate word file.",
            "rejected中心": "Existing中心/ちゅうしん is not the separate茎/なかご1695530 identity.",
            "rejectedくん": "Discovery of the kanaくん article does not verify its identity as薫/くん2651970; it is not reused.",
            "directPairs": "Each direct exclusion uses actual labels and ordinary senses; not a transitive topic clique. Vessel guards distinguish the English container/ship ambiguity. Lapis material labels do not establish an indigo synonym.",
            "formation": "Kanjipedia phonetic accounts are cited separately from modern-shape mnemonics; simplified茎/薫 omit a guessed literal modern phonetic field.",
            "hashConventions": "Raw Git bytes and normalized manifest hashes are separate; inherited CRLF and final newlines are preserved.",
            "fontScope": "No new rare-range Han is intended. Existing Android#147 work remains for the owner-directed post-N1 task.",
            "legacyLintBoundary": "Preserve raw legacy lint. Its obsolete fixed structure-unclassified prefix and missing optional phonetic key produce eighteen new schema diagnostics, reconciled against the actual sourced formations and current contract. The exact薫/香る alias warning is independently checked by the current spelling/sense auditor. Remaining baseline diagnostics are compared against exact Git blobs, not silently waived.",
            "reverseReadingRepair": "Adding艇 exposes attested態/てい1409160 in Starter plus target plus holder. Replace the curated trio with visual月/北/小, while preserving original急/能/息 comparison prose, frozen readings, curation and six meaning exclusions. The exact model reproduced the problem and removes it across all inspected holder cases. This is not a new character-reading claim or arbitrary-pool certification.",
        },
        "authorCorrections": [
            "Initial off-runtime preflight rejected missing柴,董,謄,騰; existing comparisons replaced them without scope expansion.",
            "The existing監/覧 meaning exclusion conflicts within the first艦 and藍 trios; inspected皿 replaces覧, retaining all prior exclusions.",
            "Actual fragrance, boat and good/favorable labels motivated direct protections. No existing spelling, level, curation or unrelated exclusion is overwritten.",
            "Broad English color associations did not justify initial藍/瑠/璃 material exclusions or藍/瑠璃 word exclusion; they were removed before rendering.",
            "After the initial byte-preserved draft, reverse checks found態/てい newly drawable through艇. The first six-choice repair was rejected by the current auditor's exactly-three replacement contract and retained lint. Preserve that draft; use a recorded three-choice replacement while retaining original comparison prose and all exclusions.",
            "The metadata scan found the separately inspected芳しくない1517740 absent from芳's citation line. Include it without changing the learner explanation.",
        ],
    },
    "accounting": {
        "frozenPendingRecords": 1228, "publishedPendingRecordsWithCards": 908, "publishedN1Additions": 902,
        "n2Placements": 6, "undelivered": 320, "localUnreviewedDrafts": 10, "notStarted": 310,
        "overallN1TaskComplete": False,
    },
    "limits": [
        "Unpublished, unreviewed draft; not native-speaker, phone or Android acceptance.",
        "Source-onlyキョウ andドウ remain in metadata without a verified non-name practice word; absence of evidence is not invalidity.",
        "Quiz proofs and independent reviews are pending; no native execution is claimed.",
        "Android#147 remains separate. Package limits, not legacy ZIP aggregates, are hard gates.",
    ],
}

ledger["sources"]["characterEntries"] = character_entries

out["docs/n1-sources/batch-189-membership.json"] = dump(membership)
out["docs/n1-sources/batch-189-progress.json"] = dump(ledger)
out["docs/n1-sources/batch-189-jmdict-selection.json"] = dump(selection)
out["docs/n1-sources/batch-189-external-evidence.json"] = (EVIDENCE / "external-observations.json").read_text("utf-8")
out["docs/n1-sources/batch-189-stroke-evidence.json"] = dump(stroke_rows)
binary = {"docs/n1-sources/batch-189-jmdict.xml": packet}
for row in stroke_rows:
    payload = (EVIDENCE / "final" / "strokes" / f"{row['kanji']}.json").read_bytes()
    assert hashlib.sha256(payload).hexdigest() == row["runtimeSha256"]
    binary[f"strokes/{row['kanji']}.json"] = payload
if previous:
    assert set(out) | set(binary) | {"manifest.json"} == set(previous["files"]) | {"kanji/態.md"}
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
    "batch": 189, "kanji": 10, "newWords": 16, "reusedWords": 1,
    "changedReusedArticles": len(old), "reciprocalPairs": len(all_mappings),
    "readingRows": len(dispositions),
    "selectedRows": sum(row["selected"] for row in dispositions),
    "offeredKeys": sum(len(row["onKeys"]) + len(row["kunKeys"]) for row in projections),
    "completeFamilies": len(families), "publication": False,
    "retireAfterRender": [],
}))
