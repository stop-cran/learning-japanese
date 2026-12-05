"""Render the bounded B200 draft from its exact accepted base."""
from pathlib import Path
import hashlib
import json
import re
import subprocess
import sys
import xml.etree.ElementTree as ET

import yaml
from b200_content import (
    ADDITIONAL_IDS, BASE, CARD_EXTRA_FORMS, COMMON_EXTRA, MEMBERS, ORIGINS,
    PRIORITY_EXCEPTIONS, REUSES, ROW_DISPLAY, ROW_NOTES, SUPPORT_SENSES,
    SUPPORT_SPELLINGS, WORD_EXTRA_FORMS, cards, words,
)

ROOT = Path.cwd()
FILES = Path(__file__).parent
EVIDENCE = FILES / "b200-evidence" / "author-checked"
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
    capture = json.loads((FILES / f"b200-author-draft-{sys.argv[2]}.json").read_bytes())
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


assert len(absent) == 210
assert MEMBERS == [row["kanji"] for row in absent if int(row["metadata"]["grade"]) <= 8][:10]
assert len(words) == 16 and set(REUSES) == {"しきりに", "飢える"}
candidates = json.loads((FILES / "b200-candidates.json").read_bytes())
assert candidates["baseCommit"] == BASE and candidates["members"] == MEMBERS
assert candidates["dictionarySha256"] == "b73d8e46647f8183fa92ebe419f016b278223fb4db2b7458edfffc2bb0a86417"
selection = json.loads((EVIDENCE / "selection.json").read_bytes())
packet = (EVIDENCE / "families.xml").read_bytes()
assert hashlib.sha256(packet).hexdigest() == selection["packetSha256"]
families = {e.findtext("ent_seq"): e for e in ET.fromstring(packet)}
assert list(families) == selection["entryIds"] and len(families) == 165
assert selection["batch"] == "200" and selection["baseCommit"] == BASE
assert len(selection["inspection"]["knownCompleteFamiliesRead"]) == 272
assert not selection["inspection"]["pendingEntryIds"]
assert selection["inspection"]["completeFamiliesRead"] == 165
assert selection["inspection"]["completeAuthorFamiliesInspectedAcrossPackets"] == 272
original_capture = json.loads((EVIDENCE.parent / "candidate-selection.json").read_bytes())
assert original_capture["batch"] == "199" and original_capture["baseCommit"] == BASE
selection["captureLabelClarification"] = {
    "originalCapture": "candidate-selection.json",
    "originalSha256": hashlib.sha256((EVIDENCE.parent / "candidate-selection.json").read_bytes()).hexdigest(),
    "capturedLabel": "199", "actualBatch": "200",
    "explanation": "The original source-capture adapter changed b199/B199 path tokens but not the standalone batch label. Its B200 base, forms, families and hashes were correct. The original capture is preserved; this final selection explicitly uses batch 200.",
}
selection["limits"] = "Source-backed draft; independent review and rendered-tree verification pending."
character_entries = {}
for c, row in json.loads((EVIDENCE.parent / "kanjipedia-readings.json").read_bytes()).items():
    filename = "https_www_kanjipedia_jp_kanji_" + row["url"].rsplit("/", 1)[1] + ".html"
    payload = (EVIDENCE.parent / "kanjipedia-cache" / filename).read_bytes()
    character_entries[c] = dict(
        row, readings=row["on"] + row["kun"], additionalOutsideTable=row["outside"],
        strokes=frozen[c]["metadata"]["strokes"], responseSha256=hashlib.sha256(payload).hexdigest(),
        inspection="Actual entry heading, readings, meanings and formation text read. Frozen metadata remains separate.")
for c, images in {"顧": {"3295": "雇"}, "餓": {"3332": "食"}}.items():
    character_entries[c]["inspectedEmbeddedImages"] = [
        {"imageId": image, "sha256": hashlib.sha256(
            (EVIDENCE.parent / f"origin-{image}.png").read_bytes()).hexdigest(),
         "observation": observation}
        for image, observation in images.items()
    ]
