"""Render the bounded B201 draft from its exact accepted base."""
from pathlib import Path
import hashlib
import json
import re
import subprocess
import sys
import xml.etree.ElementTree as ET

import yaml
from b201_content import (
    ADDITIONAL_IDS, BASE, CARD_EXTRA_FORMS, COMMON_EXTRA, MEMBERS, ORIGINS,
    PRIORITY_EXCEPTIONS, REUSES, ROW_DISPLAY, ROW_NOTES, SUPPORT_SENSES,
    SUPPORT_SPELLINGS, WORD_EXTRA_FORMS, cards, words,
)

ROOT = Path.cwd()
FILES = Path(__file__).parent
EVIDENCE = FILES / "b201-evidence" / "author-labels"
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
    capture = json.loads((FILES / f"b201-author-draft-{sys.argv[2]}.json").read_bytes())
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


assert len(absent) == 200
assert MEMBERS == [row["kanji"] for row in absent if int(row["metadata"]["grade"]) <= 8][:5]
assert len(words) == 8 and set(REUSES) == {"上がる", "御霊", "きれい"}
candidates = json.loads((FILES / "b201-candidates.json").read_bytes())
assert candidates["baseCommit"] == BASE and candidates["members"] == MEMBERS
assert candidates["dictionarySha256"] == "b73d8e46647f8183fa92ebe419f016b278223fb4db2b7458edfffc2bb0a86417"
selection = json.loads((EVIDENCE / "selection.json").read_bytes())
packet = (EVIDENCE / "families.xml").read_bytes()
assert hashlib.sha256(packet).hexdigest() == selection["packetSha256"]
families = {e.findtext("ent_seq"): e for e in ET.fromstring(packet)}
assert list(families) == selection["entryIds"] and len(families) == 71
assert selection["batch"] == "201" and selection["baseCommit"] == BASE
assert len(selection["inspection"]["knownCompleteFamiliesRead"]) == 192
assert not selection["inspection"]["pendingEntryIds"]
assert selection["inspection"]["completeFamiliesRead"] == 71
assert selection["inspection"]["completeAuthorFamiliesInspectedAcrossPackets"] == 192
original_capture = EVIDENCE.parent / "candidate-selection.json"
assert json.loads(original_capture.read_bytes())["batch"] == "199"
assert hashlib.sha256(original_capture.read_bytes()).hexdigest() == selection["captureLabelClarification"]["originalSha256"]
assert selection["captureLabelClarification"]["actualBatch"] == "201"
character_entries = {}
for c, row in json.loads((EVIDENCE.parent / "kanjipedia-readings.json").read_bytes()).items():
    filename = "https_www_kanjipedia_jp_kanji_" + row["url"].rsplit("/", 1)[1] + ".html"
    payload = (EVIDENCE.parent / "kanjipedia-cache" / filename).read_bytes()
    character_entries[c] = dict(
        row, readings=row["on"] + row["kun"], additionalOutsideTable=row["outside"],
        strokes=frozen[c]["metadata"]["strokes"], responseSha256=hashlib.sha256(payload).hexdigest(),
        inspection="Actual entry heading, readings, meanings and formation text read. Frozen metadata remains separate.")
character_entries["騰"]["inspectedEmbeddedImages"] = [
    {
        "imageId": image,
        "sha256": hashlib.sha256((EVIDENCE.parent / f"origin-{image}.png").read_bytes()).hexdigest(),
        "enlargedSha256": hashlib.sha256((EVIDENCE.parent / f"origin-{image}-zoom.png").read_bytes()).hexdigest(),
        "observation": "The original image and its nearest-neighbor enlargement were viewed. It is a historical sound-element shape; no exact modern Unicode identification is inferred.",
    }
    for image in ("2316", "3549")
]
word_entries = json.loads((EVIDENCE / "word-source-inspection.json").read_bytes())
assert len(word_entries) == 12
for row in word_entries:
    folder = "linked-words" if row["dictionary"] == "Kanjipedia word entry" else "usage"
    raw = (EVIDENCE.parent / folder / (row["form"] + ".html")).read_bytes()
    assert hashlib.sha256(raw).hexdigest() == row["responseSha256"], row["form"]
