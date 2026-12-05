"""Adapt the retained packet builder with explicit B199 assertions and bounded rows."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b198_confirm_packet.py").read_text("utf-8")
source = source.replace("b198", "b199").replace("B198", "B199").replace("batch-198", "batch-199")
source = source.replace("181eda62b441b4be3b8df5c191a7a81acfed2cc5",
                        "a889f372d60b56792c7d8e768c6448e7d799aaf5")
source = source.replace("3011533ca283f8ee0205272ed98da8b37610b61b",
                        "8be6fc0e22dc1a0eea45ad2467f9b73316adb79b")
source = source.replace("3bcb3157f425efb6", "863bba5d5ea68add")


def replace(before, after):
    global source
    assert source.count(before) == 1, before
    source = source.replace(before, after)


replace('packet.mkdir(exist_ok=True)', 'assert not packet.exists()\npacket.mkdir()')
replace('''    "kanji/鎮.md": {"quiz_exclusions", "distractors"},
    "words/闘争.md": {"quiz_exclusions"}, "words/閲覧.md": {"quiz_exclusions"},
}
assert set(body_changes) == {"kanji/鍛.md", "kanji/鎌.md", "kanji/鎮.md"}''',
        '''    "words/陳列.md": {"quiz_exclusions"},
}
assert set(body_changes) == {
    "kanji/器.md", "kanji/審.md", "kanji/御.md", "kanji/雅.md", "kanji/霊.md",
    "words/陳列.md", "words/陶器.md",
}''')
replace('assert len(paths) == 7 and len(runtime) == 5',
        'assert len(paths) == 11 and len(runtime) == 7')
replace('"dictionaryPackets", "curatedProjection", "changedReusedPassages", "sources"):',
        '"dictionaryPackets", "curatedProjection"):')
replace('    assert ledger[key] == prior[key], key',
        '''    assert ledger[key] == prior[key], key
assert {key for key in ledger.keys() | prior.keys() if ledger.get(key) != prior.get(key)} == {
    "wordQuizAudit", "sources", "changedReusedPassages",
}
assert ledger["changedReusedPassages"][:len(prior["changedReusedPassages"])] == prior["changedReusedPassages"]
assert len(ledger["changedReusedPassages"]) == len(prior["changedReusedPassages"]) + 4''')
replace('    "changedSharedDistractor": "Only 鎮 changes 詰 to 銅. Meaning and reading option selection share that list; corrected reading and reverse evidence is supplied.",',
        '    "changedDirectGuard": "Only the 陳列–展覧会 direct exclusion changes a header. Titles, readings, curation, levels, identities, tags and fixed distractors are unchanged.",')
replace('counterparts = ["kanji/銅.md", "kanji/詰.md", "words/紛糾.md", "words/視聴.md"]',
        'counterparts = ["words/展覧会.md"]')
replace('extra = ET.parse(F / "b199-review-fix-families.xml").getroot()',
        'extra = ET.parse(F / "b199-review-families.xml").getroot()')
replace('ids = ["1175380", "1312070", "1451020", "1505040", "1380250", "1852260"]',
        'ids = ["1432210", "1440660", "1694870", "1893380", "1983990", "2056470", "2736430", "2844111"]')
replace('save("supplemental-family-selection.json", (F / "b199-review-fix-selection.json").read_bytes())',
        '''save("supplemental-family-selection.json", (F / "b199-review-family-selection.json").read_bytes())
save("frozen-01.txt", (F / ("b199-packet-" + initial[:12]) / "frozen-01.txt").read_bytes())
access = load("b199-private-source-access.json")
assert access["snapshot"] == initial
for row in access["sources"]:
    assert sha((F / row["privateHtml"]).read_bytes()) == row["sha256"]
    if "privateInspectionText" in row:
        assert sha((F / row["privateInspectionText"]).read_bytes()) == row["inspectionSha256"]
for row in access["formationImages"]:
    assert sha((F / row["privateImage"]).read_bytes()) == row["sha256"]
save("private-source-access.json", encode(access))
save("base-census.json", (F / "b199-base-census.json").read_bytes())''')
source = source.replace("b199-render-review-fixes", "b199-render-corrected")
source = source.replace("b199-scroll-review-fixes", "b199-review-scroll")
source = source.replace("b199-gates-review-fixes", "b199-gates-review")
replace('    table, = [row for row in scroll["records"] if row["article"] == name]',
        '''    tables = [row for row in scroll["records"] if row["article"] == name]
    assert len(tables) == int(name.startswith("kanji/"))''')
replace('("b199-review-scroll", table)]:', '("b199-review-scroll", table) for table in tables]:')
replace('    "authorInspection": "All six corrected full pages and three real right-edge table captures inspected. The prior 23 new articles at both widths remain input-bound for unchanged bodies.",',
        '    "authorInspection": "All fourteen corrected full pages and five real right-edge table captures were inspected. The original unchanged bodies remain input-bound; these are not new native-device captures.",')
replace('assert len(k["pairs"]) == 103 and len(w["pairs"]) == 125',
        'assert len(k["pairs"]) == 103 and len(w["pairs"]) == 42')
start = source.index('chunks("review-pairs",')
end = source.index('delta = load(', start)
source = source[:start] + '''
compact = {}
for phase, record in (("before", pair_before), ("corrected", pair_after)):
    compact[phase] = {key: record[key] for key in (
        "initialSnapshot", "gitHead", "contentVersion", "poolCounts", "headerSha256",
        "successful", "testsRun", "failures", "errors", "limits")}
    compact[phase]["cases"] = {}
    for name, row in record["cases"].items():
        compact[phase]["cases"][name] = {
            "kind": row["kind"], "pair": row["pair"], "guarded": row["guarded"],
            "partial": [{"target": item["target"], "draws": len(item["draws"]),
                         "pairCoPresenceDraws": item["pairCoPresenceDraws"],
                         "firstDraw": item["draws"][0]} for item in row["partial"]],
            "full": [{"target": item["target"], "samples": item["samples"],
                      "pairCoPresenceSeeds": item["pairCoPresenceSeeds"],
                      "distinctLabels": len(item["labels"])} for item in row["full"]],
        }
compact["rawEvidence"] = {
    name: sha((F / name).read_bytes())
    for name in ("b199-review-pairs-before.json", "b199-review-pairs-committed.json")}
save("pair-regression-compact.json", encode(compact))
''' + source[end:]
start = source.index('chunks("new-word-labels",')
end = source.index('new_kanji = ', start)
source = source[:start] + '''
# Share duplicate displayed labels without dropping any target-to-label relation.
reverse = {}
for target, labels in label_map.items():
    for label in labels:
        reverse.setdefault(label, set()).add(target)
groups = {}
for label, targets in reverse.items():
    groups.setdefault(tuple(sorted(targets)), []).append(label)
reconstructed = {target: set() for target in label_map}
group_index, blocks = [], []
for index, (targets, labels) in enumerate(sorted(groups.items()), 1):
    group_id = f"G{index:02}"
    labels = sorted(labels)
    group_index.append({"id": group_id, "targets": list(targets), "labelRows": len(labels)})
    header = f"GROUP {group_id}; applies to EACH target: {', '.join(targets)}\\nCANDIDATE :: DISPLAYED TITLE\\n"
    block = header
    for name, title in labels:
        line = f"{name} :: {title}\\n"
        if len((block + line).encode()) > 15000:
            blocks.append(block + "\\n")
            block = header
        block += line
        for target in targets:
            reconstructed[target].add((name, title))
    blocks.append(block + "\\n")
assert reconstructed == {target: set(labels) for target, labels in label_map.items()}
chunks("new-word-labels", blocks=blocks)
outside = {target: set() for target in label_map}
for row in w["targets"] + unguarded["targets"]:
    if row["target"] in outside:
        outside[row["target"]].update(
            (item["word"], item["title"]) for item in row["sampledOutsidePrintedTier"])
save("new-word-label-index.json", encode({
    "targetCounts": {target: len(labels) for target, labels in sorted(label_map.items())},
    "uniqueDisplayedLabelRows": len(reverse),
    "targetLabelRelations": sum(map(len, label_map.values())),
    "groups": group_index,
    "sampledOutsideModeledTiers": {target: sorted(labels) for target, labels in sorted(outside.items())},
    "encoding": "Each label in a group applies to every named target. Exact reconstruction of all fifteen original target sets is asserted; grouping removes duplicated text, not coverage.",
    "limits": "Modeled cutoff tiers plus separately enumerated sampled outside-tier labels; not exhaustive arbitrary-pool or native reachability.",
}))
''' + source[end:]
replace('save("metadata-delta.json", (F / "b199-review-checks/b199-meta-delta-863bba5d5ea68add.json").read_bytes())',
        '''save("metadata-delta.json", (F / "b199-review-checks/b199-meta-delta-863bba5d5ea68add.json").read_bytes())
save("metadata-context.json", (F / "b199-review-checks/b199-meta-context-863bba5d5ea68add.json").read_bytes())
save("readability-reconciliation.json",
     (F / "b199-review-readability-reconciliation-863bba5d5ea68add/receipt.json").read_bytes())''')
start = source.index('save("correction-hypotheses.txt",')
end = source.index('contents = ', start)
source = source[:start] + '''
save("correction-hypotheses.txt",
     "Confirm against the actual evidence, not agreement with the writer.\\n"
     "陳列 now excludes 展覧会 directly. The new family1440660 is supplied in full. "
     "The real one-edge delta, not the all-guards-removed comparison, adds no modeled or sampled labels "
     "for either target; four-card forward, reverse and third-target cases are supplied separately.\\n"
     "雅 now acknowledges the independently attested noun/な-adjective uses of みやび; its recognition-only "
     "selection is unchanged. 審 and 器 now include the added companion kanji. 御 allocates み in 御霊 "
     "explicitly, without changing its legacy curation.\\n"
     "陶器 now neutrally says that すえき is written 須恵器 or 陶器. The original did not assert usual spelling. "
     "JMdict1983990 orders 須恵器 first, while the actual Seisenban headed entry is 陶器・須恵器; "
     "neither order alone proves frequency. Reassess the original defect classification using that precise "
     "claim rather than treating the optional neutral rewrite as proof the old sentence was incorrect. "
     "Do not add an unsupported usually claim.\\n"
     "霊 adds the optional archaic and sense qualifications, distinguishing standalone readings from "
     "the current compound リョウ. Other optional notes remain optional and unchanged.\\n"
     "All three initial reviews are preserved separately. Read only your own original facet report.\\n")
save("evidence-summary.txt",
     f"Snapshot {final}, contentVersion {manifest['contentVersion']}. Signed local, NOT published.\\n"
     "Ten new kanji, fifteen new words, thirteen retained kanji,28 reciprocal mappings. "
     "Twenty-one reading dispositions:15 selected and6 recognition-only. The15 offered keys are "
     "card-qualified; レイ and リョウ repeat across cards, so they are not15 globally distinct kana strings.\\n"
     "The selected source packet now has134 complete families, adding1440660. The consolidated "
     "inspection inventory has238 distinct families; pendingFamilyParts is0. "
     "Counts of supplied sources do not prove any reviewer's reads.\\n"
     "Raw corrected-tree gates retain audit1,quiz_safety0,reading_exposure0,reading_options1,lint1,"
     "meta_scan0,word_quiz0,budget0,grammar0. The original audit failure was the four unrecorded new "
     "retained edits on 器/審/御. The ledger now records them and the unchanged official audit passes. "
     "Do not relabel the first run green. Legacy lint has27 errors/29 warnings:17 obsolete new "
     "structure/phonetic diagnostics,10 remaining inherited errors and29 inherited warnings. "
     "The exact inherited 御 missingみ- row error is resolved; no other baseline error is waived.\\n"
     "The separate strict metadata assertion remains exit1 on the two bibliography-title matches "
     "in 陵 and 隆. Raw receipts retain dirty-input attribution and the contextual reconciliation. "
     "The metadata runner's first missing-n1lib import error is preserved; the existing wrapper, "
     "not an installation or silent fallback, supplied the required context.\\n"
     "All25 new articles and37/38 whole touched articles pass readability. The only whole-file "
     "failure is unchanged 審 filler; its exact baseline also fails and both changed passages pass.\\n"
     "Current bounded ports cover42 word direct pairs,84 directional partial checks,16800 full draws "
     "and16800 before/after partial draws;103 kanji pairs,309 partial cases,61800 before/after partial "
     "draws and10200 full draws. These are models, not native execution or wrong-answer counts. "
     "All15 new word-reading targets have zero attested wrong keys in1500 samples. The raw kanji "
     "reading scanner still reports陣/ちん,陶/よう,霊/ろう; the slot-aware supported-pool model "
     "has no drawable witness. The earlier44 focus pools are unchanged-input evidence, not a fresh native run.\\n"
     "Complete grouped label shards preserve every modeled label relation for all15 new words, "
     "with outside-tier samples listed separately. They do not prove every secondary sense of every "
     "old article, every custom pool or future corpus. All10 new kanji have actual choice records.\\n"
     "All11189 committed runtime hashes match; four indexed packages rebuild deterministically "
     "and contain11190 entries including the manifest. No future CI, GitHub ZIP, installed loader, "
     "Android/native-font/phone or touch acceptance is claimed.\\n"
     "Accepted-base Git-object census confirms1008/1228 delivered (1002 N1+6 N2),220 absent "
     "(25 Joyo+195 name-use). The ten unpublished cards are not yet counted delivered.\\n")
save("overview.txt",
     f"B199 original-reviewer confirmation, not a fresh blind review.\\nInitial {initial}\\nCorrected {final}\\nBase {base}\\n"
     "Every facet: overview.txt,learner.diff,all articles-*.txt,your own original-<facet>.txt,"
     "selector-binding.json,evidence-summary.txt,correction-hypotheses.txt. Never read a peer facet's report.\\n"
     "Correctness: also original-correctness-erratum.txt,families-*.txt,counterparts-*.txt,frozen-01.txt,"
     "private-source-access.json. Inspect the actual bound source caches or fresh public entries to close "
     "your original external-source uncertainties: ten Kanjipedia entries and the nine headed dictionary "
     "blocks, including formation images when relevant. The *-inspection.txt files are actual headed "
     "entry text, not author observations; raw HTML and original public URLs are also available. "
     "This access is in scope. Use normal permissions; do not bypass a denial. No full proprietary entry "
     "may be copied into a report or publication. Record exact entries/headings and short evidence only.\\n"
     "Consistency/quiz safety: also complete source-record shards/diff,counterparts,families,"
     "new-word-label-index and every new-word-labels shard,new-kanji-choices,all-pair-summary,"
     "pair-regression-compact,word-meaning-delta,base-census,metadata-delta/context,manifest/package "
     "and relevant current reading/reverse gate evidence. Grouped labels remove repetition only; "
     "each row applies to EACH named target, and all target sets are reconstructed exactly. "
     "Close your original bounded coverage gaps by actual reads; preserve unexamined limits.\\n"
     "Comprehensibility: render-binding.json,readability-reconciliation.json and all19 bound images "
     "(14 complete desktop/mobile pages and5 real right-edge reading tables).\\n"
     "Use one tool request per response and inspect its result before the next request. No batching,"
     "parallel calls,delegation or peer reports. Stop and report a permission denial, never work around it.\\n"
     "Classify each original finding as resolved/partially resolved/unresolved/withdrawn/optional; "
     "keep separate scoped-coverage and assigned-facet verdicts. State actual read/image extents, "
     "observable model and remaining limitations. A narrow clean correction review does not "
     "retroactively certify unreviewed original claims. Send one complete report to the writer.\\n")
''' + source[end:]
exec(compile(source, str(F / "b199-confirm-packet-effective.py"), "exec"))
