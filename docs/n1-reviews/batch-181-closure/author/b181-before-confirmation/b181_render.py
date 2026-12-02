"""Render one bounded B181 draft from the exact clean accepted base."""
from pathlib import Path
import hashlib
import json
import re
import subprocess
import sys
import xml.etree.ElementTree as ET

import yaml
from b181_content import (
    ADDITIONAL_IDS, BASE, COMMON_EXTRA, MEMBERS, REUSES, ROW_NOTES, SUPPORT_SPELLINGS, cards, words,
)

ROOT = Path.cwd()
FILES = Path(__file__).parent
EVIDENCE = FILES / "b181-evidence"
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
if sys.argv[1:] == ["--replace-original-draft"]:
    previous = json.loads((FILES / "b181-original-author-draft" / "binding.json").read_bytes())
    assert previous["baseCommit"] == BASE
    names = set(git("-c", "core.quotepath=false", "ls-files", "-m", "-o", "--exclude-standard").decode("utf-8").splitlines())
    assert names == set(previous["files"])
    for name, digest in previous["files"].items():
        assert hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == digest, name
else:
    assert not sys.argv[1:]
    assert not git("status", "--porcelain"), "Render requires the clean accepted base"
index = json.loads((SOURCE / "source-index.json").read_bytes())
frozen = {row["kanji"]: row for row in index}
baseline_kanji = set(git("-c", "core.quotepath=false", "ls-tree", "-r", "--name-only", BASE, "--", "kanji").decode("utf-8").splitlines())
absent = [row for row in index if row["article"] not in baseline_kanji]
assert len(absent) == 400
assert MEMBERS == [row["kanji"] for row in absent if int(row["metadata"]["grade"]) <= 8][:10]
assert len(words) == 15 and len(REUSES) == 5
selection = json.loads((EVIDENCE / "final" / "selection.json").read_bytes())
packet = (EVIDENCE / "final" / "families.xml").read_bytes()
families = {entry.findtext("ent_seq"): entry for entry in ET.fromstring(packet)}
assert list(families) == selection["entryIds"] and len(families) == 157
selection["inspection"] = {
    "completeFamiliesRead": 157, "initialPartsFullyRead": 6, "expansionPartsFullyRead": 3,
    "limits": "Full pinned family inspection, not proof of frequency, invented collocation naturalness, or native acceptance.",
}
selection["limits"] = (
    "All 157 complete families inspected, including restrictions and sense-local flags. "
    "Exact-query no-matches are not assertions of nonexistence; Kanjipedia independently verifies 猟り."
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


def mapping(c, word):
    reading, eid, senses, _ = info(word)
    entry = families[eid]
    spelling = SUPPORT_SPELLINGS.get((c, word), REUSES[word]["spelling"] if word in REUSES and c in MEMBERS else word)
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
                   recognitionOnly=word in {"尚", "玉", "算盤"})
        if flags:
            row["spellingFlags"] = flags
        if word in words:
            row["primarySpellingPriorityTags"] = primary_tags
            row["spellingRationale"] = "The tagged primary spelling 狩場 is the article identity. Its shared-sense variant 狩り場 explicitly shows the kana boundary for the selected か.り row; the variant itself has no priority tag."
    key = (c, row["article"])
    if key in mapped:
        assert mapped[key] == row
    else:
        mapped[key] = row
    return row


def word_cell(c, word):
    reading, _, _, title = info(word)
    spelling = SUPPORT_SPELLINGS.get((c, word), REUSES[word]["spelling"] if word in REUSES and c in MEMBERS else word)
    qualifier = " (rare recognition spelling)" if REUSES.get(word, {}).get("rare") else ""
    return f"[{spelling}](../words/{word}.md) {reading} — {title}{qualifier}"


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

edit("words/さわやか.md",
     "爽やか is the kanji spelling of the same word, さわやか.",
     "爽やか is the kanji spelling of the same word, さわやか. [爽](../kanji/爽.md) writes さわ; やか remains kana.")
edit("words/尚.md",
     "Both なお and 尚 can represent the word taught here.",
     "Both なお and 尚 can represent the word taught here. JMdict also records [猶](../kanji/猶.md) (なお) in this family; recognizing that alternative does not require changing either example.")
edit("words/得る.md",
     "The same spelling covers both readings, so a kanji-only sentence may not resolve the reading by itself.",
     "The same spelling covers both readings, so a kanji-only sentence may not resolve the reading by itself.\n\n"
     "[獲](../kanji/獲.md)る (える) is another spelling, particularly for catching game in the obtaining sense. "
     "The experience and cooperation examples keep 得る. A separate 獲る read とる also exists; "
     "neither alternate-word fact licenses writing the possibility auxiliary below as 獲る.")