external = {
    "schemaVersion": 1, "batch": "201", "baseCommit": BASE,
    "characterEntries": character_entries,
    "formationNotes": {c: row[2] for c, row in ORIGINS.items()},
    "wordEntries": word_entries,
    "captureLabelClarification": selection["captureLabelClarification"],
    "authorCorrections": json.loads((EVIDENCE / "rulings.json").read_bytes()),
    "limits": [
        "Attributed paraphrases, short source phrases, citations and hashes only; no proprietary dictionary pages published.",
        "Examples illustrate inspected senses/constructions; they are not claimed corpus quotations or native-speaker attestations.",
        "The exact prepared-text and HTML inspection extents are recorded per entry; bounded reads are not whole-page or encyclopedia inspection.",
        "No Android handset, native-speaker, font-coverage or public-delivery acceptance.",
    ],
}
curation_probe = json.loads((FILES / "b201-padding-probe.json").read_bytes())
red_report = (FILES / "b201-curation-red.txt").read_text("utf-8")
assert "FAILED (failures=2)" in red_report
assert curation_probe["before"]["distractors"] == ["床", "磨", "摩"]
assert "お" in curation_probe["before"]["reachable"]
chosen_probe = next(row for row in curation_probe["probes"]
                    if row["distractors"] == cards["麻"][1])
assert not chosen_probe["stillDrawable"]
external["curationCorrection"] = {
    "before": ["床", "磨", "摩"], "after": cards["麻"][1],
    "reason": "磨 and 摩 are an existing excluded pair. None of the original curated cards belongs to Starter, allowing the old 麻 reading お from one borrowed 汚 holder. Replacing 摩 with the visually relevant Starter card 木 removes the pair conflict and constrains fallback in this supported padded pool.",
    "redRegressionFailures": 2,
    "redRegressionSha256": hashlib.sha256((FILES / "b201-curation-red.txt").read_bytes()).hexdigest(),
    "regressionScriptSha256": hashlib.sha256((FILES / "b201_curation_regression.py").read_bytes()).hexdigest(),
    "counterfactualProbeSha256": hashlib.sha256((FILES / "b201-padding-probe.json").read_bytes()).hexdigest(),
    "limits": "The captured probe is an in-memory reading-selector model, not an installed Android run. Exact refreshed-tree checks follow; arbitrary partial pools are not certified.",
}
label_rulings = json.loads((FILES / "b201-author-label-rulings.json").read_bytes())
label_red = (FILES / "b201-label-guards-red.txt").read_text("utf-8")
assert "FAILED (failures=39)" in label_red and "\nERROR:" not in label_red
external["labelFollowup"] = {
    "rulings": label_rulings,
    "additionalDirectPairs": len(label_rulings["additionalDirectPairs"]),
    "redFailingSubtests": 39,
    "redRegressionSha256": hashlib.sha256((FILES / "b201-label-guards-red.txt").read_bytes()).hexdigest(),
    "regressionScriptSha256": hashlib.sha256((FILES / "b201_label_guard_regression.py").read_bytes()).hexdigest(),
    "followupInventorySha256": hashlib.sha256((FILES / "b201-label-followup" / "inventory.json").read_bytes()).hexdigest(),
    "limits": "Initial missing guards reproduced in both target roles and a third-target partial pool. Final bounded checks are bound separately below; passing guards do not establish linguistic or installed-device approval.",
}
final_native = json.loads((FILES / "b201-native-guards" / "green-labels" / "report.json").read_bytes())
native_delta = json.loads((FILES / "b201-native-guards" / "red-incremental-labels" / "report.json").read_bytes())
assert final_native["exitCode"] == 0 and final_native["contentVersion"] == "41929426ecf19223"
assert native_delta["redTotalSummarizedFailures"] == 56 and native_delta["greenTotalSummarizedFailures"] == 0
assert "\nOK\n" in (FILES / "b201-label-guards-green.txt").read_text("utf-8")
external["labelFollowup"]["finalChecks"] = {
    "contentVersion": final_native["contentVersion"],
    "nativeCases": 40, "nativeWords": 5786, "nativeTargets": 32,
    "partialDrawsPerNativeRun": 2560, "fullPoolDrawsPerNativeRun": 1024,
    "incrementalRedSummarizedFailures": 56, "incrementalRedPartialDrawsWithPair": 832,
    "greenSummarizedFailures": 0, "pythonFocusedTests": 2,
    "additionalDirectCases": 13, "existingDirectCasesPreserved": 27,
    "proofHashes": {
        name: hashlib.sha256((FILES / name).read_bytes()).hexdigest()
        for name in (
            "b201-label-guards-green.txt", "b201-meaning-regressions.json",
            "b201-meaning-followup-labels.json", "b201-unguarded-meaning-labels.json",
            "b201-native-guards/green-labels/report.json",
            "b201-native-guards/red-incremental-labels/report.json",
            "b201-final-author-delta.json", "b201-native-source-binding.json",
        )
    },
    "redScope": "Preserved actual uncommitted curation input checked against all forty final native cases. Fifty-two partial summary rows account for 832 unsafe draws; four full-pool hits give 56 summarized failures. The separate earlier 306-failure unguarded fixture is preserved, not reclassified.",
}
stroke_rows = json.loads((EVIDENCE.parent / "stroke-evidence.json").read_bytes())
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
    exception = None
    if word in words:
        assert not flags and not read_row.findall("re_inf")
        assert read_row.find("re_nokanji") is None
        if not tags:
            exception = PRIORITY_EXCEPTIONS.get(word)
            assert exception and all(
                exception.get(field) == value
                for field, value in (("entryId", eid), ("spelling", spelling), ("reading", reading))
            ), (word, "No exact priority exception")
    row = {
        "kanji": c, "article": f"words/{word}.md", "newArticle": word in words,
        "primaryReading": reading, "entryIds": [eid], "senseNumbers": senses,
        "priorityTags": tags, "readingPriorityTags": [node.text for node in read_row.findall("re_pri")],
    }
    if exception:
        row["priorityException"] = dict(exception)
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
    links = lexical_links([word])
    if links:
        out[f"words/{word}.md"] += "Additional dictionary evidence: " + "; ".join(links) + ".\n"