usage_observations = {
    "余韻": ("usage", 45,
        "Sound remaining after its source and lingering impressions; literary suggestion is another sense. A figurative aftertaste does not require food."),
    "必須": ("usage", 32,
        "Indispensable/required; both 必須な and 必須の are evidenced. Primary ひっす and alternatives ひっしゅ/ひっすう remain distinct from universal readings of 須."),
    "頑な": ("usage", 13,
        "Obstinate/unwilling to change. The lexical な remains in かたくな; linking な and adverbial に produce 頑なな and 頑なに."),
    "頑固": ("usage", 41,
        "Stubborn attitude and resistant dirt/illness. It is not limited to people and is not unconditional praise."),
    "頒布": ("usage", 27,
        "Widespread distribution. Price is not fixed by the noun; 無料で explicitly supplies free distribution in the constructed example."),
    "顧みる": ("usage", 28,
        "Looking back physically or mentally and considering/attending. Negative 顧みず and overlap with self-reflection must be retained; no absolute past-versus-self spelling split."),
    "顧客": ("usage", 20,
        "Customer/client/patron, often a continuing relationship. Both こきゃく and こかく are recognized; the word is not a guarantee of repeated purchases."),
    "駆る": ("usage", 23,
        "Transitive godan: urging/driving onward and driving a vehicle at speed. The feeling-driven passive is separate from literal driving."),
    "駒": ("usage", 149,
        "Game piece, horse/foal in an older or literary use, and stringed-instrument bridge. Do not equate every piece with a horse, or merge 独楽/齣 homophones."),
    "韻": ("usage-extra", 91,
        "Rhyme and phonological rime/final; character-level resonance and charm are not a claim that every poem must rhyme. The pinned 韻を踏む family 1859800 separately verifies the phrase."),
    "頻繁": ("usage-extra", 26,
        "Frequent/repeated; dictionary wording also allows incessant activity. Do not require pauses or assert an absolute exclusion of 絶えず."),
    "飢餓": ("usage-extra", 80,
        "Hunger/starvation from inadequate food. The condition itself does not assert death; distinguish 餓死 and casual hunger language."),
    "駆ける": ("usage-extra", 27,
        "Running/galloping ichidan verb. Keep the separately indexed godan flying/rare-running family and the separate ichidan flying family distinct."),
    "駆使": ("usage-extra", 32,
        "Making full/skilful use and working someone hard. The people-object sense need not be complimentary."),
    "騎士": ("usage-extra", 128,
        "Knight and mounted warrior/samurai. Historical word scope is selected, not every modern honorary-title use or a claim that every soldier is a knight."),
    "騎手": ("usage-extra", 40,
        "Horse rider and jockey. Broader riding is not restricted to professional horse racing; the person is not the horse."),
}
word_entries = []
for form, (folder, expected_lines, observation) in usage_observations.items():
    location = EVIDENCE.parent / folder
    receipt = json.loads((location / f"{form}-receipt.json").read_bytes())
    raw = (location / f"{form}.html").read_bytes()
    inspection_text = (location / f"{form}-inspection.txt").read_bytes()
    assert hashlib.sha256(raw).hexdigest() == receipt["sha256"]
    assert len(inspection_text.decode("utf-8").splitlines()) == expected_lines
    assert "kotobank.jp" in receipt["url"]
    word_entries.append({
        "form": form, "dictionary": "Kotobank dictionary entries", "url": receipt["url"],
        "requestedUrl": receipt["requestedUrl"], "retrievedAt": receipt["retrievedAt"],
        "responseSha256": receipt["sha256"], "responseBytes": receipt["bytes"],
        "inspectionTextSha256": hashlib.sha256(inspection_text).hexdigest(),
        "observation": observation,
        "inspection": f"Complete {expected_lines}-line prepared inspection text read through EOF. This does not claim every block of the raw web page was read.",
        "rawPagePublished": False,
    })