edit("words/得る.md",
     "1454500, senses 1-2.",
     "1454500, senses 1-2; separate 獲る (とる) family 2854609.")
edit("words/玉.md",
     "balls in ordinary contexts. 珠 is another spelling associated with gems and beads.",
     "balls in ordinary contexts. [珠](../kanji/珠.md) is another spelling associated with gems and beads.")
edit("words/算盤.md",
     "JMdict also records rare 十露盤 and 珠盤; 十露盤 is marked ateji.",
     "JMdict also records rare 十露盤 and [珠](../kanji/珠.md)盤; 十露盤 is marked ateji.")
edit("words/算盤.md",
     "assign a new character-by-character reading to the kanji spellings.",
     "assign a new character-by-character reading to the kanji spellings. In particular, rare 珠盤 does not establish a general reading そろ for 珠.")
edit("words/漁師.md",
     "猟師 (りょうし) is a hunter, a different word with the same pronunciation.",
     "[猟師](猟師.md) (りょうし) is a hunter, a different word with the same pronunciation.")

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
                shown = "; ".join(cells)
                common.extend(cells)
                ids = sorted({eid for row in rows for eid in row["entryIds"]})
                note = ROW_NOTES.get((c, reading))
                if note:
                    shown += ". " + note
                if (c, reading) == ("狩", "か.る"):
                    ids.append("1328740")
                if (c, reading) == ("狩", "か.り"):
                    ids.append("1328710")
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
    if c == "獲":
        refs.update({"1588760", "2854609"})
    if c == "牲":
        refs.add("1830690")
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

edit("kanji/暑.md",
     "| ショ | on | 残暑 ざんしょ — late summer heat; lingering summer heat; no word article yet, not selected for questions here |",
     "| ショ | on, source-only here | [猛暑](../words/猛暑.md) もうしょ — intense summer heat; 残暑 ざんしょ — lingering late-summer heat. The earlier practice selection remains unchanged. |")
edit("kanji/暑.md",
     "Practice selects あつ.い, the reading with linked word articles.",
     "Practice retains its earlier あつ.い selection. The new linked 猛暑 article also supports recognition of ショ, without changing this card's practice metadata.")
edit("kanji/予.md",
     "Planning and predicting are related ways of looking ahead, not the same activity.",
     "Planning and predicting are related ways of looking ahead, not the same activity.\n\n"
     "In [猶予](../words/猶予.md) (ゆうよ), deferment or hesitation, 予 instead has a hesitation sense. "
     "[Kanjipedia, sense A3](https://www.kanjipedia.jp/kanji/0006906300) records that branch; "
     "the familiar 'beforehand' association does not explain every complete word.")
edit("kanji/監.md",
     "監獄 かんごく, prison, illustrates the place sense.",
     "[監獄](../words/監獄.md) かんごく, prison, illustrates the place sense.")

# Account for every actual primary and explicitly mapped alternate spelling,
# including the baseline constituents of the five reused word articles.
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

assert len(support) == 22 and len(supplementary) == 19
assert len(dispositions) == 24
assert len({(row["kanji"], row["article"]) for row in all_mappings}) == 41
for row in all_mappings:
    c, name = row["kanji"], row["article"]
    assert f"(../kanji/{c}.md)" in read(name), (c, name)
    assert f"(../{name})" in read(f"kanji/{c}.md"), (c, name)
    assert not row["newArticle"] or "jlpt:" not in read(name).split("---", 2)[1]