edit("words/上がる.md",
     "Use 上がる for あがる; the spelling 上る can instead lead learners to the separate reading のぼる.",
     "Use 上がる for あがる; the spelling 上る can instead lead learners to the separate reading のぼる.\n\n"
     "騰がる (あがる) is a rare spelling in the price-rise part of this dictionary family. "
     "[騰](../kanji/騰.md) writes あ here, and がる remains kana. "
     "This does not make 騰がる a replacement in every use, such as going upstairs or rain stopping.")
edit("words/上がる.md",
     "Dictionary: [JMdict](https://www.edrdg.org/wiki/index.php/JMdict-EDICT_Dictionary_Project), entry 1352290.",
     "Dictionary: [JMdict](https://www.edrdg.org/wiki/index.php/JMdict-EDICT_Dictionary_Project), entry 1352290.\n"
     "Alternate-spelling evidence: [Kanjipedia, 騰がる](https://www.kanjipedia.jp/kotoba/0005250100).")
edit("words/御霊.md",
     "御魂 is another spelling in the deceased-spirit family;",
     "In the alternate spelling 御魂, [魂](../kanji/魂.md) supplies たま. "
     "御魂 belongs to the deceased-spirit family;")
edit("words/きれい.md",
     "The word is also written 綺麗. The kana spelling is common",
     "The word is also written 綺麗. [麗](../kanji/麗.md) supplies レイ here and relates to beauty. "
     "The kana spelling is common")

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
                row_kind = kind + ", source-only"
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
        "## Readings\n\n"
        + ("**Source-only** means for recognition, not quiz practice on this card.\n\n" if source_only else "")
        + "| Reading | Type | Typical words |\n| --- | --- | --- |\n"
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

