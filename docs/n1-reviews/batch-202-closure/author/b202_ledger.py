"""Bind the unpublished B202 draft to its sources and exact reused passages."""
from pathlib import Path
import difflib
import hashlib
import json
import subprocess
import sys
import xml.etree.ElementTree as ET

ROOT, F = Path.cwd(), Path(__file__).parent
BASE = "301651e1f6b8dc9adce43fab0da206a3ec9a9089"
MEMBERS = list("之也亘亦亨")
FOLDER = ROOT / "docs" / "n1-sources"
RESEARCH = F / "b202-research"
sys.path.insert(0, str(ROOT / "tools"))
from audit_n1_batch import metadata, support_spelling, lexical_pair
from audit_n1_pilot import offered_keys


def git(name):
    return subprocess.check_output(["git", "show", f"{BASE}:{name}"], cwd=ROOT)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def write_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n",
                    "utf-8", newline="\n")


assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == BASE
assert not (FOLDER / "batch-202-progress.json").exists(), "Preserve later ledger revisions"
source = json.loads((FOLDER / "source-index.json").read_bytes())
by_kanji = {row["kanji"]: row for row in source}
before = json.loads(git("manifest.json"))
current = json.loads((ROOT / "manifest.json").read_bytes())
window = json.loads((RESEARCH / "investigation-window.json").read_bytes())
assert window["baseCommit"] == BASE
pending = [row for row in source if row["statusAtFreeze"] == "pending"]
assert len(source) == 1232 and len(pending) == 1228
present = [row for row in pending if row["article"] in before["files"]]
absent = [row for row in pending if row["article"] not in before["files"]]
assert len(present) == 1033 and len(absent) == 195
assert all(int(row["metadata"]["grade"]) == 9 for row in absent)
assert [row["kanji"] for row in absent[:5]] == MEMBERS
assert [row["sourceRow"] for row in absent[:5]] == [9, 12, 15, 18, 19]
for name in ("source-index.json", "baseline-word-candidates.json"):
    assert (FOLDER / name).read_bytes().replace(b"\r\n", b"\n") == git(
        "docs/n1-sources/" + name).replace(b"\r\n", b"\n")

packet = (RESEARCH / "author-packet" / "families.xml").read_bytes()
selection = json.loads((RESEARCH / "author-packet" / "selection.json").read_bytes())
families = {e.findtext("ent_seq"): e for e in ET.fromstring(packet)}
assert list(families) == selection["entryIds"] and len(families) == 29
assert sha(packet) == selection["xmlSha256"]
(FOLDER / "batch-202-jmdict.xml").write_bytes(packet)
selection["inspection"] = {
    "completeFamiliesRead": 29,
    "knownCompleteFamiliesRead": list(families),
    "pendingEntryIds": [],
    "scope": "Twenty-one complete families in the preceding bounded evidence reads, plus eight complete traffic/mimetic families in this draft's explicit tool output. The larger 121-family discovery capture is not claimed fully read.",
}
write_json(FOLDER / "batch-202-lexical-selection.json", selection)

