"""Supply B200's exact evidence without importing author or peer adjudication."""
from pathlib import Path

F = Path(__file__).parent
template = (F / "b191_packet.py").read_text("utf-8")
prefix = template.split('new = [f"kanji/')[0]
prefix = prefix.replace("b191", "b200").replace("batch-191", "batch-200").replace('"191"', '"200"')
prefix = prefix.replace('"b200-packet-"', '"b200-mechanical-"')
exec(compile(prefix, "B200 mechanical packet setup", "exec"))

new = [f"kanji/{char}.md" for char in ledger["membership"]]
new += sorted({row["article"] for row in ledger["supportMappings"] if row["newArticle"]})
reused = sorted({row["article"] for row in ledger["changedReusedPassages"]})
assert len(new) == 26 and len(reused) == 12
version = manifest["contentVersion"]
assert version == "0b9ae15a0c09faaf"
proof_names = [
    "b200-local-proofs.json", "b200-reverse-kanji.json", "b200-word-reading-proof.json",
    "b200-kanji-meaning-proof.json", "b200-native-source-binding.json",
    "b200-meta-delta-0b9ae15a0c09faaf.json", "b200-author-draft-integrity.json",
    "b200-readability-0b9ae15a0c09faaf.json", "b200-final-new-target-delta.json",
]
for name in proof_names:
    value = json.loads((files / name).read_bytes())
    if name == "b200-local-proofs.json":
        for row in value["verifiedLegacyStructureErrors"]:
            row.pop("disposition", None)
    if name == "b200-final-new-target-delta.json":
        value["limits"] = "Exact label-set comparison, not native execution or universal semantic safety."
    json_document(Path(name).stem, value)
for name in ("audit", "quiz_safety", "reading_exposure", "reading_options", "lint",
             "meta_scan", "word_quiz", "budget", "grammar"):
    document("gate-" + name, (files / "b200-gates-author-checked" / (name + ".txt")).read_text("utf-8"))
document("unittest", (files / "b200-unit-tests-author-checked.log").read_text("utf-8-sig"))
document("pre-freeze-validate", (files / "b200-pre-freeze-validate.log").read_text("utf-8-sig"))
document("pre-freeze-manifest", (files / "b200-pre-freeze-manifest.log").read_text("utf-8-sig"))

start = template.index("meaning = json.loads(")
end = template.index('for name in ("b191-native-Words.kt"', start)
deduplicate = template[start:end].replace("b191", "b200")
exec(compile(deduplicate, "B200 exact meaning-vector compaction", "exec"))
assert len(unique) == 105 and len(labels) == 4084
assert len(meaning["pairs"]) == 101 and len(meaning["partialPoolChecks"]) == 202
new_word_names = {Path(name).stem for name in new if name.startswith("words/")}
json_document("meaning-target-index", {
    "snapshot": snapshot,
    "targets": [
        {"target": target, "newWord": target in new_word_names,
         "vectorFile": f"meaning-reach-{index:02d}-01.txt",
         "counts": {field: len(value) for field, value in row.items()}}
        for index, (target, row) in enumerate(sorted(unique.items()), 1)
    ],
    "limits": "Vector files can have continuation shards. Consult the packet inventory."
})
kanji = json.loads((files / "b200-kanji-meaning-proof.json").read_bytes())
new_kanji_choices = [row for row in kanji["fullPoolChecks"] if row["target"] in ledger["membership"]]
assert len(new_kanji_choices) == 10
json_document("new-kanji-choices", new_kanji_choices)

native_dir = files / "b200-native-source-c253e650"
binding = json.loads((files / "b200-native-source-binding.json").read_bytes())
for row in binding["sourceFiles"]:
    raw = (native_dir / row["file"]).read_bytes()
    assert sha(raw) == row["sha256"]
    document("android-" + Path(row["file"]).stem, raw.decode("utf-8"))
document("android-caller-diff", (native_dir / "changes.diff").read_text("utf-8"))
for name in (
    "b200_checks.py", "b193_checks.py", "b200_analysis.py",
    "b192-word-reading-effective.py", "b173_word_reading_proof.py",
    "b191_extra_proofs.py", "b190-kanji-meaning-effective.py",
    "b190_meaning_regressions.py", "b176_meaning_regressions.py",
    "b173_meaning_regressions.py", "b190-reverse-effective.py", "b171_reverse_kanji.py",
):
    document(Path(name).stem + "-code", (files / name).read_text("utf-8"))
for name in ("reading_options.py", "reading_exposure.py"):
    document(name[:-3] + "-code", text("docs/n1-handoffs/2026-11-25/code/lean/" + name))