membership = {
    "schemaVersion": 1, "batch": "181", "selectionBase": BASE, "baseCommit": BASE,
    "membership": MEMBERS, "members": [{"kanji": c, "sourceRow": frozen[c]["sourceRow"]} for c in MEMBERS],
}
ledger = {
    "schemaVersion": 1, "batch": "181", "governingIssue": 60, "base": BASE,
    "baseCommit": BASE, "selectionBase": BASE, "members": MEMBERS, "membership": MEMBERS,
    "drafted": MEMBERS, "runtimePublished": False, "status": "unreviewed draft",
    "selectionReason": "Next ten absent Joyo rows after the verified B180 receipt; no name-use or out-of-scope constituents added.",
    "supportMappings": support, "supplementaryMappings": supplementary,
    "requiredReciprocalPairs": [[row["kanji"], row["article"]] for row in all_mappings],
    "changedReusedPassages": changes,
    "wordQuizAudit": {
        "directExclusions": [{"word": word, "exclude": value[6]} for word, value in words.items()],
        "evidence": "Direct draft meaning comparisons from complete pinned families and actual articles; bounded option proofs and independent review pending.",
    },
    "kanjiQuizAudit": {"directExclusions": [{"kanji": c, "exclude": value[2]} for c, value in cards.items()]},
    "dictionaryPackets": [{"selection": "batch-181-jmdict-selection.json", "xml": "batch-181-jmdict.xml"}],
    "readingDispositions": dispositions, "curatedProjection": projections, "quizAudit": quiz_labels,
    "sources": {
        "dictionaryPin": "continuation-20261201-inputs.json", "characterEntries": character_entries,
        "dictionaryChecks": "All 157 complete families were read in six initial and three expansion parts, including restrictions and sense-local flags. Existing identities and levels are preserved. No-match exact queries do not prove nonexistence.",
        "externalEvidence": "batch-181-external-evidence.json", "strokeEvidence": "batch-181-stroke-evidence.json",
        "priorityDecision": "news2/spec2 qualify under issue #60 comment 7112026459; 潮干狩り uses news2 and 珠算 news2/spec2. New support articles have no JLPT level.",
        "reuseDecisions": {
            "kanaPrimary": "Reuse existing N2 さわやか for 爽やか; no duplicate article or changed kanji array.",
            "falseCandidates": "もう is adverb 1012480, not 猛 2081490; たま is occasional/infrequent 2068840, not 珠/玉 1240530.",
            "recognition": "尚/猶, 得る/獲る, 玉/珠 and rare 算盤/珠盤 preserve primary spellings, readings and levels. Search-only 余猶 supplies no support.",
            "existingCuration": "暑 keeps its earlier quiz arrays; obsolete no-linked-word wording is replaced now that 猛暑 supplies recognition support.",
            "huntingSupport": "The unpublished 狩り draft exposed がり as a generated wrong answer despite the attested suffix use. Tagged 狩場 replaces that article; its attested shared-sense spelling 狩り場 shows the か/り boundary, and the article explicitly explains 狩る/狩り/-狩り. 狩場 has spec1; no tag is transferred to 狩り場. The original draft and failed proof are preserved off runtime paths.",
        },
    },
    "accounting": {
        "frozenPendingRecords": 1228, "publishedPendingRecordsWithCards": 828, "publishedN1Additions": 822,
        "n2Placements": 6, "undelivered": 400, "localUnreviewedDrafts": 10, "notStarted": 390,
        "overallN1TaskComplete": False,
    },
    "limits": [
        "Unpublished, unreviewed draft; not native-speaker, phone or Android acceptance.",
        "The か.る and か.り rows share one offered stem; raw-row and question counts are not interchangeable.",
        "Current native meaning selector inspected at 3944f78a8a812e8e1c3ec5c3825eaf05dcbacab5, not executed.",
        "Android #147's existing rare-glyph compatibility gap remains separate. Package limits, not legacy ZIP aggregates, are hard gates.",
    ],
}
out["docs/n1-sources/batch-181-membership.json"] = dump(membership)
out["docs/n1-sources/batch-181-progress.json"] = dump(ledger)
out["docs/n1-sources/batch-181-jmdict-selection.json"] = dump(selection)
out["docs/n1-sources/batch-181-external-evidence.json"] = (EVIDENCE / "external-observations.json").read_text("utf-8")
out["docs/n1-sources/batch-181-stroke-evidence.json"] = dump(stroke_rows)
binary = {"docs/n1-sources/batch-181-jmdict.xml": packet}
for row in stroke_rows:
    payload = (EVIDENCE / "final" / "strokes" / f"{row['kanji']}.json").read_bytes()
    assert hashlib.sha256(payload).hexdigest() == row["runtimeSha256"]
    binary[f"strokes/{row['kanji']}.json"] = payload
for name in out:
    assert (previous and name in previous["files"]) or (name in old and (ROOT / name).read_text("utf-8") == old[name]) or not (ROOT / name).exists(), name
for name in binary:
    assert (previous and name in previous["files"]) or not (ROOT / name).exists(), name
if previous:
    retired = set(previous["files"]) - out.keys() - binary.keys() - {"manifest.json"}
    assert retired == {"words/狩り.md"}, retired
for name, text in out.items():
    crlf = name in old and b"\r\n" in git("show", BASE + ":" + name)
    (ROOT / name).write_bytes(text.replace("\n", "\r\n" if crlf else "\n").encode("utf-8"))
for name, payload in binary.items():
    (ROOT / name).write_bytes(payload)
print(dump({
    "batch": 181, "kanji": 10, "newWords": 15, "reusedWords": 5,
    "changedReusedArticles": len(old), "reciprocalPairs": len(all_mappings),
    "readingRows": len(dispositions),
    "selectedRows": sum(row["selected"] for row in dispositions),
    "offeredKeys": sum(len(row["onKeys"]) + len(row["kunKeys"]) for row in projections),
    "completeFamilies": len(families), "publication": False,
    "retireAfterRender": sorted(retired) if previous else [],
}))
