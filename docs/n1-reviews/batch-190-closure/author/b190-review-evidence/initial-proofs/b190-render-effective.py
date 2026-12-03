"""Render one bounded B190 draft from the exact clean accepted base."""
from pathlib import Path
import hashlib
import json
import re
import subprocess
import sys
import xml.etree.ElementTree as ET

import yaml
from b190_content import (
    ADDITIONAL_IDS, BASE, CARD_EXTRA_FORMS, COMMON_EXTRA, MEMBERS, ORIGINS, PRIORITY_EXCEPTIONS, REUSES, ROW_DISPLAY, ROW_NOTES, SUPPORT_SENSES, SUPPORT_SPELLINGS, RARE_SUPPORT_SPELLINGS, WEBLIO_WORDS, WORD_EXTRA_FORMS, cards, words,
)

ROOT = Path.cwd()
FILES = Path(__file__).parent
EVIDENCE = FILES / "b190-evidence"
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
    capture = json.loads((FILES / f"b190-author-draft-{label}.json").read_bytes())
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
assert len(absent) == 310
assert MEMBERS == [row["kanji"] for row in absent if int(row["metadata"]["grade"]) <= 8][:10]
assert len(words) == 18 and len(REUSES) == 1
selection = json.loads((EVIDENCE / "metadata" / "selection.json").read_bytes())
packet = (EVIDENCE / "metadata" / "families.xml").read_bytes()
families = {entry.findtext("ent_seq"): entry for entry in ET.fromstring(packet)}
assert list(families) == selection["entryIds"] and len(families) == 175
selection["inspection"] = {
    "completeFamiliesRead": 175, "initialPartsFullyRead": 7,
    "firstExpansionPartsFullyRead": 1, "secondExpansionPartsFullyRead": 1,
    "thirdExpansionPartsFullyRead": 1, "metadataSupplementNewFamilies": 0,
    "limits": "Complete pinned-family inspection, not frequency measurement or native acceptance.",
}
selection["limits"] = (
    "All175 complete families inspected, including spelling/reading restrictions and sense-local flags. "
    "No-match forms are discovery limits, not claims that a word does not exist."
)
candidates = json.loads((FILES / "b190-candidates.json").read_bytes())
assert candidates["baseCommit"] == BASE
assert candidates["dictionarySha256"] == "b73d8e46647f8183fa92ebe419f016b278223fb4db2b7458edfffc2bb0a86417"
assert candidates["results"]["虞"]["qualifyingCandidates"] == []
assert set(PRIORITY_EXCEPTIONS) == {"恐れ"}
external = json.loads((FILES / "b190-external-observations.json").read_bytes())
character_entries = {
    ch: dict(row, readings=row["on"] + row["kun"],
             additionalOutsideTable=row["outsideTable"])
    for ch, row in external["characterEntries"].items()
}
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
        primary = next(row for row in entry.findall("k_ele") if row.findtext("keb") == word)
        primary_tags = [node.text for node in primary.findall("ke_pri") if node.text in QUAL]
        assert primary_tags and not read_row.findall("re_inf")
        if (c, word) in RARE_SUPPORT_SPELLINGS:
            assert (c, word, spelling, eid, senses) == ("虞", "恐れ", "虞", "1236660", [2])
            assert flags == ["rarely used kanji form"] and not tags
        else:
            assert not flags
        assert read_row.find("re_nokanji") is None
    row = {
        "kanji": c, "article": f"words/{word}.md", "newArticle": word in words,
        "primaryReading": reading, "entryIds": [eid], "senseNumbers": senses,
        "priorityTags": tags, "readingPriorityTags": [node.text for node in read_row.findall("re_pri")],
    }
    if (c, word) in RARE_SUPPORT_SPELLINGS:
        row["priorityException"] = PRIORITY_EXCEPTIONS[word]
    if word in words and spelling != word:
        row["primarySpellingPriorityTags"] = primary_tags
        row["targetSpellingPriorityNote"] = "Primary-spelling tags are not inherited by this alternate spelling."
    if spelling != word:
        row.update(spelling=spelling, senseNumber=REUSES.get(word, {}).get("senseNumber", senses[0]),
                   recognitionOnly=(c, word) in RARE_SUPPORT_SPELLINGS or REUSES.get(word, {}).get("recognitionOnly", False))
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
    if (c, word) in RARE_SUPPORT_SPELLINGS:
        title = "risk of an unwanted event"
    qualifier = " (rare recognition spelling; usually kana)" if (c, word) in RARE_SUPPORT_SPELLINGS else ""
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
        "蛮勇": ("https://www.kanjipedia.jp/kotoba/0005783900", "Short model clause"),
        "衷心": ("https://www.kanjipedia.jp/kotoba/0004747700", "Short model clause"),
        "褐色": ("https://www.kanjipedia.jp/kotoba/0000980400", "Separate historical color word"),
        "折衷": ("https://www.kanjipedia.jp/kanji/0003987900", "Dividing sense of 折"),
    }
    if word in links:
        url, label = links[word]
        out[f"words/{word}.md"] += f"{label}: [Kanjipedia]({url}).\n"