primary = {
    "之": ("一之宮", "いちのみや", "2245240", 1, None),
    "也": ("也", "なり", "1536290", 3, None),
    "亘": ("にわたって", "にわたって", "2013910", 1, "に亘って"),
    "亦": ("如露亦如電", "にょろやくにょでん", "2413010", 1, None),
    "亨": ("亨通", "こうつう", "1875420", 1, None),
}
justifications = {
    "之": "The unflagged written form 一之宮 and unrestricted いちのみや give the frozen の connecting sense. Teach the historical provincial-shrine use, distinguish the archaic prince sense, and retain all four spellings without claiming equal frequency. No existing article teaches this family.",
    "也": "The unflagged なり/也 pair's sense 3 is the attested written amount-ending use, corroborated by the copular Daijisen entry's supplement. It remains separate from archaic copular senses and from unrelated modern なり constructions. No existing article covers this identity.",
    "亘": "The expression に亘って is unflagged and supports the frozen わた.る stem in an ordinary useful range construction. Prefer a kana-headed article because the expression is usually kana. Neither に渡って's spec1 spelling tag nor the reading's spec1 tag is transferred to に亘って; bare 亘る is search-only in the separate 渡る family.",
    "亦": "The unflagged Buddhist expression directly assigns ヤク to 亦 and has only already-carded co-constituents. Nikkoku verifies the full reading and meaning. Use quoted/metalinguistic examples, not invented rare collocations, a frequency claim, or name readings. The rare 亦/また alias alone is not qualifying support.",
    "亨": "The unflagged noun 亨通 supplies frozen コウ and the unobstructed-progress meaning with existing 通. Daijisen's character entry explicitly lists the compound and Jitsu supplies a historical attestation. Do not invent a suru verb or infer modern frequency from the classical citation; examples are metalinguistic.",
}
support = []
for c, (word, reading, eid, sense, spelling) in primary.items():
    form = spelling or word
    entry = families[eid]
    k = next(row for row in entry.findall("k_ele") if row.findtext("keb") == form)
    r = next(row for row in entry.findall("r_ele") if row.findtext("reb") == reading)
    s = entry.findall("sense")[sense - 1]
    assert lexical_pair(entry, form, reading)
    assert not k.findall("ke_inf") and not r.findall("re_inf")
    assert not k.findall("ke_pri"), (c, form)
    assert not s.findall("stagk") and not s.findall("stagr")
    row = {
        "kanji": c, "article": f"words/{word}.md", "newArticle": True,
        "primaryReading": reading, "entryIds": [eid], "senseNumbers": [sense],
        "senseNumber": sense, "priorityTags": [],
        "readingPriorityTags": [e.text for e in r.findall("re_pri")],
        "spellingFlags": [], "readingFlags": [],
        "senseFlags": [e.text for e in s.findall("misc")],
        "untaggedJustification": justifications[c],
    }
    if spelling:
        row["spelling"] = spelling
    support.append(row)
support.extend([
    {"kanji": "之", "article": "words/これ.md", "newArticle": False,
     "primaryReading": "これ", "spelling": "之", "entryIds": ["1628530"],
     "senseNumbers": [1], "priorityTags": [], "recognitionOnly": True,
     "spellingFlags": ["rarely used kanji form"],
     "reason": "Preserve the kana identity/header and add only a rare-spelling recognition note, not sole qualifying practice support."},
    {"kanji": "亦", "article": "words/また.md", "newArticle": False,
     "primaryReading": "また", "spelling": "亦", "entryIds": ["1524930"],
     "senseNumbers": [1, 2], "priorityTags": [], "recognitionOnly": True,
     "spellingFlags": ["rarely used kanji form"],
     "reason": "Preserve the kana identity/header; distinguish the rare spelling from ordinary また, not sole qualifying practice support."},
])
supplementary = []
for c, target in (("一", "之"), ("宮", "之"), ("如", "亦"), ("露", "亦"),
                  ("電", "亦"), ("通", "亨"), ("渡", "亘")):
    row = dict(next(item for item in support if item["kanji"] == target and item["newArticle"]))
    row["kanji"] = c
    row.pop("untaggedJustification")
    if c == "渡":
        row["spelling"] = "に渡って"
        row["priorityTags"] = ["spec1"]
    supplementary.append(row)
all_mappings = support + supplementary
assert len(all_mappings) == 14
for row in all_mappings:
    article = row["article"]
    meta = metadata(ROOT, article)
    text = ROOT.joinpath(*article.split("/")).read_text("utf-8")
    support_spelling(row, meta, text, row["kanji"], [families[e] for e in row["entryIds"]])
    assert meta["reading"] == row["primaryReading"]
    assert "jlpt" not in meta or not row["newArticle"]

