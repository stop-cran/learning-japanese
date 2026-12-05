"""Supply exact bounded evidence without author adjudication or peer findings."""
from pathlib import Path

F = Path(__file__).parent
template = (F / "b191_packet.py").read_text("utf-8")
prefix = template.split('new = [f"kanji/')[0]
prefix = prefix.replace("b191", "b201").replace("batch-191", "batch-201").replace('"191"', '"201"')
prefix = prefix.replace('"b201-packet-"', '"b201-mechanical-"')
exec(compile(prefix, "B201 mechanical packet setup", "exec"))
assert snapshot == "39c357fdff8467546d66eb18c2460b8c25e2408a"
version = manifest["contentVersion"]
assert version == "41929426ecf19223"

proof_names = [
    "b201-local-proofs.json", "b201-reverse-kanji.json", "b201-word-reading-proof.json",
    "b201-kanji-meaning-proof.json", "b201-native-source-binding.json",
    f"b201-meta-delta-{version}.json", f"b201-readability-{version}.json",
]
for name in proof_names:
    value = json.loads((files / name).read_bytes())
    if name == "b201-local-proofs.json":
        for row in value["verifiedLegacyStructureErrors"]:
            row.pop("disposition", None)
    json_document(Path(name).stem, value)
for name in ("audit", "quiz_safety", "reading_exposure", "reading_options", "lint",
             "meta_scan", "word_quiz", "budget", "grammar"):
    document("gate-" + name, (files / "b201-gates-labels" / (name + ".txt")).read_text("utf-8"))
for prefix_name, file_name in (
    ("unittest", "b201-unittest-labels.txt"), ("pre-freeze-validate", "b201-pre-freeze-validate.log"),
    ("pre-freeze-manifest", "b201-pre-freeze-manifest.log"),
    ("focused-label-red", "b201-label-guards-red.txt"),
    ("focused-label-green", "b201-label-guards-green.txt"),
    ("focused-curation-red", "b201-curation-red.txt"),
    ("focused-curation-green", "b201-curation-labels-green.txt"),
):
    document(prefix_name, (files / file_name).read_text("utf-8-sig"))

label_folder = files / "b201-labels-final"
label_inventory = json.loads((label_folder / "inventory.json").read_bytes())
for name, row in label_inventory.items():
    raw = (label_folder / name).read_bytes()
    assert sha(raw) == row["sha256"]
    put(name, raw.decode("utf-8"))
meaning = json.loads((files / "b201-meaning-regressions.json").read_bytes())
assert len(meaning["pairs"]) == 40 and len(meaning["partialPoolChecks"]) == 80
json_document("meaning-pairs", {
    key: meaning[key] for key in ("nativeRevision", "pairs", "partialPoolChecks", "limits")
})
unguarded = json.loads((files / "b201-unguarded-meaning-labels.json").read_bytes())
json_document("unguarded-meaning", unguarded)
followup = json.loads((files / "b201-meaning-followup-labels.json").read_bytes())
headers = followup.pop("allBaselineWordHeadersUnchanged")
assert len(headers) == 5778
followup["exactBaseWordHeaderCount"] = len(headers)
followup["rawReportPath"] = str(files / "b201-meaning-followup-labels.json")
followup["rawReportSha256"] = sha((files / "b201-meaning-followup-labels.json").read_bytes())
json_document("actual-base-and-third-target", followup)
delta = json.loads((files / "b201-final-author-delta.json").read_bytes())
json_document("final-label-delta", {key: delta[key] for key in
                                  ("added", "removed", "existingTargets",
                                   "unpairedTargetVectorsUnchanged", "freshUnpairedProofSha256")})
json_document("formatting-and-caption", {key: delta[key] for key in
                                       ("whitespace", "kanjiProofCaptionErratum")})
json_document("label-index", {
    "targets": sorted({row["target"] for row in meaning["targets"]} | {"麻酔"}),
    "labels": 2911, "reversePairs": 900, "labelInventorySha256": sha((label_folder / "inventory.json").read_bytes()),
    "method": "Exact unfiltered label and per-target vector files. Includes all eight new words and all twenty-five old guard counterparts; reverse-meaning files include every reported pair.",
    "limits": "The unpaired 麻酔 vectors were carried from curation, then freshly recomputed and proved identical. Labels and finite draws do not establish linguistic safety.",
})

binding = json.loads((files / "b201-native-source-binding.json").read_bytes())
native_directory = Path(binding["sourceDirectory"])
for row in binding["sourceFiles"]:
    raw = (native_directory / row["file"]).read_bytes()
    assert sha(raw) == row["sha256"]
    document("android-" + Path(row["file"]).stem, raw.decode("utf-8"))
