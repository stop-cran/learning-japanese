"""Adapt the inspected B199 renderer for the bounded B200 author draft."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b199-render-effective.py").read_text("utf-8")
for before, after in (
    ("b199", "b200"),
    ("B199", "B200"),
    ("batch-199", "batch-200"),
    ('"batch": "199"', '"batch": "200"'),
    ('"batch": 199', '"batch": 200'),
    ("assert len(absent) == 220", "assert len(absent) == 210"),
    ("assert len(words) == 15 and not REUSES",
     'assert len(words) == 16 and set(REUSES) == {"しきりに", "飢える"}'),
    ('EVIDENCE = FILES / "b200-evidence" / "final"',
     'EVIDENCE = FILES / "b200-evidence" / "author-checked"'),
):
    assert before in source, before
    source = source.replace(before, after)


def replace_between(start, end, replacement):
    global source
    assert source.count(start) == source.count(end) == 1, (start, end)
    a, b = source.index(start), source.index(end)
    assert a < b
    source = source[:a] + replacement + source[b:]


replace_between(
    'assert list(families) == selection["entryIds"]',
    "character_entries = {}",
    '''assert list(families) == selection["entryIds"] and len(families) == 165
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
''',
)
source = source.replace(
    'for c, images in {"陵": {"2134": "夌"}, "隆": {"3290": "降", "3735": "shortened 降"}}.items():',
    'for c, images in {"顧": {"3295": "雇"}, "餓": {"3332": "食"}}.items():',
)

replace_between(
    "usage_observations = {",
    "stroke_rows = ",
    '''usage_observations = {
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
''',
)

replace_between(
    "\n\nfor word, value in words.items():",
    "\ndispositions, projections, quiz_labels = ",
    source[source.index("\n\nfor word, value in words.items():"):
           source.index("\ndispositions, projections, quiz_labels = ")] + '''
edit("words/しきりに.md",
     "The usual spelling is kana. 頻りに is also listed in the dictionary; 頻\\n"
     "associates with frequency. The word is not a compound of separately meaningful\\n"
     "kana, and there is no reason to invent a kanji for each syllable.",
     "The usual spelling is kana. 頻りに is also listed in the dictionary: "
     "[頻](../kanji/頻.md)\\n"
     "writes しき, and りに remains kana. 頻 associates with frequency.\\n"
     "The word is not a compound of separately meaningful kana, and there is\\n"
     "no reason to invent a kanji for each syllable.")
edit("words/飢える.md",
     "keep うえ-, as in うえます. 餓える is another dictionary spelling,\\n"
     "and 饑える is marked rare. The dictionary also lists かつえる,\\n"
     "restricted to 飢える and 餓える, not 饑える.",
     "keep うえ-, as in うえます. 餓える is another dictionary spelling:\\n"
     "[餓](../kanji/餓.md) also writes う, followed by える. 饑える is marked rare.\\n"
     "The dictionary also lists かつえる, restricted to 飢える and 餓える,\\n"
     "not 饑える.")
''',
)

source = source.replace(
    "assert len(support) == 15 and len(supplementary) == 13",
    "assert len(support) == 18 and len(supplementary) == 11",
).replace(
    'assert len(dispositions) == 21 and sum(row["selected"] for row in dispositions) == 15',
    'assert len(dispositions) == 26 and sum(row["selected"] for row in dispositions) == 15',
).replace(
    'assert len({(row["kanji"], row["article"]) for row in all_mappings}) == 28',
    'assert len({(row["kanji"], row["article"]) for row in all_mappings}) == 29',
)
replace_between(
    "assert len(inspected) == 179",
    "needed = ",
    '''assert len(inspection["files"]) == 228
assert not inspection["pendingCompleteReads"] and len(inspected) == 228
inspection_method = inspection["inspectionMethod"] + (
    " Required paths include the actual kana article かまう, not an absent 構う filename. "
    "The initial 189-article inspection and both follow-up packets remain preserved. "
    "Hashes bind the reads, not linguistic acceptance.")
''',
)
replace_between(
    '    "selectionReason": ',
    '    "supportMappings": ',
    '''    "selectionReason": "Next ten absent frozen Joyo rows after the independently accepted B199 plus #73 maintenance boundary. Guarded live staging verified the maintenance chain, signatures, source trees and delivery receipts; no name-use or out-of-scope constituents added.",
    "continuationCheckpoint": {
        "url": "https://github.com/stop-cran/learning-japanese/issues/60#issuecomment-7433748465",
        "maintenanceReceiptSha256": "990de036419e276bc6b597011c467337bad161acc573236e98f65e0da3f52860",
        "acceptedN1Boundary": "73eb93f96a7ff7ba9066bd473f1abccc828e457e",
        "coordinatorVerificationSha256": "ee9030b2e403241c9e4df656116a8852297a57482f1c17f88e27f82bf979564c",
        "scope": "The reviewed #73 runtime repair and its accepted receipts are ancestors. Its separate historical evidence-label erratum is reserved for B200's docs-only receipt boundary.",
    },
''',
)
replace_between(
    '        "scopeNotes": [',
    '    "kanjiQuizAudit": ',
    '''        "labelFollowup": selection["labelFollowup"],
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
''',
)
source = source.replace(
    "All fifteen new primary spellings have their own qualifying priority tags.",
    "All sixteen new primary spellings have their own qualifying priority tags.",
).replace(
    'row["outside"] + (["すだま", "み", "ろう"] if c == "霊" else [])',
    'row["outside"]',
)
replace_between(
    '        "reuseDecisions": {',
    '        "supportSelection": ',
    '''        "reuseDecisions": {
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
''',
)
for before, after in (
    ('"publishedPendingRecordsWithCards": 1008', '"publishedPendingRecordsWithCards": 1018'),
    ('"publishedN1Additions": 1002', '"publishedN1Additions": 1012'),
    ('"undelivered": 220', '"undelivered": 210'),
    ('"notStarted": 210', '"notStarted": 200'),
    ("Twenty-one frozen reading rows retained: fifteen selected, six recognition-only.",
     "Twenty-six frozen reading rows retained: fifteen selected, eleven source-only; fourteen distinct offered keys because the two 駆 kun rows share か."),
):
    assert before in source, before
    source = source.replace(before, after)

assert not any(token in source for token in ("\nfrom b199_", "batch-199"))
compile(source, str(F / "b200-render-effective.py"), "exec")
(F / "b200-render-effective.py").write_text(source, encoding="utf-8", newline="\n")
exec(compile(source, str(F / "b200-render-effective.py"), "exec"))