external = {
    "schemaVersion": 1, "batch": "200", "baseCommit": BASE,
    "characterEntries": character_entries,
    "formationNotes": {c: row[2] for c, row in ORIGINS.items()},
    "wordEntries": word_entries,
    "captureLabelClarification": selection["captureLabelClarification"],
    "authorCorrections": [
        "Remove absent 構う/振り返る/促す filenames from guards. Follow-up complete-family and article inspection finds the extant kana identity かまう and adds that actual endpoint. Filename absence alone is not lexical absence. Keep sourced 促す as plain text with kana, without creating an out-of-batch article.",
        "Use 顧客 entry 1578540 with こきゃく, retaining the recognized alternative こかく. A filename or approximate ID is not a lexical match.",
        "Keep しきりに's kana identity, level and header while adding the actual 頻りに allocation/backlink. Keep 飢える's identity and easier level while adding the 餓える allocation/backlink.",
        "Select 餓's ガ; recognize unflagged alternate 餓える without calling it rare or inventing a priority tag. No new 飢える/餓える study identity is created.",
        "Keep all eight 須 readings, without fabricating 須し/須つ/須いる/須める writing models from their pronunciation. Ordinary counterpart families verify comparisons, not replacement spellings.",
        "Distinguish 頒つ/わかつ as a sense note in 分かつ from separately indexed archaic 頒つ/あかつ; do not generate 頒かつ from the frozen dot. 頒ける remains search-only and sense-qualified.",
        "Keep 頑な's lexical な and required linking な. Treat はんぷ/ひんぱん p outcomes separately from ordinary voicing/rendaku.",
        "Keep 駆ける's running ichidan family separate from both flying families and from godan 駆る. Two selected kun rows have one distinct か stem key, not two independent practice keys.",
        "Do not split 顧みる/省みる into absolute past-versus-self compartments or equate infrequent gaps with the only possible 頻繁 interpretation.",
        "The historical 顧 and 餓 embedded glyphs were actually viewed. No Extension-A, compatibility, supplementary-plane or radical-block glyph is required by these drafts.",
        "The original candidate capture's inherited batch label is explicitly corrected in the derived selection; the original capture and its hash are preserved.",
        "Inspect 35 additional baseline articles and 36 additional distinct dictionary families, yielding 224 articles and 268 families across preserved packets. Add thirty direct short-label guards on nine new words, with nine rejected hypotheses and sense-local qualifications in the selection's labelFollowup record.",
        "Read the complete actual-label inventory and inspect four further complete articles/families: 228 articles and 272 families total. Add 駆る/激励 and 駆る/催促 as direct urging-label guards; reject two broader thematic comparisons. Preserve the thirty-guard native RED/GREEN capture and test the two additions separately before combining all thirty-two cases.",
        "Add the already-inspected 独楽/齣 and 一騎 families to the per-card reference lists for 駒 and 騎. The original strict citation findings are not waived as substrings.",
    ],
    "limits": [
        "Attributed paraphrases, short source phrases, citations and hashes only; no proprietary dictionary pages published.",
        "Examples illustrate inspected senses/constructions; they are not claimed corpus quotations or native-speaker attestations.",
        "Prepared inspection extents, full applicable JMdict families and image reads are separate evidence.",
        "No Android handset, native-speaker, font-coverage or public-delivery acceptance.",
    ],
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


edit("words/しきりに.md",
     "The usual spelling is kana. 頻りに is also listed in the dictionary; 頻\n"
     "associates with frequency. The word is not a compound of separately meaningful\n"
     "kana, and there is no reason to invent a kanji for each syllable.",
     "The usual spelling is kana. 頻りに is also listed in the dictionary: "
     "[頻](../kanji/頻.md)\n"
     "writes しき, and りに remains kana. 頻 associates with frequency.\n"
     "The word is not a compound of separately meaningful kana, and there is\n"
     "no reason to invent a kanji for each syllable.")
edit("words/飢える.md",
     "keep うえ-, as in うえます. 餓える is another dictionary spelling,\n"
     "and 饑える is marked rare. The dictionary also lists かつえる,\n"
     "restricted to 飢える and 餓える, not 饑える.",
     "keep うえ-, as in うえます. 餓える is another dictionary spelling:\n"
     "[餓](../kanji/餓.md) also writes う, followed by える. 饑える is marked rare.\n"
     "The dictionary also lists かつえる, restricted to 飢える and 餓える,\n"
     "not 饑える.")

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



assert len(support) == 18 and len(supplementary) == 11, (len(support), len(supplementary))
assert len(dispositions) == 26 and sum(row["selected"] for row in dispositions) == 15
assert len({(row["kanji"], row["article"]) for row in all_mappings}) == 29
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

assert len(inspection["files"]) == 228
assert not inspection["pendingCompleteReads"] and len(inspected) == 228
inspection_method = inspection["inspectionMethod"] + (
    " Required paths include the actual kana article かまう, not an absent 構う filename. "
    "The initial 189-article inspection and both follow-up packets remain preserved. "
    "Hashes bind the reads, not linguistic acceptance.")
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
    "schemaVersion": 1, "batch": "200", "selectionBase": BASE, "baseCommit": BASE,
    "membership": MEMBERS, "members": [{"kanji": c, "sourceRow": frozen[c]["sourceRow"]} for c in MEMBERS],
}

