"""Supply exact B199 checks without hiding their failures or execution scope."""
from pathlib import Path

files = Path(__file__).parent
template = (files / "b191_packet.py").read_text("utf-8")
prefix = template.split('new = [f"kanji/')[0]
prefix = prefix.replace("b191", "b199").replace("batch-191", "batch-199").replace('"191"', '"199"')
prefix = prefix.replace('"b199-packet-"', '"b199-mechanical-"')
exec(compile(prefix, "B199 mechanical packet setup", "exec"))

new = [f"kanji/{char}.md" for char in ledger["membership"]]
new += sorted({row["article"] for row in ledger["supportMappings"] if row["newArticle"]})
reused = sorted({row["article"] for row in ledger["changedReusedPassages"]})
assert len(new) == 25 and len(reused) == 13
version = manifest["contentVersion"]
proof_names = [
    "b199-local-proofs.json", "b199-reverse-kanji.json", "b199-word-reading-proof.json",
    "b199-kanji-meaning-proof.json", "b199-native-source-binding.json",
    "b199-unguarded-meaning.json", "b199-evidence/author-final-binding.json",
    "b199-reading-regression-initial.json", "b199-reading-regression-author-final.json",
    "b199-reading-reconciliation.json", "b199-meta-delta-d8e321350e32b0bd.json",
    "b199-meta-context-d8e321350e32b0bd.json",
    f"b199-readability-{version}.json",
    "b199-readability-reconciliation-d8e321350e32b0bd/receipt.json",
]
for name in proof_names:
    value = json.loads((files / name).read_bytes())
    if name == "b199-local-proofs.json":
        for row in value["verifiedLegacyStructureErrors"]:
            row.pop("disposition", None)
    if name.endswith("author-final-binding.json"):
        value.pop("authorVisualObservations")
    title = "readability-baseline-context" if name.endswith("/receipt.json") else Path(name).stem
    json_document(title, value)
for name in ("audit", "quiz_safety", "reading_exposure", "reading_options", "lint",
             "meta_scan", "word_quiz", "budget", "grammar"):
    document("gate-" + name, (files / "b199-gates-candidate" / (name + ".txt")).read_text("utf-8"))
document("author-to-candidate-diff", (files / "b199-author-candidate.diff").read_text("utf-8"))

actual_delta = json.loads((files / "b199-overlap-regression-after.json").read_bytes())
assert {(row["target"], row["forbidden"], row["originalSampledCoPresence"])
        for row in actual_delta["fullPoolChecks"] if row["originalSampledCoPresence"]} == {
            ("悪霊", "悪魔", 100), ("悪魔", "悪霊", 100)
        }
start = template.index("meaning = json.loads(")
end = template.index('for name in ("b191-native-Words.kt"', start)
deduplicate = template[start:end].replace("b191", "b199")
deduplicate = deduplicate.replace(
    'assert {Path(n).stem for n in new if n.startswith("words/")} <= unique.keys()',
    '''unguarded = json.loads((files / "b199-unguarded-meaning.json").read_bytes())
assert unguarded["snapshot"] == snapshot
for row in unguarded["targets"]:
    assert row["target"] not in unique
    unique[row["target"]] = {key: value for key, value in row.items() if key != "target"}
assert {Path(n).stem for n in new if n.startswith("words/")} <= unique.keys()''',
)
deduplicate = deduplicate.replace(
    'ids = {w: f"L{i:04d}" for i, w in enumerate(sorted(labels), 1)}',
    '''for row in actual_delta["actualDeltaTargets"]:
    for field in ("newAtPrintedCutoff", "newSampledLabels", "sampledOutsidePrintedTier"):
        for candidate in row[field]:
            assert candidate["word"] not in labels or labels[candidate["word"]] == candidate["title"]
            labels[candidate["word"]] = candidate["title"]
ids = {w: f"L{i:04d}" for i, w in enumerate(sorted(labels), 1)}''',
)
deduplicate = deduplicate.replace(
"It does not identify which inside-tier candidates were sampled.",
"Pair vectors do not identify all inside-tier sampled candidates; the two unpaired targets retain sampledLabels. The separate actual ten-edge delta is also included in the label union.",
)
exec(compile(deduplicate, "B199 exact meaning-vector compaction", "exec"))
new_word_names = {Path(name).stem for name in new if name.startswith("words/")}
json_document("meaning-target-index", {
    "snapshot": snapshot,
    "targets": [
        {
            "target": target, "newWord": target in new_word_names,
            "vectorFile": f"meaning-reach-{index:02d}-01.txt",
            "counts": {field: len(value) for field, value in row.items()},
        }
        for index, (target, row) in enumerate(sorted(unique.items()), 1)
    ],
    "limits": "Vector files can have continuation shards. Consult the packet inventory, not only the first file.",
})
kanji = json.loads((files / "b199-kanji-meaning-proof.json").read_bytes())
new_kanji_choices = [row for row in kanji["fullPoolChecks"] if row["target"] in ledger["membership"]]
assert len(new_kanji_choices) == 10
json_document("new-kanji-choices", new_kanji_choices)
json_document("actual-ten-edge-delta", {
    key: value for key, value in actual_delta.items() if key != "actualDeltaTargets"
})
delta_fields = ("newAtPrintedCutoff", "newSampledLabels", "sampledOutsidePrintedTier")
json_document("actual-ten-edge-vectors", [
    {key: value for key, value in row.items() if key not in delta_fields}
    | {field: [ids[item["word"]] for item in row[field]] for field in delta_fields}
    for row in actual_delta["actualDeltaTargets"]
])
before_delta = json.loads((files / "b199-overlap-regression-before.json").read_bytes())
json_document("actual-ten-edge-before", {
    key: value for key, value in before_delta.items() if key != "actualDeltaTargets"
})