reused_paths = [f"kanji/{c}.md" for c in "一宮如露電通渡"] + ["words/これ.md", "words/また.md"]
reused = []
for name in reused_paths:
    old = git(name).decode("utf-8").replace("\r\n", "\n")
    new = ROOT.joinpath(*name.split("/")).read_bytes().decode("utf-8").replace("\r\n", "\n")
    assert old.split("---", 2)[1] == new.split("---", 2)[1]
    a, b = old.splitlines(keepends=True), new.splitlines(keepends=True)
    changes = [op for op in difflib.SequenceMatcher(a=a, b=b, autojunk=False).get_opcodes() if op[0] != "equal"]
    assert changes
    start_a, start_b = changes[0][1] - 1, changes[0][3] - 1
    end_a, end_b = changes[-1][2], changes[-1][4]
    assert start_a >= 0 and start_b >= 0
    old_part, new_part = "".join(a[start_a:end_a]), "".join(b[start_b:end_b])
    while old.count(old_part) != 1 and start_a > 0 and start_b > 0:
        start_a -= 1
        start_b -= 1
        old_part, new_part = "".join(a[start_a:end_a]), "".join(b[start_b:end_b])
    assert old.count(old_part) == 1 and old.replace(old_part, new_part, 1) == new, name
    reused.append({"article": name, "before": old_part, "after": new_part,
                   "reason": "Bounded reciprocal support/recognition link and its source reference; preserve every front-matter byte.",
                   "baseGitSha256": sha(git(name)), "draftNormalizedSha256": sha(new.encode())})

reading_data = {
    "之": [
        ("シ", [], "Character-reference reading, without a selected lexical example; do not manufacture a シ reading for 之字運動, whose pin reads のじうんどう."),
        ("の", ["2245240"], "Selected unflagged 一之宮: イチ + の + みや; 之 writes の."),
        ("これ", ["1628530"], "Rare spelling of existing これ, recognition only; not qualifying primary support."),
        ("ゆく", ["1578850"], "Kanjipedia verifies 之く/ゆく; distinguish ordinary 行く and the source's dot-free spelling from ゆ.く. Recognition only."),
        ("この", [], "Kanjipedia's こ.の is a character-reference reading. No ordinary current word is asserted; retain the raw この and qualify it."),
    ],
    "也": [
        ("ヤ", [], "Kanjipedia character reading; no selected ordinary compound."),
        ("エ", [], "Frozen dictionary reference not independently illustrated by a selected word; explicitly qualified."),
        ("なり", ["1536290"], "Selected amount-ending suffix sense 3; current document use, not a general modern copula."),
        ("か", [], "Kanjipedia character-reference questioning use; not the modern particle's recommended spelling."),
        ("また", [], "Kanjipedia character-reference additive use; no general replacement of ordinary また."),
    ],
    "亘": [
        ("コウ", ["1916660"], "連亘/れんこう is explicitly archaic and remains recognition-only."),
        ("カン", [], "Frozen reference reading without a verified linked word here."),
        ("セン", [], "Kanjipedia character reading, without selected lexical support."),
        ("わた.る", ["2013910"], "Selected expression に亘って: 亘 supplies わた and って remains kana; do not promote search-only bare 亘る."),
        ("もと.める", ["1229350"], "Frozen reference only. Contrast the separately verified ordinary verb 求める; no invented 亘 spelling."),
    ],
    "亦": [
        ("エキ", [], "Kanjipedia character reading; no selected lexical support."),
        ("ヤク", ["2413010"], "Selected Buddhist expression: にょ + ろ + やく + にょ + でん."),
        ("また", ["1524930"], "Rare spelling within the existing kana article's family; recognition-only, not sole qualifying support."),
    ],
    "亨": [
        ("コウ", ["1875420"], "Selected noun 亨通: コウ + ツウ, unobstructed progress/prosperity; no invented suru use."),
        ("キョウ", [], "Kanjipedia offering-related character-reference sense, not a selected practice word."),
        ("ホウ", [], "Kanjipedia cooking-related character-reference sense, not a selected practice word."),
        ("とお.る", [], "Kanjipedia verifies 亨る/とおる for proceeding smoothly; no unrestricted replacement for 通る."),
    ],
}
dispositions, projections, quiz = [], [], {}
for c in MEMBERS:
    meta = metadata(ROOT, f"kanji/{c}.md")
    frozen = by_kanji[c]["metadata"]
    for key in ("kanji", "strokes", "radical", "radicalNumber", "onyomi", "kunyomi"):
        assert meta[key] == frozen[key], (c, key)
    expected = [*meta["onyomi"], *meta["kunyomi"]]
    assert [row[0] for row in reading_data[c]] == expected
    for i, (raw, ids, reason) in enumerate(reading_data[c]):
        kind = "on" if i < len(meta["onyomi"]) else "kun"
        selected = raw in meta["quizOnyomi" if kind == "on" else "quizKunyomi"]
        row = {"kanji": c, "kind": kind, "reading": raw, "selected": selected,
               "entryIds": ids, "reason": reason}
        if selected:
            row["article"] = f"words/{primary[c][0]}.md"
        else:
            row["sourceOnly"] = True
        dispositions.append(row)
    projections.append({
        "kanji": c, "quizOnyomi": meta["quizOnyomi"], "quizKunyomi": meta["quizKunyomi"],
        "onKeys": offered_keys(meta["quizOnyomi"]), "kunKeys": offered_keys(meta["quizKunyomi"]),
    })
    quiz[c] = {"title": meta["title"], "distractors": meta["distractors"],
               "labels": [metadata(ROOT, f"kanji/{other}.md")["title"] for other in meta["distractors"]]}