document("android-caller-diff", (native_directory / "changes.diff").read_text("utf-8"))
for name in (
    "b201_checks.py", "b193_checks.py", "b201_analysis.py", "b201_labels_checks.py",
    "b201_native_guards.py", "b200_native_guards.py", "b201_native_label_delta.py",
    "b192-word-reading-effective.py", "b173_word_reading_proof.py",
    "b191_extra_proofs.py", "b190-kanji-meaning-effective.py",
    "b190_meaning_regressions.py", "b176_meaning_regressions.py",
    "b173_meaning_regressions.py", "b190-reverse-effective.py", "b171_reverse_kanji.py",
):
    document(Path(name).stem + "-code", (files / name).read_text("utf-8"))
for name in ("reading_options.py", "reading_exposure.py"):
    document(name[:-3] + "-code", text("docs/n1-handoffs/2026-11-25/code/lean/" + name))

native_runs = {}
for label in ("red-counterfactual", "green-curation", "red-incremental-labels", "green-labels"):
    location = files / "b201-native-guards" / label
    raw = (location / "report.json").read_bytes()
    value = json.loads(raw)
    word_hashes = value.pop("allWordHashes", {})
    effective_hashes = value.pop("effectiveWordHashes", {})
    for leaf, key in (("stdout.tsv", "stdoutSha256"), ("stderr.txt", "stderrSha256"),
                      ("pairs.tsv", "pairsSha256")):
        assert sha((location / leaf).read_bytes()) == value[key]
    if "wordInputSha256" in value:
        assert sha((location / "words.bin").read_bytes()) == value["wordInputSha256"]
    if label == "green-labels":
        assert value["contentVersion"] == version and value["manifestSha256"] == sha(blob("manifest.json"))
        assert word_hashes == {name: digest for name, digest in manifest["files"].items()
                               if name.startswith("words/") and name.endswith(".md")}
        assert value["exitCode"] == 0
    value["rawReportPath"] = str(location / "report.json")
    value["rawReportSha256"] = sha(raw)
    value["wordHashCount"] = len(word_hashes)
    value["effectiveWordHashCount"] = len(effective_hashes)
    value["lastStdoutLine"] = (location / "stdout.tsv").read_text("utf-8").splitlines()[-1]
    json_document("native-" + label, value)
    document("native-" + label + "-stdout", (location / "stdout.tsv").read_text("utf-8"))
    document("native-" + label + "-stderr", (location / "stderr.txt").read_text("utf-8"))
    native_runs[label] = {"reportSha256": sha(raw), "lastStdoutLine": value["lastStdoutLine"],
                          "exitCode": value["exitCode"]}
document("native-case-pairs", (files / "b201-native-guards/green-labels/pairs.tsv").read_text("utf-8"))
document("native-extracted-harness", (files / "b200-native-guards/compiler/Replay.kt").read_text("utf-8"))
original_native = files / "issue73-supported-integrity-1a6dd734e8ab/native-source"
json_document("native-extraction-provenance", json.loads((original_native / "provenance.json").read_bytes()))
json_document("native-run-index", {
    "runs": native_runs, "sourceDirectory": str(original_native),
    "scope": "Extracted c253e650 parser/entity/WordQuizBuilder, unchanged LF-normalized prefix, disclosed stand-ins.",
    "limits": "Original 27-case RED is a constructed unguarded fixture. Incremental 40-case RED uses the actual preserved curation input. Neither is a public baseline or a linguistic judgment.",
})