edit("words/いじめる.md",
     "The usual spelling is hiragana. 苛める and 虐める are dictionary spellings, but neither is needed to use this word.",
     "The usual spelling is hiragana. 苛める and 虐める are dictionary spellings, but neither is needed to use this word. "
     "In 虐める, [虐](../kanji/虐.md) writes いじ and める remains kana; "
     "this recognition spelling does not replace the usual kana form.")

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

assert len(support) == 19 and len(supplementary) == 13
assert len(dispositions) == 25
assert len({(row["kanji"], row["article"]) for row in all_mappings}) == 32
for row in all_mappings:
    c, name = row["kanji"], row["article"]
    assert f"(../kanji/{c}.md)" in read(name), (c, name)
    assert f"(../{name})" in read(f"kanji/{c}.md"), (c, name)
    assert not row["newArticle"] or "jlpt:" not in read(name).split("---", 2)[1]

membership = {
    "schemaVersion": 1, "batch": "190", "selectionBase": BASE, "baseCommit": BASE,
    "membership": MEMBERS, "members": [{"kanji": c, "sourceRow": frozen[c]["sourceRow"]} for c in MEMBERS],
}

ledger = {
    "schemaVersion": 1, "batch": "190", "governingIssue": 60, "base": BASE,
    "baseCommit": BASE, "selectionBase": BASE, "members": MEMBERS, "membership": MEMBERS,
    "drafted": MEMBERS, "runtimePublished": False, "status": "unreviewed draft",
    "selectionReason": "Next ten absent Joyo rows after the verified B189 receipt; no name-use or out-of-scope constituents added.",
    "supportMappings": support, "supplementaryMappings": supplementary,
    "requiredReciprocalPairs": [[row["kanji"], row["article"]] for row in all_mappings],
    "changedReusedPassages": changes, "reusedDistractorChanges": {},
    "wordQuizAudit": {
        "directExclusions": [{"word": word, "exclude": value[6]} for word, value in words.items()],
        "evidence": "Actual comparison articles and complete families support direct protections for aquatic-growth, mistreatment, captivity, fear/risk, balance, decline, blending, feelings and brown-color overlaps. Direct protections are not unrestricted Japanese substitution rules. The preliminary in-memory reading probe covers18 targets and1800 sampled draws; final rendered-tree proofs and independent review remain pending.",
    },
    "kanjiQuizAudit": {"directExclusions": [{"kanji": c, "exclude": value[2]} for c, value in cards.items()]},
    "dictionaryPackets": [{"selection": "batch-190-jmdict-selection.json", "xml": "batch-190-jmdict.xml"}],
    "readingDispositions": dispositions, "curatedProjection": projections, "quizAudit": quiz_labels,
    "sources": {
        "dictionaryPin": "continuation-20261201-inputs.json",
        "dictionaryChecks": "All175 complete families inspected in seven initial parts and three expansion parts. The metadata supplement added no family: 封建 was already in the inspected packet. All69 inventoried baseline kanji were read completely, plus 行 for its phonetic-component link and 日/口 for the reading-safe small-shape comparisons. All13 supplementary mapped kanji and the retained kanaいじめる article were inspected, together with actual linked/excluded comparison articles. This is author inspection, not independent review.",
        "externalEvidence": "batch-190-external-evidence.json",
        "strokeEvidence": "batch-190-stroke-evidence.json",
        "priorityDecision": "news2/spec2 qualify under issue60 comment7112026459. All18 new primary spellings have qualifying tags; no JLPT level is inferred. The exact虞 scan has zero qualifying target spellings. Only its explicitly rare alternate mapping uses the disclosed exception, with sense2, no transferred priority tags, and the ordinary kana recommendation preserved.",
        "priorityExceptions": PRIORITY_EXCEPTIONS,
        "readingSafetyAdditions": {
            "虐": ["いじ.める"],
            "褐": ["カチ", "かち", "かつ", "かちん"],
        },
        "readingSafetyEvidence": {
            "all": "Actual character headers plus complete pinned families supply supplementary safety inventories without changing frozen metadata.",
            "虐": "虐める1195140 writesいじ with虐; める remains kana. The retained primary article staysいじめる with an empty kanji array.",
            "虜": "1585420/とりこ covers captivity and enthrallment;2845719/りょ is a separate archaic word. 屠戮2843210/とりく does not establish a虜 spelling. ロ remains sourced character recognition.",
            "虞": "1236660 primary恐れ teaches senses1–2. The rare虞 mapping selects only sense2, risk, usually kana. Kanjipedia independently verifiesおそれ. Seven verbal readings remain frozen source-only metadata without invented models.",
            "蛮": "The actual Kanjipedia lexical page verifies蛮/えびす; separate夷/戎 and Ebisu-deity families do not transfer their spellings or identities.",
            "褐": "1208800/かっしょく is brown.2723690 preservesかちいろ/かついろ/かちんいろ for separate dark indigo, and2842922 preserves bare褐 readingsかち/かつ/かちん with its own senses. Actual lexical entries distinguish the color words and identifyカチ as go-on.",
        },
        "reuseDecisions": {
            "いじめる": "Primary spelling,いじめる,N4 and empty kanji array are unchanged. Only the explicit虐める recognition link is added; no duplicate article or priority-tag transfer.",
            "恐れ": "One primary article, not a duplicate虞 word file. The primary spelling maps恐 to both taught senses; the explicit rare虞 mapping uses sense2 only.",
            "directPairs": "Read actual English labels and ordinary secondary senses. Protect direct ambiguity without treating exclusions as a transitive topic clique.",
            "formation": "Cited Kanjipedia accounts remain distinct from modern-shape mnemonics. Older alternatives for藻 are preserved; simplified forms do not receive invented modern phonetic fields.",
            "hashConventions": "Raw Git bytes and normalized manifest hashes are distinct; inherited CRLF and final newlines are preserved.",
            "fontScope": "Do not copy the rare historical glyphs U+F936,U+470C,U+FA60 from source pages. Android#147 font work remains owner-directed after N1 completion.",
        },
        "authorCorrections": external["authorCorrections"],
    },
    "accounting": {
        "frozenPendingRecords": 1228, "publishedPendingRecordsWithCards": 918, "publishedN1Additions": 912,
        "n2Placements": 6, "undelivered": 310, "localUnreviewedDrafts": 10, "notStarted": 300,
        "overallN1TaskComplete": False,
    },
    "limits": [
        "Unpublished, unreviewed draft; not native-speaker, phone or Android acceptance.",
        "Frozen虜/とりく and seven虞 verbal readings have no verified written model here; absence of evidence is not invalidity.",
        "Final quiz proofs and independent reviews are pending; the preliminary Python-port probe is not native execution.",
        "Android#147 remains separate. Package limits, not legacy ZIP aggregates, are hard gates.",
    ],
}