for name in (
    "b192-native-Words.kt", "b192-native-QuizBuilder.kt", "b192-native-KanjiReadings.kt",
    "b199_checks.py", "b193_checks.py", "b199_analysis.py",
    "b192-word-reading-effective.py", "b173_word_reading_proof.py",
    "b191_extra_proofs.py", "b190-kanji-meaning-effective.py",
    "b190_meaning_regressions.py", "b176_meaning_regressions.py",
    "b173_meaning_regressions.py", "b190-reverse-effective.py", "b171_reverse_kanji.py",
    "b199_unguarded_meaning.py", "b196_unguarded_meaning.py",
    "b199_overlap_regression.py", "b199_author_binding.py",
):
    document(Path(name).stem + "-code", (files / name).read_text("utf-8"))
for name in ("reading_options.py", "reading_exposure.py"):
    document(name[:-3] + "-code", text("docs/n1-handoffs/2026-11-25/code/lean/" + name))

manifest_record = json.loads((files / f"b199-manifest-{snapshot[:12]}.json").read_bytes())
assert manifest_record["snapshot"] == snapshot and manifest_record["verifiedRuntimeHashes"] == 11189
json_document("manifest", manifest_record)
package_text = (files / f"b199-package-check-{snapshot[:12]}.txt").read_text("utf-8-sig")
assert snapshot in package_text and "total 11190 files" in package_text
document("package-check", package_text)
json_document("proof-files", {
    "snapshot": snapshot, "contentVersion": version,
    "files": {
        name: sha((files / name).read_bytes()) for name in proof_names + [
            "b199-meaning-regressions.json", "b199-overlap-regression-before.json",
            "b199-overlap-regression-after.json",
        ]
    },
    "limits": "Preserve the original execution attribution. The author binding distinguishes fresh candidate runs from unchanged-input reuse. No scorecard or independent findings are supplied.",
})
json_document("render-evidence", {
    "snapshot": snapshot, "contentVersion": version,
    "originalRenderedContentVersion": "d8e321350e32b0bd",
    "captures": str(files / "b199-render-author-final"),
    "captureRecordSha256": sha((files / "b199-render-author-final/results.json").read_bytes()),
    "scroll": str(files / "b199-scroll-author-final"),
    "scrollRecordSha256": sha((files / "b199-scroll-author-final/results.json").read_bytes()),
    "inventory": str(files / "b199-preview/inventory.json"),
    "renderer": "GitHub GFM plus local responsive CSS in headless Edge",
    "desktop": [1280, 900], "mobile": [390, 844],
    "articles": 38, "capturesCount": 76, "kanjiTables": 23,
    "binding": "All 38 rendered body inputs are identical. The seven changed exclusion headers are removed before rendering; no new screenshot execution is claimed.",
    "limits": "Browser evidence, not native Android, phone, native fonts or touch-discoverability acceptance.",
})
put("snapshot.txt", f"""B199 mechanical supplement for {snapshot}, contentVersion {version}.
Common immutable sample: b199-packet-{snapshot[:12]}, 25 new and 13 reused articles, 133 complete dictionary families. This supplement supplies evidence, not reviewer findings or author adjudication.
Meaning vectors are exactly deduplicated: {len(unique)} target vectors and {len(labels)} distinct labels. The label union includes every current modeled and sampled candidate plus every label in the separate actual ten-edge delta, without semantic filtering. Use meaning-target-index to locate all fifteen new targets. Complete continuation shards. The original full proofs remain available beside this directory; their hashes are bound.
Thirteen new words participate in 41 direct-pair regressions and 82 directional partial fixtures; 16,400 full-pool and 16,400 before/after partial draws. The two unpaired targets 奴隷 and 陪審 have a separate fresh 200-draw proof at this exact commit. The broad pair proof removes all fifteen new words' exclusions for its counterfactual, not a public base.
The actual ten-edge comparison is separately bound to immutable author draft d8e321350e32b0bd. Its thirty four-card fixtures have 960 before co-presences and zero after. Only 悪霊–悪魔 was observed in the full-pool samples before (100/100 both ways); other pairs have reduced-pool evidence, not asserted production witnesses. After the guard, 悪霊's approximate tier grows from three to 1,839 labels, with 1,837 newly reported at that cutoff and 96 newly sampled labels. This expansion is visible in the unfiltered vectors; zero guarded pairs does not certify the other meanings. 女性 retains 38 sampled outside-tier labels, not newly introduced by this delta. Co-presence is not a count of wrong answers.
Kanji proof: 103 direct pairs, 309 partial checks, 61,800 before/after partial draws and 10,200 full-pool draws over 102 targets. new-kanji-choices gives the actual sampled labels for all ten new kanji. Those choices and reading pools are different mechanisms.
The fresh candidate word-reading, reverse, kanji-meaning, word-pair, unpaired-word, raw gates, local lint reconciliation, readability and committed archive/package runs are bound to the clean signed candidate. The earlier focused reading proof retains its original identity: all 2,008 kanji headers and the full raw reading diagnostics are unchanged. Metadata keeps its null-snapshot draft identity and two dictionary-name matches; all 23 scan inputs and the raw scan are identical.
Reading exposure: zero supported N1/All production, Starter padded or one-holder hits; fifteen latent inventories. Initial 陣/チン, 陶/ヨウ and 霊/ロウ curation had 34 witnesses in the 44-pool focused model; the retained corrected run has zero. Raw reading_options still reports three problems because its fallback-superset analysis does not subtract filled curated slots. Inspect the two implementations and full raw outputs; this is not a green raw command.
Raw legacy lint remains red: 28 errors/29 warnings. The local reconciliation separates seventeen new obsolete schema/phonetic-field errors from eleven inherited errors and 29 inherited warnings. Fresh whole-file readability has one unchanged 審 filler failure; all 25 new articles pass, and the added 審 backlink passed separately. The original failed metadata strict assertion and its contextual explanation are supplied, not discarded.
Local committed archive: 11,189 matching runtime hashes, 35 additions, 13 modifications, no removals. Four deterministic content packages passed their existing guards. No future CI, immutable GitHub ZIP, publication or live-loader result follows.
Retained Android source is 3944f78a8a812e8e1c3ec5c3825eaf05dcbacab5, with source/caller receipts. These are Python projections, not native execution; full-stack option pools are not SRS queues. Arbitrary custom/partial/multi-holder pools and every older target are not certified.
All 38 rendered body inputs are unchanged from d8e321350e32b0bd. Its 76 browser captures and 23 mobile table-edge traces are bound, not presented as newly captured. Inspect relevant images using their ordinary permissions and report the actual visual scope.
Read original files for details outside the compaction. Report actual scope and limitations; hashes do not establish comprehension. Complete truncated reads, stop on denied access, and keep tool calls serial. Do not read other reviewers' reports or the author's scorecards.
""")
inventory = {
    path.name: {
        "bytes": path.stat().st_size, "sha256": sha(path.read_bytes()),
        "lines": len(path.read_text("utf-8").splitlines()),
    }
    for path in sorted(packet.iterdir())
}
(packet / "inventory.json").write_text(
    json.dumps(inventory, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n"
)
print(json.dumps({
    "snapshot": snapshot, "packet": str(packet), "files": len(inventory),
    "meaningTargets": len(unique), "distinctMeaningLabels": len(labels),
}, ensure_ascii=False))
