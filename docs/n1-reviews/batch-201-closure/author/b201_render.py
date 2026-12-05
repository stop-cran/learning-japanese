"""Adapt the inspected materializer without changing accepted B200 files."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b200-render-effective.py").read_text("utf-8")
for before, after in (
    ("b200", "b201"), ("B200", "B201"), ("batch-200", "batch-201"),
    ('"batch": "200"', '"batch": "201"'), ('"batch": 200', '"batch": 201'),
    ('"author-checked"', '"author-labels"'),
    ("assert len(absent) == 210", "assert len(absent) == 200"),
    ('if int(row["metadata"]["grade"]) <= 8][:10]',
     'if int(row["metadata"]["grade"]) <= 8][:5]'),
    ('assert len(words) == 16 and set(REUSES) == {"しきりに", "飢える"}',
     'assert len(words) == 8 and set(REUSES) == {"上がる", "御霊", "きれい"}'),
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
    '''assert list(families) == selection["entryIds"] and len(families) == 71
assert selection["batch"] == "201" and selection["baseCommit"] == BASE
assert len(selection["inspection"]["knownCompleteFamiliesRead"]) == 192
assert not selection["inspection"]["pendingEntryIds"]
assert selection["inspection"]["completeFamiliesRead"] == 71
assert selection["inspection"]["completeAuthorFamiliesInspectedAcrossPackets"] == 192
original_capture = EVIDENCE.parent / "candidate-selection.json"
assert json.loads(original_capture.read_bytes())["batch"] == "199"
assert hashlib.sha256(original_capture.read_bytes()).hexdigest() == selection["captureLabelClarification"]["originalSha256"]
assert selection["captureLabelClarification"]["actualBatch"] == "201"
''',
)
replace_between(
    'for c, images in {"顧":',
    "stroke_rows = ",
    '''character_entries["騰"]["inspectedEmbeddedImages"] = [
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
assert "FAILED (failures=39)" in label_red and "\\nERROR:" not in label_red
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
assert "\\nOK\\n" in (FILES / "b201-label-guards-green.txt").read_text("utf-8")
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
''',
)
replace_between(
    '\nedit("words/しきりに.md",',
    "\ndispositions, projections, quiz_labels = ",
    '''
edit("words/上がる.md",
     "Use 上がる for あがる; the spelling 上る can instead lead learners to the separate reading のぼる.",
     "Use 上がる for あがる; the spelling 上る can instead lead learners to the separate reading のぼる.\\n\\n"
     "騰がる (あがる) is a rare spelling in the price-rise part of this dictionary family. "
     "[騰](../kanji/騰.md) writes あ here, and がる remains kana. "
     "This does not make 騰がる a replacement in every use, such as going upstairs or rain stopping.")
edit("words/上がる.md",
     "Dictionary: [JMdict](https://www.edrdg.org/wiki/index.php/JMdict-EDICT_Dictionary_Project), entry 1352290.",
     "Dictionary: [JMdict](https://www.edrdg.org/wiki/index.php/JMdict-EDICT_Dictionary_Project), entry 1352290.\\n"
     "Alternate-spelling evidence: [Kanjipedia, 騰がる](https://www.kanjipedia.jp/kotoba/0005250100).")
edit("words/御霊.md",
     "御魂 is another spelling in the deceased-spirit family;",
     "In the alternate spelling 御魂, [魂](../kanji/魂.md) supplies たま. "
     "御魂 belongs to the deceased-spirit family;")
edit("words/きれい.md",
     "The word is also written 綺麗. The kana spelling is common",
     "The word is also written 綺麗. [麗](../kanji/麗.md) supplies レイ here and relates to beauty. "
     "The kana spelling is common")
''',
)
before = '''    for c in dict.fromkeys(re.findall("[一-鿿]", "".join(spellings))):
        assert c in MEMBERS or (ROOT / "kanji" / (c + ".md")).exists(), (word, c)'''
after = '''    constituents = list(dict.fromkeys(re.findall("[一-鿿]", "".join(spellings))))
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
        assert c in MEMBERS or (ROOT / "kanji" / (c + ".md")).exists(), (word, c)'''
assert source.count(before) == 1
source = source.replace(before, after)
for before, after in (
    ("assert len(support) == 18 and len(supplementary) == 11",
     "assert len(support) == 11 and len(supplementary) == 9"),
    ('assert len(dispositions) == 26 and sum(row["selected"] for row in dispositions) == 15',
     'assert len(dispositions) == 13 and sum(row["selected"] for row in dispositions) == 8'),
    ('assert len({(row["kanji"], row["article"]) for row in all_mappings}) == 29',
     'assert len({(row["kanji"], row["article"]) for row in all_mappings}) == 20'),
):
    assert before in source, before
    source = source.replace(before, after)
replace_between(
    'assert len(inspection["files"]) == 228',
    "needed = ",
    '''assert len(inspection["files"]) == 107
assert not inspection["pendingCompleteReads"] and len(inspected) == 107
wood_bytes = git("show", BASE + ":kanji/木.md")
assert wood_bytes.decode("utf-8").replace("\\r\\n", "\\n") == (ROOT / "kanji" / "木.md").read_text("utf-8")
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
''',
)
replace_between(
    '    "selectionReason": ',
    '    "supportMappings": ',
    '''    "selectionReason": "Final five absent frozen Joyo rows after the independently accepted B200 boundary. Keep this final-Joyo batch separate from the 195 name-use rows; no out-of-scope constituents added.",
    "continuationCheckpoint": {
        "url": "https://github.com/stop-cran/learning-japanese/issues/60#issuecomment-7436582701",
        "acceptedN1Boundary": BASE,
        "acceptedContentBoundary": "c8f5e70646dfe1a6bdab4a545e7077731e171ff5",
        "receiptSha256": "62a29fd4c15fa14c58b9d39f2ea27153b6c486fe9388a1157e0527844b441425",
        "selectionProofSha256": hashlib.sha256((FILES / "b201-selection-proof.json").read_bytes()).hexdigest(),
        "scope": "The accepted B200 content and receipt, including the #73 erratum, are ancestors. No B200 teaching is regenerated.",
    },
''',
)
replace_between(
    '        "labelFollowup": ',
    '    "kanjiQuizAudit": ',
    '''        "scopeNotes": [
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
''',
)
replace_between(
    '        "priorityDecision": ',
    '        "readingSafetyAdditions": ',
    '''        "priorityDecision": "All eight new primary spellings have their own qualifying priority tags. 霊魂 has news2; news2/spec2 qualify under issue 60 comment 7112026459. No priority exception or inferred word JLPT.",
''',
)
replace_between(
    '        "reuseDecisions": ',
    '        "supportSelection": ',
    '''        "reuseDecisions": {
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
''',
)
replace_between(
    '    "accounting": ',
    'out["docs/n1-sources/batch-201-membership.json"]',
    '''    "accounting": {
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
''',
)
effective = F / "b201-render-effective.py"
effective.write_text(source, encoding="utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