assert len(dispositions) == 22 and sum(r["selected"] for r in dispositions) == 5

characters = json.loads((RESEARCH / "kanjipedia-readings.json").read_bytes())
for c, row in characters.items():
    file = RESEARCH / "kanjipedia-cache" / ("https_www_kanjipedia_jp_kanji_" + row["url"].rsplit("/", 1)[1] + ".html")
    row["responseSha256"] = sha(file.read_bytes())
    row["readings"] = row["on"] + row["kun"]
    row["inspection"] = "Actual entry heading, reading list and applicable senses inspected; no origin classification is asserted."
    row["strokes"] = by_kanji[c]["metadata"]["strokes"]
carry = (RESEARCH / "name-use-leads-review.json").read_bytes()
assert sha(carry).startswith("39b29fcb")
(FOLDER / "batch-202-name-use-leads.json").write_bytes(carry)
for old_name, new_name in (
    ("stroke-evidence.json", "batch-202-stroke-evidence.json"),
    ("support-policy-original.json", "batch-202-support-policy-original.json"),
):
    (FOLDER / new_name).write_bytes((RESEARCH / old_name).read_bytes())
cases = json.loads((F / "b202-word-cases.json").read_bytes())
word_rows = [{"word": word, "exclude": metadata(ROOT, f"words/{word}.md")["quiz_exclusions"]}
             for word in cases["directGuards"]]