ledger["sources"]["characterEntries"] = character_entries

out["docs/n1-sources/batch-190-membership.json"] = dump(membership)
out["docs/n1-sources/batch-190-progress.json"] = dump(ledger)
out["docs/n1-sources/batch-190-jmdict-selection.json"] = dump(selection)
out["docs/n1-sources/batch-190-external-evidence.json"] = (FILES / "b190-external-observations.json").read_text("utf-8")
out["docs/n1-sources/batch-190-stroke-evidence.json"] = dump(stroke_rows)
binary = {"docs/n1-sources/batch-190-jmdict.xml": packet}
for row in stroke_rows:
    payload = (EVIDENCE / "final" / "strokes" / f"{row['kanji']}.json").read_bytes()
    assert hashlib.sha256(payload).hexdigest() == row["runtimeSha256"]
    binary[f"strokes/{row['kanji']}.json"] = payload
if previous:
    assert set(out) | set(binary) | {"manifest.json"} == set(previous["files"])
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
    "batch": 190, "kanji": 10, "newWords": 18, "reusedWords": 1,
    "changedReusedArticles": len(old), "reciprocalPairs": len(all_mappings),
    "readingRows": len(dispositions),
    "selectedRows": sum(row["selected"] for row in dispositions),
    "offeredKeys": sum(len(row["onKeys"]) + len(row["kunKeys"]) for row in projections),
    "completeFamilies": len(families), "publication": False,
    "retireAfterRender": [],
}))