for word in list(words) + list(REUSES):
    primary = metadata(f"words/{word}.md")["word"]
    spellings = [primary] + ([REUSES[word]["spelling"]] if word in REUSES else [])
    constituents = list(dict.fromkeys(re.findall("[一-鿿]", "".join(spellings))))
    reuse = REUSES.get(word, {})
    if "mappedKanji" in reuse:
        missing_alias = set(reuse["unavailableAliasConstituents"])
        assert word == "きれい" and primary == "きれい"
        assert metadata(f"words/{word}.md")["kanji"] == []
        assert set(constituents) == set(reuse["mappedKanji"]) | missing_alias
        assert missing_alias == {"綺"} and all(
            not (ROOT / "kanji" / (c + ".md")).exists() for c in missing_alias
        )
        constituents = reuse["mappedKanji"]
    for c in constituents:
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



assert len(support) == 11 and len(supplementary) == 9, (len(support), len(supplementary))
assert len(dispositions) == 13 and sum(row["selected"] for row in dispositions) == 8
assert len({(row["kanji"], row["article"]) for row in all_mappings}) == 20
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


inspection = json.loads((EVIDENCE / "baseline-inspection.json").read_bytes())
inspected = {row["path"]: row for row in inspection["files"] + inspection["pendingCompleteReads"]}

assert len(inspection["files"]) == 107
assert not inspection["pendingCompleteReads"] and len(inspected) == 107
wood_bytes = git("show", BASE + ":kanji/木.md")
assert wood_bytes.decode("utf-8").replace("\r\n", "\n") == (ROOT / "kanji" / "木.md").read_text("utf-8")
assert "kanji/木.md" not in inspected
inspected["kanji/木.md"] = {
    "path": "kanji/木.md", "gitBytesSha256": hashlib.sha256(wood_bytes).hexdigest(),
    "lines": len(wood_bytes.decode("utf-8").splitlines()),
}
assert len(inspected) == 108
followup_inventory = json.loads((FILES / "b201-label-followup" / "inventory.json").read_bytes())
assert len(followup_inventory["articles"]) == 14
for row in followup_inventory["articles"]:
    assert row["path"] not in inspected
    assert hashlib.sha256(git("show", BASE + ":" + row["path"])).hexdigest() == row["gitBytesSha256"]
    inspected[row["path"]] = row
assert len(inspected) == 122
inspection_method = inspection["inspectionMethod"] + " Additional complete 木 card inspected for the curation correction, then fourteen complete label-followup counterparts read in two parts; exact base bytes bound here. The original 107-article inspection record is unchanged."
needed = {f"kanji/{c}.md" for row in cards.values() for c in row[1] + row[2] if c not in MEMBERS}
texts = [row[7] for row in words.values()]
texts += [" ".join(row[4:7]) + " ".join(v[0] for v in row[7].values()) for row in cards.values()]
texts += [row[2] for row in ORIGINS.values()]
needed.update(f"kanji/{c}.md" for text in texts for c in re.findall(r"@([一-鿿])", text) if c not in MEMBERS)
needed.update(f"words/{w}.md" for text in texts for w in re.findall(r"&([ぁ-ヿ一-鿿]+)", text) if w not in words)
needed.update(f"words/{w}.md" for row in words.values() for w in row[6] if w not in words)
needed.update(f"kanji/{row['kanji']}.md" for row in supplementary)
needed.update(old)
assert needed <= inspected.keys(), sorted(needed - inspected.keys())
for name, row in inspected.items():
    assert hashlib.sha256(git("show", BASE + ":" + name)).hexdigest() == row["gitBytesSha256"], name
membership = {
    "schemaVersion": 1, "batch": "201", "selectionBase": BASE, "baseCommit": BASE,
    "membership": MEMBERS, "members": [{"kanji": c, "sourceRow": frozen[c]["sourceRow"]} for c in MEMBERS],
}