manifest_record = json.loads((files / f"b201-manifest-{snapshot[:12]}.json").read_bytes())
assert manifest_record["snapshot"] == snapshot and manifest_record["verifiedRuntimeHashes"] == 11243
json_document("manifest", manifest_record)
package_text = (files / f"b201-package-check-{snapshot[:12]}.txt").read_text("utf-8-sig")
assert snapshot in package_text and "total 11244 files" in package_text
document("package-check", package_text)
json_document("proof-bindings", {
    "snapshot": snapshot, "baseCommit": ledger["baseCommit"], "contentVersion": version,
    "files": {name: sha((files / name).read_bytes()) for name in proof_names + [
        "b201-meaning-regressions.json", "b201-meaning-followup-labels.json",
        "b201-author-draft-labels.json", "b201-author-draft-author-checked.json",
        "b201-native-guards/green-labels/report.json", "b201-final-author-delta.json",
    ]},
    "timing": "Bounded author proofs used unchanged runtime bytes before signing. Only source documentation changed in the final author capture. Committed archive and packages use this exact signed candidate.",
})
json_document("render-evidence", {
    "snapshot": snapshot, "contentVersion": version,
    "captures": str(files / "b201-render-labels"),
    "captureRecordSha256": sha((files / "b201-render-labels/results.json").read_bytes()),
    "scroll": str(files / "b201-scroll-labels"),
    "scrollRecordSha256": sha((files / "b201-scroll-labels/results.json").read_bytes()),
    "previewInventory": str(files / "b201-preview-labels/inventory.json"),
    "pairedDossier": str(files / "b201-render-dossier-labels"),
    "pairedInventorySha256": sha((files / "b201-render-dossier-labels/inventory.json").read_bytes()),
    "renderer": "GitHub GFM plus local responsive CSS; headless Microsoft Edge",
    "desktop": [1280, 900], "mobile": [390, 844], "articles": 23, "capturesCount": 46, "kanjiTables": 12,
    "limits": "Browser evidence, not native Android/phone, font, touch or accessibility acceptance. Inspect the actual images; hashes and geometry are not visual review.",
})
put("snapshot.txt", f"""B201 mechanical supplement for {snapshot}; contentVersion {version}.
Shared sample: b201-packet-{snapshot[:12]}, thirteen new and ten retained articles, 71 complete dictionary families. This supplement supplies evidence, not other reviewers' findings or author adjudication.

Word meanings: 40 direct pairs, 80 directional partial checks, 16,000 full-pool and 16,000 before/after partial draws. Forty third-target cases add 8,000 before/after draws. Exact unfiltered files cover 33 targets, 2,911 labels and 900 reverse meaning pairs. Eight new word targets are present, including unpaired 麻酔's fresh 100-draw proof. Consult exact per-target vectors: a union label is not necessarily offered for every target. Current cutoff tiers are approximations; sampled outside-tier labels are retained.
The separate actual-base proof checks all 5,778 old word headers, then compares twenty-five old counterparts across 5,000 before/after draws. Its full-pool baseline is accepted main, unlike the guard counterfactual. 沸く has 44 baseline and 50 current sampled labels outside its modeled tier, including 沸かす in both; do not treat a modeled cutoff as complete reachability or an old problem as a new B201 regression.
Kanji meanings: 17 direct pairs, 51 partial checks, 10,200 before/after partial draws and 1,900 full draws over nineteen targets. 麻 has no direct pair and is covered by the separate gate-quiz_safety output, not kanji-full. The original caption said ten new kanji although its input contained five; the regenerated caption is corrected and the original is preserved.
Word reading: eight targets, 800 draws, zero problems. Reverse kanji proof: ten fallback prompts, zero newly drawn meanings, sixteen reading checks and no new collisions. Reading exposure: zero supported production, Starter-padded or one-holder hits; seven latent hypothetical-pool cases remain explicit.

Native extracted JVM: 5,786 parsed words, forty cases, thirty-two targets, 2,560 partial and 1,024 full-pool draws per final run. The actual preceding curation input fails 52 partial summary rows (832 unsafe draws) plus four full-pool draws, giving 56 summarized failures. The final input gives zero. The first twenty-seven cases remain green in both. The earlier 306-failure RED is a different controlled fixture with all new-word guards removed; preserve that distinction. Three safe choices in a partial pool are valid, not grounds for unsafe backfill. Third-target evidence is the separate Python port.
All eleven native-source files bind c253e650ab5bdab2ceb1d20d2f5183dd7f40aa07 by rehashing retained exact-pin inputs, not fresh retrieval. Three selector bytes match older port inputs; historical labels remain unchanged. The retained caller delta passes typingHint into WordEntity, not WordCard. No Room/Compose, native import transaction, handset or linguistic certification is inferred.

Current validator/auditor and bounded quiz gates pass. Raw legacy lint is still red: thirteen errors/thirty-three warnings. Exact-base comparison separates eight new obsolete structure/phonetic-field errors and two verified aliases from unchanged five baseline errors/thirty-one warnings. Metadata adds no new whole-word omission; one new substring match refers to 上げ within 上げる. Two old 上 citations resolve; thirty-two whole findings remain. No new RareHan-range codepoints. Readability passes all twenty-three articles. The full suite reports 492 tests and OK; intentional fixture warnings remain in the full log.
Default whitespace checks flag six CRLF line ends in the two retained CRLF files 上/高. Exact base/current bytes establish no trailing ASCII spaces/tabs. The standard whitespace checks pass when CRLF is explicitly recognized; line endings were preserved rather than normalized.

The signed local Git archive verifies 11,243 runtime hashes: eighteen additions, ten modifications, zero removals. Four deterministic packages hold 11,244 files including the manifest. Public CI, downloaded delivery and publication remain separate.
All twenty-three bodies have current desktop/mobile captures and twelve table-right-edge wheel traces. Images are in b201-render-dossier-labels; report actual inspected scope, not merely screenshot inventory counts.
Keep reads/tool calls serial, complete truncated reads, use normal permissions and stop on denial. Do not read author scorecards, decision records or peer findings. Assigned facet and scoped coverage require separate verdicts; unassigned facets remain unreviewed.
""")
inventory = {
    path.name: {"bytes": path.stat().st_size, "sha256": sha(path.read_bytes()),
                "lines": len(path.read_text("utf-8").splitlines())}
    for path in sorted(packet.iterdir())
}
(packet / "inventory.json").write_text(json.dumps(inventory, ensure_ascii=False, indent=2) + "\n",
                                      "utf-8", newline="\n")
print(json.dumps({"snapshot": snapshot, "packet": str(packet), "files": len(inventory),
                  "meaningTargets": 33, "distinctMeaningLabels": 2911}))