ledger = {
    "schemaVersion": 1, "batch": "200", "governingIssue": 60, "base": BASE,
    "baseCommit": BASE, "selectionBase": BASE, "members": MEMBERS, "membership": MEMBERS,
    "drafted": MEMBERS, "runtimePublished": False, "status": "unreviewed draft",
    "selectionReason": "Next ten absent frozen Joyo rows after the independently accepted B199 plus #73 maintenance boundary. Guarded live staging verified the maintenance chain, signatures, source trees and delivery receipts; no name-use or out-of-scope constituents added.",
    "continuationCheckpoint": {
        "url": "https://github.com/stop-cran/learning-japanese/issues/60#issuecomment-7433748465",
        "maintenanceReceiptSha256": "990de036419e276bc6b597011c467337bad161acc573236e98f65e0da3f52860",
        "acceptedN1Boundary": "73eb93f96a7ff7ba9066bd473f1abccc828e457e",
        "coordinatorVerificationSha256": "ee9030b2e403241c9e4df656116a8852297a57482f1c17f88e27f82bf979564c",
        "scope": "The reviewed #73 runtime repair and its accepted receipts are ancestors. Its separate historical evidence-label erratum is reserved for B200's docs-only receipt boundary.",
    },
    "supportMappings": support, "supplementaryMappings": supplementary,
    "requiredReciprocalPairs": [[row["kanji"], row["article"]] for row in all_mappings],
    "changedReusedPassages": changes, "reusedDistractorChanges": {},
    "wordQuizAudit": {
        "directExclusions": [{"word": word, "exclude": row[6]} for word, row in words.items()],
        "evidence": "Actual complete counterpart articles and applicable complete dictionary families inspected. These are direct pairs, not transitive cliques. Exact rendered-tree label, option and partial-pool proofs remain pending.",
        "labelFollowup": selection["labelFollowup"],
        "additionalLabelFollowup": selection["additionalLabelFollowup"],
        "scopeNotes": [
            "Direct guards use actual displayed titles and applicable ordinary senses, not a transitive closure. Different parts of speech can still produce ambiguous short English labels.",
            "韻/poem and broad sound labels are conservative short-label guards, not an assertion that every poem rhymes or that rhyme and poetry are the same Japanese concept.",
            "余韻 guards lingering resonance/impression overlaps. Memory comparisons do not equate every stored fact or recollection with an emotional aftereffect.",
            "頑固/頑な and the hardness family include the ordinary stubborn/obstinate sense, not only physical hardness. しつこい's unrelated food sense is not transferred.",
            "頒布 guards distribution/share-out/circulation uses, without asserting a universal free/paid distinction or interchangeable syntax.",
            "頻繁 protects frequency and continual-use overlaps, including the actual frequency senses of 盛ん/多い and habitual readings of 始終/いつも/常に.",
            "顧みる protects looking-back and consideration senses. It does not declare every occurrence of 見る/思う/注意 a substitute.",
            "飢餓/飢える/飢饉/ぺこぺこ guards hunger/starvation labels while the prose preserves deprivation, situation, part-of-speech and register distinctions.",
            "駆使 guards effective-use and driving-hard senses; 駆る guards urging/driving uses, not every neutral instance of 運転.",
            "駆ける guards running/dashing and the action-overlap with 急ぐ, without saying every act of hurrying is running.",
            "駒 protects horse and bridge labels while distinguishing game pieces from horses and instrument bridges from road crossings.",
            "騎手 declares the 騎士 pair; 騎士 guards ordinary warrior/soldier labels. A knight can be a rider, but not every rider or soldier is a knight.",
        ],
    },
    "kanjiQuizAudit": {"directExclusions": [{"kanji": c, "exclude": row[2]} for c, row in cards.items()]},
    "dictionaryPackets": [{"selection": "batch-200-jmdict-selection.json", "xml": "batch-200-jmdict.xml"}],
    "readingDispositions": dispositions, "curatedProjection": projections, "quizAudit": quiz_labels,
    "sources": {
        "dictionaryPin": "continuation-20261201-inputs.json", "dictionaryChecks": selection["inspection"],
        "baselineKanjiInspected": sorted(Path(p).stem for p in inspected if p.startswith("kanji/")),
        "baselineWordsInspected": sorted(Path(p).stem for p in inspected if p.startswith("words/")),
        "baselineCurrentlyRequired": sorted(needed),
        "baselineInspectionHashes": {p: row["gitBytesSha256"] for p, row in sorted(inspected.items())},
        "baselineInspectionMethod": inspection_method,
        "externalEvidence": "batch-200-external-evidence.json",
        "strokeEvidence": "batch-200-stroke-evidence.json", "characterEntries": character_entries,
        "priorityExceptions": PRIORITY_EXCEPTIONS,
        "priorityDecision": "All sixteen new primary spellings have their own qualifying priority tags. news2/spec2 qualify under issue 60 comment 7112026459. No priority exception or inferred word JLPT.",
        "readingSafetyAdditions": {
            c: list(dict.fromkeys(row["outside"]))
            for c, row in character_entries.items()
        },
        "supplementalWordReadings": {},
        "reuseDecisions": {
            "しきりに": "Exact 1005480 family and しきりに reading; 頻りに is the verified alternative writing. Preserve kana filename, primary word, level 3, empty kanji array and inherited exclusions. Add allocation and 頻 backlink without a duplicate article.",
            "飢える": "Exact 1224080 family and うえる reading; 餓える is unflagged but lacks its own priority tag. Preserve primary spelling, level 2, kanji array and exclusions; use the alternate as recognition-only mapping for 餓.",
            "陶器": "Current とうき/1450610 is not the distinct 須恵器/陶器 すえき/1983990 identity. Do not use the filename as 須 support.",
            "しばらく": "Current 暫く/1304420 is not a per-character 須 example supplied by the separate 須臾 expression.",
            "追い掛ける": "Existing article already qualifies rare 追い駆ける. No new identity or reuse edit required; selected 駆 readings have primary examples.",
            "駆ける": "Teach running/galloping ichidan 1244720. Separate 1570710 godan flying/rare-running and 2872558 ichidan flying families remain distinct.",
            "駒": "Teach 1244930/こま. 独楽/1455730 and 齣 families are separate identities, not unrestricted alternative spellings.",
            "metadata": "Preserve all inherited headers, easier levels, readings, titles, stable filenames and exclusions. Existing supplementary cards receive only recorded backlinks/source lines.",
            "fontScope": "Do not import rare-range historical glyphs unnecessarily. Android #147 remains separate and deferred.",
        },
        "supportSelection": {"selected": list(words), "reused": list(REUSES)},
        "authorCorrections": external["authorCorrections"],
    },
    "accounting": {
        "frozenPendingRecords": 1228, "publishedPendingRecordsWithCards": 1018,
        "publishedN1Additions": 1012, "n2Placements": 6, "undelivered": 210,
        "localUnreviewedDrafts": 10, "notStarted": 200, "overallN1TaskComplete": False,
    },
    "limits": [
        "Unpublished author draft; serial independent facet reviews and reconciliation pending.",
        "Twenty-six frozen reading rows retained: fifteen selected, eleven source-only; fourteen distinct offered keys because the two 駆 kun rows share か. No selected example does not mean invalid.",
        "Rendered-tree meaning/reading/reverse, manifest, budget and viewport proofs pending.",
        "No native-speaker, Android/phone or font acceptance claimed.",
    ],
}
out["docs/n1-sources/batch-200-membership.json"] = dump(membership)
out["docs/n1-sources/batch-200-progress.json"] = dump(ledger)
out["docs/n1-sources/batch-200-jmdict-selection.json"] = dump(selection)
out["docs/n1-sources/batch-200-external-evidence.json"] = dump(external)
out["docs/n1-sources/batch-200-stroke-evidence.json"] = dump(stroke_rows)
binary = {"docs/n1-sources/batch-200-jmdict.xml": packet}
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
    "batch": 200, "kanji": len(MEMBERS), "newWords": len(words), "reusedWords": len(REUSES),
    "changedReusedArticles": len(old), "reciprocalPairs": len(all_mappings),
    "readingRows": len(dispositions), "selectedRows": sum(row["selected"] for row in dispositions),
    "offeredKeys": sum(len(row["onKeys"]) + len(row["kunKeys"]) for row in projections),
    "completeFamilies": len(families), "publication": False,
}))