ledger = {
    "schemaVersion": 1, "batch": "201", "governingIssue": 60, "base": BASE,
    "baseCommit": BASE, "selectionBase": BASE, "members": MEMBERS, "membership": MEMBERS,
    "drafted": MEMBERS, "runtimePublished": False, "status": "unreviewed draft",
    "selectionReason": "Final five absent frozen Joyo rows after the independently accepted B200 boundary. Keep this final-Joyo batch separate from the 195 name-use rows; no out-of-scope constituents added.",
    "continuationCheckpoint": {
        "url": "https://github.com/stop-cran/learning-japanese/issues/60#issuecomment-7436582701",
        "acceptedN1Boundary": BASE,
        "acceptedContentBoundary": "c8f5e70646dfe1a6bdab4a545e7077731e171ff5",
        "receiptSha256": "62a29fd4c15fa14c58b9d39f2ea27153b6c486fe9388a1157e0527844b441425",
        "selectionProofSha256": hashlib.sha256((FILES / "b201-selection-proof.json").read_bytes()).hexdigest(),
        "scope": "The accepted B200 content and receipt, including the #73 erratum, are ancestors. No B200 teaching is regenerated.",
    },
    "supportMappings": support, "supplementaryMappings": supplementary,
    "requiredReciprocalPairs": [[row["kanji"], row["article"]] for row in all_mappings],
    "changedReusedPassages": changes, "reusedDistractorChanges": {},
    "wordQuizAudit": {
        "directExclusions": [{"word": word, "exclude": row[6]} for word, row in words.items()],
        "evidence": "Actual complete counterpart articles and applicable complete dictionary families inspected. These are direct pairs, not transitive cliques. Exact rendered-tree label, option and partial-pool proofs remain pending.",
        "scopeNotes": [
            "Forty direct guards use displayed titles and applicable senses, not transitive closure. Exact-tree label, Python partial-pool and extracted-JVM checks are complete in their recorded bounded scopes; independent linguistic adjudication is still pending.",
            "高騰/沸騰 has a verified ordinary soaring-price overlap, despite different primary labels. Upward-price change also overlaps the applicable 上がる and 増加 uses.",
            "沸騰's boiling meaning overlaps the short boiling labels on 沸く/沸かす/煮る/煮える. The articles still distinguish transitivity, food cooking and merely warming water.",
            "骨髄's separate heart-depth sense remains unflagged. Do not treat its obsolete main-point sense as proof of unrestricted modern synonymy with every core word.",
            "真髄/魂/精神/心 and related spirit labels need sense-local comparisons; a spiritual entity and someone's mental state are not universally interchangeable.",
            "魂/たま concerns a visible kana answer that can represent the soul reading, not equivalence with the stored occasional-word identity.",
            "麻 has broad fibre/textile meanings but is not every kind of plant or cloth. Its obsolete お reading does not merge it with the respectful-prefix article.",
            "麻酔 is a medical noun; ordinary sleep is not offered as an equivalent. Local anesthesia does not require loss of consciousness.",
        ],
    },
    "kanjiQuizAudit": {"directExclusions": [{"kanji": c, "exclude": row[2]} for c, row in cards.items()]},
    "dictionaryPackets": [{"selection": "batch-201-jmdict-selection.json", "xml": "batch-201-jmdict.xml"}],
    "readingDispositions": dispositions, "curatedProjection": projections, "quizAudit": quiz_labels,
    "sources": {
        "dictionaryPin": "continuation-20261201-inputs.json", "dictionaryChecks": selection["inspection"],
        "baselineKanjiInspected": sorted(Path(p).stem for p in inspected if p.startswith("kanji/")),
        "baselineWordsInspected": sorted(Path(p).stem for p in inspected if p.startswith("words/")),
        "baselineCurrentlyRequired": sorted(needed),
        "baselineInspectionHashes": {p: row["gitBytesSha256"] for p, row in sorted(inspected.items())},
        "baselineInspectionMethod": inspection_method,
        "externalEvidence": "batch-201-external-evidence.json",
        "strokeEvidence": "batch-201-stroke-evidence.json", "characterEntries": character_entries,
        "priorityExceptions": PRIORITY_EXCEPTIONS,
        "priorityDecision": "All eight new primary spellings have their own qualifying priority tags. 霊魂 has news2; news2/spec2 qualify under issue 60 comment 7112026459. No priority exception or inferred word JLPT.",
        "readingSafetyAdditions": {
            c: list(dict.fromkeys(row["outside"]))
            for c, row in character_entries.items()
        },
        "supplementalWordReadings": {},
        "reuseDecisions": {
            "上がる": "1352290/あがる, price sense 6: retain the ordinary identity, N4 level, full header and unrelated uses. Add the rare 騰がる writing and actual あ + がる allocation as recognition only.",
            "御霊": "1694870/みたま: retain the primary writing and both taught senses. 御魂 supports 魂/たま only in sense 1; the Christian sense remains restricted to 御霊. The retained 御 mapping uses the canonical 御霊 spelling.",
            "きれい": "1591900/きれい: retain kana filename, primary word, N5 level and empty kanji array. Add the verified 麗/レイ link in 綺麗. This is not a new 綺麗 article; absent 綺 is explicitly outside the mapped alias constituents.",
            "たま": "2068840/たま means occasional. It is not the 1579170 soul identity, even though a visible kana answer たま can represent that reading.",
            "お": "The current respectful prefix is not the outdated 麻 reading in 1524290. No metadata or identity merge.",
            "脳": "The ordinary のう article is not the archaic なずき entry spelled 脳/髄.",
            "麻婆": "2871629/マーボー has qualifying spec2 and available constituents. Not selected as a new article in this bounded batch; this is a usefulness/borrowing-scope decision, not a missing-source claim.",
            "metadata": "Preserve all inherited headers, easier levels, readings, titles, stable filenames and exclusions. Existing supplementary cards receive only recorded backlinks/source lines.",
            "fontScope": "Do not import the supplementary-plane 麻 formation glyph or invent Unicode identities for 騰's source images. Android #147 remains separate and deferred.",
        },
        "supportSelection": {"selected": list(words), "reused": list(REUSES)},
        "authorCorrections": external["authorCorrections"],
    },
    "accounting": {
        "frozenPendingRecords": 1228, "publishedPendingRecordsWithCards": 1028,
        "publishedN1Additions": 1022, "n2Placements": 6, "undelivered": 200,
        "localUnreviewedDrafts": 5, "notStarted": 195, "overallN1TaskComplete": False,
    },
    "limits": [
        "Unpublished author draft; serial independent facet reviews and reconciliation pending.",
        "Thirteen frozen reading rows retained: eight selected, five source-only; eight distinct offered keys. Unselected does not mean invalid.",
        "Author meaning/reading/reverse, manifest, budget and viewport checks are complete in their recorded bounded scopes. Candidate-package checks, independent reviews and public delivery remain separate gates.",
        "No native-speaker, Android/phone or font acceptance claimed.",
    ],
}
out["docs/n1-sources/batch-201-membership.json"] = dump(membership)
out["docs/n1-sources/batch-201-progress.json"] = dump(ledger)
out["docs/n1-sources/batch-201-jmdict-selection.json"] = dump(selection)
out["docs/n1-sources/batch-201-external-evidence.json"] = dump(external)
out["docs/n1-sources/batch-201-stroke-evidence.json"] = dump(stroke_rows)
binary = {"docs/n1-sources/batch-201-jmdict.xml": packet}
for row in stroke_rows:
    payload = (EVIDENCE.parent / "strokes" / f"{row['kanji']}.json").read_bytes()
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
    "batch": 201, "kanji": len(MEMBERS), "newWords": len(words), "reusedWords": len(REUSES),
    "changedReusedArticles": len(old), "reciprocalPairs": len(all_mappings),
    "readingRows": len(dispositions), "selectedRows": sum(row["selected"] for row in dispositions),
    "offeredKeys": sum(len(row["onKeys"]) + len(row["kunKeys"]) for row in projections),
    "completeFamilies": len(families), "publication": False,
}))