native_runs = {}
for label in ("red-corrected-runner", "green-followup", "red-two-additional", "green-all-32"):
    location = files / "b200-native-guards" / label
    raw = (location / "report.json").read_bytes()
    report = json.loads(raw)
    word_hashes = report.pop("allWordHashes")
    for leaf, key in (("stdout.tsv", "stdoutSha256"), ("stderr.txt", "stderrSha256"),
                      ("pairs.tsv", "pairsSha256"), ("words.bin", "wordInputSha256")):
        assert sha((location / leaf).read_bytes()) == report[key]
    if label == "green-all-32":
        assert report["contentVersion"] == version
        assert report["manifestSha256"] == sha(blob("manifest.json"))
        assert word_hashes == {name: digest for name, digest in manifest["files"].items()
                               if name.startswith("words/") and name.endswith(".md")}
        assert report["exitCode"] == 0
    report["rawReportPath"] = str(location / "report.json")
    report["rawReportSha256"] = sha(raw)
    report["wordHashCount"] = len(word_hashes)
    report["lastStdoutLine"] = (location / "stdout.tsv").read_text("utf-8").splitlines()[-1]
    json_document("native-" + label, report)
    document("native-" + label + "-stdout", (location / "stdout.tsv").read_text("utf-8"))
    document("native-" + label + "-stderr", (location / "stderr.txt").read_text("utf-8"))
    native_runs[label] = {"reportSha256": sha(raw), "lastStdoutLine": report["lastStdoutLine"],
                          "exitCode": report["exitCode"]}
document("native-case-pairs", (files / "b200-native-guards/green-all-32/pairs.tsv").read_text("utf-8"))
document("native-extracted-harness", (files / "b200-native-guards/compiler/Replay.kt").read_text("utf-8"))
original_native = files / "issue73-supported-integrity-1a6dd734e8ab/native-source"
json_document("native-extraction-provenance", json.loads((original_native / "provenance.json").read_bytes()))
json_document("native-run-index", {
    "runs": native_runs, "sourceDirectory": str(original_native),
    "scope": "Actual extracted c253e650 parser, entity mapping and WordQuizBuilder; same LF-normalized prefix before the replaced main.",
    "infrastructureAttempts": [
        {"directory": "b200-native-guards/dependency-check", "result": "No Java on PATH; no native result."},
        {"directory": "b200-native-guards/red", "result": "Compiler completed, runner serialization of WindowsPath failed; no native result."}
    ],
    "limits": "Recorded JVM runs, not Room/Compose/import-transaction/device evidence. RED failures test authored guard cases; linguistic validity remains for review."
})