assert {row["word"]: row["exclude"] for row in word_rows} == cases["directGuards"]
ledger = {
    "schemaVersion": 1, "batch": "202", "governingIssue": 60,
    "base": BASE, "baseCommit": BASE, "selectionBase": BASE,
    "members": MEMBERS, "membership": MEMBERS, "drafted": MEMBERS,
    "runtimePublished": False, "status": "local-draft-awaiting-independent-review",
    "selectionReason": "First five still-absent frozen name-use rows after accepted maintenance; smaller batch for untagged and historical/recognition support. No scope expansion.",
    "acceptedBaselineAccounting": {"sourceRows": 1232, "frozenAdditions": 1228,
                                   "preexistingSourceMembers": 4,
                                   "delivered": 1033, "n1": 1027, "preservedN2": 6,
                                   "remaining": 195, "remainingJoyo": 0, "remainingNameUse": 195},
    "draftOnlyAccounting": {"newKanji": 5, "newWords": 5, "newStrokeFiles": 5,
                            "runtimeFiles": len(current["files"]), "notYetDelivered": MEMBERS},
    "supportMappings": support, "supplementaryMappings": supplementary,
    "requiredReciprocalPairs": [[row["kanji"], row["article"]] for row in all_mappings],
    "changedReusedPassages": reused,
    "dictionaryPackets": [{"selection": "batch-202-lexical-selection.json", "xml": "batch-202-jmdict.xml"}],
    "readingDispositions": dispositions, "curatedProjection": projections, "quizAudit": quiz,
    "wordQuizAudit": {"directExclusions": word_rows,
                     "scope": cases["scope"], "expectedCases": 27},
    "kanjiQuizAudit": {
        "directExclusions": [{"kanji": c, "exclude": metadata(ROOT, f"kanji/{c}.md")["quiz_exclusions"]} for c in MEMBERS],
        "scope": "Direct context-free meaning overlaps, not transitive synonym classes; bounded fallback tests are separate.",
    },
    "sources": {
        "dictionaryPin": "continuation-20261201-inputs.json",
        "dictionaryChecks": selection["inspection"], "characterEntries": characters,
        "readingSafetyAdditions": {"之": ["こ", "ゆ"], "也": ["や"], "亘": [], "亦": [], "亨": ["に.る"]},
        "supplementalWordReadings": {},
        "formationNotes": {c: "Unclassified; labelled modern-shape mnemonic only, not a historical formation claim." for c in MEMBERS},
        "baselineReuse": {
            "之": "Existing これ covers a rare spelling; no existing 一之宮 identity. Use the existing kana article for recognition, not a duplicate 之/これ card.",
            "也": "Existing exactness adverbs are comparisons, not this receipt-suffix identity.",
            "亘": "Existing 渡る teaches crossing. Its bare 亘る spelling is search-only; the new kana-headed expression is the separately listed 2013910 family.",
            "亦": "Reuse existing また for rare-spelling recognition. The separate Buddhist expression is not an alias of that word.",
            "亨": "Existing 交通 has the same reading but a different identity and sense. Do not reuse by reading alone.",
        },
        "futureLeadCarry": {
            "record": "batch-202-name-use-leads.json", "sha256": sha(carry),
            "scope": "Retained discovery dispositions for 彬/暉/瑳/紘/茄, not selection or deferral in B202.",
        },
        "sourcePublisherQualifications": [
            "The historical support proposal named Digital Daijisen in every new article. 如露亦如電 uses the independently inspected Seisenban Nikkoku entry instead; no dedicated Daijisen entry is claimed.",
            "亨通 is explicitly listed in Daijisen's character entry and has a dedicated Jitsu entry; neither is relabelled as a dedicated Daijisen word entry.",
            "にわたって uses JMdict, the actual Bunpro construction page and Kanjipedia's range entry. This publisher substitution is explicit for independent review, not silently counted as a dedicated Daijisen expression entry.",
        ],
    },
    "sourceRows": [by_kanji[c] for c in MEMBERS],
    "strokeEvidence": "batch-202-stroke-evidence.json",
    "policy": {
        "support": "https://github.com/stop-cran/learning-japanese/issues/60#issuecomment-7058679348",
        "priorityExtension": "https://github.com/stop-cran/learning-japanese/issues/60#issuecomment-7112026459",
        "review": "Current three independent actual-family facet reviews, serial processes and tool calls; not the historical proposal's superseded review count.",
    },
    "reviewClosed": [], "published": [],
    "limits": [
        "No B202 independent review, rendered-reader acceptance, publication, CI, ZIP or indexed-delivery acceptance yet.",
        "Untagged selection reasons and source-publisher substitutions require explicit editorial review.",
        "No native Android application, physical phone, font coverage or exhaustive linguistic certification.",
        "Full metadata preservation is not an assertion that every frozen reference reading is useful modern practice.",
    ],
}
write_json(FOLDER / "batch-202-progress.json", ledger)
print(json.dumps({"batch": "202", "sourceRows": [by_kanji[c]["sourceRow"] for c in MEMBERS],
                  "dictionaryFamilies": len(families), "reciprocalPairs": len(all_mappings),
                  "reusedArticles": len(reused), "readingRows": len(dispositions),
                  "selectedRawReadings": sum(r["selected"] for r in dispositions),
                  "published": False}, ensure_ascii=False))