manifest_record = json.loads((files / f"b200-manifest-{snapshot[:12]}.json").read_bytes())
assert manifest_record["snapshot"] == snapshot and manifest_record["verifiedRuntimeHashes"] == 11225
json_document("manifest", manifest_record)
package_text = (files / f"b200-package-check-{snapshot[:12]}.txt").read_text("utf-8-sig")
assert snapshot in package_text and "total 11226 files" in package_text
document("package-check", package_text)
json_document("proof-files", {
    "snapshot": snapshot, "baseCommit": ledger["baseCommit"], "contentVersion": version,
    "files": {name: sha((files / name).read_bytes()) for name in proof_names + [
        "b200-meaning-regressions.json", "b200-author-draft-author-checked.json",
        "b200-native-guards/green-all-32/report.json", "b200-label-delta-author-checked.json"
    ]},
    "timing": "Bounded author proofs precede the signed candidate and bind unchanged raw article bytes/canonical manifest hashes. Committed archive and package checks use this exact candidate. Original null snapshots and older selector labels are preserved.",
    "excludedPackageRun": "b200-packages-author-checked.log checked HEAD 07b940e6/contentVersion 04177dff1efafbb3, not the dirty B200 tree. It is baseline evidence only, not a B200 gate."
})
json_document("render-evidence", {
    "snapshot": snapshot, "contentVersion": version,
    "captures": str(files / "b200-render-author-checked"),
    "captureRecordSha256": sha((files / "b200-render-author-checked/results.json").read_bytes()),
    "scroll": str(files / "b200-scroll-author-checked"),
    "scrollRecordSha256": sha((files / "b200-scroll-author-checked/results.json").read_bytes()),
    "previewInventory": str(files / "b200-preview/inventory.json"),
    "pairedDossier": str(files / "b200-render-dossier"),
    "pairedInventorySha256": sha((files / "b200-render-dossier/inventory.json").read_bytes()),
    "renderer": "GitHub GFM plus local responsive CSS in headless Microsoft Edge",
    "desktop": [1280, 900], "mobile": [390, 844],
    "articles": 38, "capturesCount": 76, "kanjiTables": 20,
    "limits": "Browser evidence, not native Android, phone, native fonts, touch discoverability or accessibility acceptance. Dossier images add labels/padding only and do not claim new browser executions."
})
put("snapshot.txt", f"""B200 mechanical supplement for {snapshot}; contentVersion {version}.
Common immutable sample: b200-packet-{snapshot[:12]}, 26 new and twelve retained articles, 165 complete dictionary families. This supplement supplies evidence, not peer findings or author adjudication.

Word-meaning evidence: 101 direct pairs, 202 directional partial checks, 40,400 full-pool draws and 40,400 before/after partial draws. The exact unfiltered compaction retains 105 target vectors and 4,084 distinct labels. All sixteen new word targets are present. Follow meaning-target-index and continuation shards. The counterfactual removes all sixteen new words' direct exclusions, not a public baseline. Cutoff tiers are the retained approximation; sampled outside-tier labels are kept. Different meanings are not proved by different strings.
The final-new-target-delta compares the final inventory with the preserved earlier author inventory: no new modeled-tier label or outside-tier label for the sixteen new targets; 分布 was removed from 頒布's tier and 年中 from 頻繁's. The union grows mainly because the new guards add older counterpart targets. This does not certify every older card or future pool.
Kanji evidence: 69 direct pairs, 207 partial checks, 41,400 before/after partial draws, and 7,900 full draws over 79 targets. new-kanji-choices includes every sampled wrong label for the ten new kanji. These meaning choices are distinct from reading pools.
Word-reading: sixteen new targets, 1,600 sampled draws, two reverse checks, no problems. The independent reading inventory already includes 必須/ひっしゅ/ひっすう and 顧客/こかく; an empty extra-inventory object does not remove these source readings.
Reverse proof: ten fallback prompts, zero newly drawn meaning options, 52 reading checks and no new collisions. Reading exposure: zero supported N1/All production, Starter padded or non-name one-holder hits; five latent inventories and one KANJIDIC2 name-only one-holder case remain explicit. reading_options reports zero problems.

The separate actual JVM witness covers thirty-two newly added guards, both orders/directions, sixteen seeds, 2,048 four-card draws and 1,216 full-pool draws on 5,778 parsed words. Final failures: zero. Four-card pools deliberately allow three choices after an exclusion rather than unsafe backfill. Full pools require four distinct words/labels. Preserved original-thirty RED/GREEN and additional-two RED/combined-GREEN runs distinguish actual failing cases from infrastructure errors. Read the actual case labels and sources; a passing guard assertion is not linguistic approval.
The eleven pinned Android source files are c253e650ab5bdab2ceb1d20d2f5183dd7f40aa07. The selectors are byte-identical to the retained Python-port input. The only ten-file caller delta carries typingHint into WordEntity, not WordCard. Original Python source labels remain unchanged. The JVM harness retains disclosed stand-ins; no Room, Compose, import transaction or handset evidence is claimed for B200.

Current validation/audit/quiz gates pass. Raw legacy lint remains red: 22 errors/30 warnings, including eighteen new obsolete structure/phonetic-field errors, one verified kana-primary alias warning, four unchanged base errors and 29 unchanged base warnings. The complete raw output and exact-base comparison are supplied; baseline equality is not linguistic approval.
Metadata has no new whole-word omission, fourteen explicitly retained substring matches and 34 unchanged whole findings. Ten older citation findings resolve in the modified retained cards. No new RareHan-range codepoints. Whole-article readability passes all 38. The full Python suite reports 492 tests and OK; its intentional duplicate-ZIP-name warning and HTTP429 fixture messages are retained.

Exact committed local archive: 11,225 runtime hashes; four deterministic packages with 11,226 entries including manifest. The earlier default package check targeted the baseline and is not credited here. Public CI, downloaded delivery and publication remain separate.
All 38 bodies were captured at desktop/mobile widths, with twenty table-right-edge traces. Inspect the images for your assigned facet and report the actual visual scope. Hashes or geometry do not prove a visual read.
Complete truncated reads, use normal file permissions, stop on denied access, and keep tool calls serial. Do not read other reviewers' reports or the author's scorecards/decision records.
""")
inventory = {
    path.name: {"bytes": path.stat().st_size, "sha256": sha(path.read_bytes()),
                "lines": len(path.read_text("utf-8").splitlines())}
    for path in sorted(packet.iterdir())
}
(packet / "inventory.json").write_text(json.dumps(inventory, ensure_ascii=False, indent=2) + "\n",
                                      "utf-8", newline="\n")
print(json.dumps({"snapshot": snapshot, "packet": str(packet), "files": len(inventory),
                  "meaningTargets": len(unique), "distinctMeaningLabels": len(labels)}, ensure_ascii=False))
