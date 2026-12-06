"""Bind raw B202 mechanical evidence to the shared candidate."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b191_packet.py").read_text("utf-8").split('new = [f"kanji/')[0]
source = source.replace("b191", "b202").replace("B191", "B202").replace("batch-191", "batch-202").replace('"191"', '"202"')
source = source.replace('"b202-packet-"', '"b202-mechanical-"')
exec(compile(source, "B202 mechanical packet setup", "exec"))
assert snapshot == "92667b1f6e4b3459db0bc38f0417984b0c548886"
version = manifest["contentVersion"]
assert version == "2a7f0bb8ad5cb0e3"
assert not git("diff", "23401635d31fedc404880a528c9fe50004366faa", snapshot,
               "--", "kanji", "words", "strokes", "manifest.json").strip()
bindings = {}

def load(name):
    raw = (files / name).read_bytes()
    bindings[name] = sha(raw)
    return json.loads(raw)

def supplied_text(prefix, name):
    raw = (files / name).read_bytes()
    bindings[name] = sha(raw)
    document(prefix, raw.decode("utf-8-sig"))

proof_names = ["b202-reverse-kanji.json", "b202-word-reading-proof.json", "b202-kanji-meaning-proof.json"]
for name in proof_names:
    value = load(name)
    assert value["baseCommit"] == ledger["baseCommit"]
    json_document(Path(name).stem, value)
for name in ("audit", "quiz_safety", "reading_exposure", "reading_options", "lint",
             "meta_scan", "word_quiz", "budget", "grammar"):
    supplied_text("gate-" + name, f"b202-gates-integrated/{name}.txt")
json_document("gate-exit-codes", load("b202-gates-integrated/results.json"))
for prefix, name in (
    ("tooling-tests", "b202-tests-integrated.txt"),
    ("pre-review-validate", "b202-pre-review-validate.txt"),
    ("pre-review-manifest", "b202-pre-review-manifest.txt"),
):
    supplied_text(prefix, name)
diagnostics = load("b202-author-diagnostics.json")
json_document("exact-base-diagnostics", {
    key: diagnostics[key] for key in
    ("baseCommit", "contentVersion", "reusedBindings", "baselineReproduction", "rawHashes", "limits")
})

label_folder = files / "b202-labels-integrated-corrected"
label_inventory = load("b202-labels-integrated-corrected/inventory.json")
for name, row in label_inventory.items():
    raw = (label_folder / name).read_bytes()
    assert sha(raw) == row["sha256"]
    put(name, raw.decode("utf-8"))
meaning = load("b202-meaning-regressions.json")
assert len(meaning["pairs"]) == 29 and len(meaning["partialPoolChecks"]) == 58
json_document("meaning-pairs", {
    key: meaning[key] for key in
    ("initialSnapshot", "correctedTree", "pairs", "partialPoolChecks",
     "sampledBeforeAndAfterDraws", "nativeRevision", "nativeSourceSha256", "limits")
})
unguarded = load("b202-unguarded-meaning-integrated-corrected.json")
word_inputs = unguarded.pop("allWordInputHashes")
assert len(word_inputs) == 5791 and not unguarded["uncommittedChangesIncluded"]
assert all(sha(root.joinpath(*name.split("/")).read_bytes()) == digest for name, digest in word_inputs.items())
unguarded["rawReportPath"] = str(files / "b202-unguarded-meaning-integrated-corrected.json")
unguarded["rawReportSha256"] = bindings["b202-unguarded-meaning-integrated-corrected.json"]
unguarded["verifiedWordInputCount"] = len(word_inputs)
json_document("unguarded-meaning", unguarded)
json_document("label-index", {
    "targets": 34, "distinctLabels": 1302, "reversePairs": 244,
    "labelInventorySha256": bindings["b202-labels-integrated-corrected/inventory.json"],
    "method": "All unchanged label shards and exact per-target vectors from the corrected clean-state report. No semantic filtering.",
    "limits": "Modeled cutoff tiers are approximations; sampled outside-tier labels are explicit. A union label is not an option for every target. Finite draws are not semantic approval.",
})

native_binding = load("b201-native-source-binding.json")
native_directory = Path(native_binding["sourceDirectory"])
for row in native_binding["sourceFiles"]:
    raw = (native_directory / row["file"]).read_bytes()
    assert sha(raw) == row["sha256"]
    document("android-" + Path(row["file"]).stem, raw.decode("utf-8"))
for name, digest in native_binding["identicalSelectorInputs"].items():
    assert sha((files / name).read_bytes()) == digest
json_document("native-source-binding", {
    "contentSnapshot": snapshot, "contentVersion": version,
    "androidSnapshot": native_binding["androidSnapshot"],
    "sourceFiles": native_binding["sourceFiles"],
    "identicalSelectorInputs": native_binding["identicalSelectorInputs"],
    "priorBindingSha256": bindings["b201-native-source-binding.json"],
    "method": "Rehashed retained immutable source files and older selector inputs; no new network retrieval or native execution while building this packet.",
    "limits": "Older Python-port revision labels remain unchanged. Byte identity is not general semantic port equivalence, a new full application test or physical-device evidence.",
})
old = files / "issue73-supported-integrity-1a6dd734e8ab/native-source"
provenance = load("issue73-supported-integrity-1a6dd734e8ab/native-source/provenance.json")
for name, digest in provenance["sha256"].items():
    assert sha((old / name).read_bytes()) == digest
json_document("native-extraction-provenance", provenance)
supplied_text("android-license", "issue73-supported-integrity-1a6dd734e8ab/native-source/android/LICENSE")

run_index = []
runs = [
    ("b202-native-reading", "initial-red", "cloth-before"),
    ("b202-native-reading", "integrated", "cloth-current"),
    ("b202-native-proverb-reading", "before-selection", "proverb-before"),
    ("b202-native-proverb-reading", "after-selection", "proverb-after"),
    ("b202-native-proverb-reading", "integrated", "proverb-current"),
    ("b202-native-guards", "initial-red", "word-original-red"),
    ("b202-native-guards", "full-label-red", "word-additional-red"),
    ("b202-native-guards", "full-label-green", "word-additional-green"),
    ("b202-native-guards", "integrated", "word-current"),
]
for directory, label, prefix in runs:
    location = files / directory / label
    name = f"{directory}/{label}/report.json"
    value = load(name)
    kanji_hashes = value.pop("allKanjiHashes", {})
    word_hashes = value.pop("allWordHashes", {})
    for leaf, key in (("stdout.tsv", "stdoutSha256"), ("stderr.txt", "stderrSha256")):
        assert sha((location / leaf).read_bytes()) == value[key]
        supplied_text("native-" + prefix + "-" + Path(leaf).stem, f"{directory}/{label}/{leaf}")
    if "inputSha256" in value:
        assert sha((location / "kanji.bin").read_bytes()) == value["inputSha256"]
    if "wordInputSha256" in value:
        assert sha((location / "words.bin").read_bytes()) == value["wordInputSha256"]
        assert sha((location / "pairs.tsv").read_bytes()) == value["pairsSha256"]
    if label == "integrated":
        assert value["contentVersion"] == version
        assert value["manifestSha256"] == sha(blob("manifest.json"))
        for category, hashes in (("kanji", kanji_hashes), ("words", word_hashes)):
            if hashes:
                assert hashes == {name: digest for name, digest in manifest["files"].items()
                                  if name.startswith(category + "/") and name.endswith(".md")}
        compiler = files / directory / "compiler"
        if directory == "b202-native-guards":
            compiler = files / "b200-native-guards/compiler"
        assert sha((compiler / "Replay.kt").read_bytes()) == value["compiledSourceSha256"]
        assert sha((compiler / "harness.jar").read_bytes()) == value["compiledJarSha256"]
        document("native-" + prefix + "-harness", (compiler / "Replay.kt").read_text("utf-8"))
        assert value["exitCode"] == 0
    value["rawReportPath"] = str(location / "report.json")
    value["rawReportSha256"] = bindings[name]
    value["kanjiHashCount"] = len(kanji_hashes)
    value["wordHashCount"] = len(word_hashes)
    value["lastStdoutLine"] = (location / "stdout.tsv").read_text("utf-8").splitlines()[-1]
    json_document("native-" + prefix, value)
    run_index.append({key: value[key] for key in
                      ("contentVersion", "exitCode", "lastStdoutLine", "rawReportPath", "rawReportSha256")})
json_document("native-run-index", run_index)
supplied_text("native-word-cases", "b202-word-cases.json")
supplied_text("native-word-pairs", "b202-native-guards/integrated/pairs.tsv")

for name in (
    "b202_checks.py", "b202-gates-effective.py", "b202-word-reading-effective.py",
    "b173_word_reading_proof.py", "b202-kanji-meaning-effective.py",
    "b202-word-meaning-effective.py", "b176_meaning_regressions.py", "b173_meaning_regressions.py",
    "b202-reverse-effective.py", "b171_reverse_kanji.py", "b202-unguarded-meaning-effective.py",
    "b202_semantic_labels.py", "b202_native_guards.py", "b202-native-guards-effective.py",
    "b202_native_reading.py", "b202_proverb_reading.py", "b202-proverb-reading-effective.py",
):
    supplied_text(Path(name).stem + "-code", name)
for name in ("reading_options.py", "reading_exposure.py"):
    document(name[:-3] + "-code", text("docs/n1-handoffs/2026-11-25/code/lean/" + name))

manifest_record = load(f"b202-manifest-{snapshot[:12]}.json")
assert manifest_record["snapshot"] == snapshot and manifest_record["verifiedRuntimeHashes"] == 11258
json_document("manifest", manifest_record)
package_text = (files / "b202-review-freeze-packages.txt").read_text("utf-8-sig")
assert snapshot in package_text and "total 11259 files" in package_text
supplied_text("package-check", "b202-review-freeze-packages.txt")
preview = load("b202-preview/inventory.json")
assert preview["contentVersion"] == version and len(preview["articles"]) == 23
for row in preview["articles"]:
    raw = root.joinpath(*row["article"].split("/")).read_bytes()
    assert sha(raw) == row["rawSha256"]
    assert sha(raw.replace(b"\r\n", b"\n")) == manifest["files"][row["article"]]
json_document("preview-bindings", preview)
capture = load("b202-render-integrated/results.json")
scroll = load("b202-scroll-integrated/results.json")
assert len(capture["captures"]) == 46 and len(scroll["records"]) == 17
assert capture["contentVersion"] == scroll["contentVersion"] == version
for directory, key, report in (
    ("b202-render-integrated", "captures", capture), ("b202-scroll-integrated", "records", scroll),
):
    for row in report[key]:
        assert sha((files / directory / row["screenshot"]).read_bytes()) == row["screenshotSha256"]
    json_document(directory, report)
tiles = load("b202-render-integrated-tiles/inventory.json")
for row in tiles["tiles"]:
    assert sha((files / "b202-render-integrated-tiles" / row["tile"]).read_bytes()) == row["sha256"]
    assert sha((files / "b202-render-integrated" / row["source"]).read_bytes()) == row["sourceSha256"]
json_document("render-tiles", tiles)
json_document("render-locations", {
    "snapshot": snapshot, "contentVersion": version,
    "fullImages": str(files / "b202-render-integrated"),
    "rightEdgeImages": str(files / "b202-scroll-integrated"),
    "unscaledTiles": str(files / "b202-render-integrated-tiles"),
    "counts": {"articles": 23, "fullImages": 46, "rightEdgeImages": 17, "unscaledTiles": 5},
    "limits": "Actual GitHub-Markdown/local-CSS captures in headless Edge, not Android or physical-phone evidence. Hash checks are not visual review; report the images actually inspected.",
})
json_document("proof-bindings", {
    "snapshot": snapshot, "baseCommit": ledger["baseCommit"], "contentVersion": version,
    "inputs": bindings,
    "timing": "Current proofs and captures use the unchanged 23401635 runtime; the freeze adds source documentation only. Archive/package checks use 92667b1f. The 497-test run predates the citation-only 23401635 checkpoint. Native/port runs are retained evidence, not rerun by this packager.",
})
put("snapshot.txt", f"""B202 mechanical supplement: {snapshot}; contentVersion {version}.
Shared sample: b202-packet-{snapshot[:12]}, ten new and thirteen retained articles, forty-one complete dictionary families. This is raw evidence and execution provenance, not author or peer review.
Word meanings: 29 direct pairs,58 directional partial fixtures,11,600 before/after partial draws. The counterfactual removes only the five new words' guards; it is not accepted main. Current unfiltered vectors cover34 targets,1,302 labels and244 reverse pairs. The unpaired proverb has a separate100-draw proof. Use per-target mappings; the label union is not a common option pool. Actual accepted-base comparison is separately identified in reverse-kanji and raw diagnostic records.
Kanji meanings:28 pairs,84 partial fixtures,32 full-pool targets. Word readings:five targets,100 draws each,zero reported problems. Reverse-kanji evidence uses exact accepted-base blobs; two newly drawable name-only readings remain identified, with no new non-name collision in its bounded scope. Personal-name readings are not teaching targets.
The three current extracted-JVM reports respectively contain1,280 布 draws,512 亦-selection attempts,and29 word cases with1,856 partial plus1,056 full-pool draws. Each reports zero failures. Historical RED and GREEN files retain their own contentVersions and exact stdout: they are different author stages, not claimed accepted-main runs. Source revisionc253e650 and parser/entity/selector extraction plus disclosed stand-ins are not a full Android application or device test. Older port revision labels remain truthful; retained selector bytes were rehashed againstc253e650.
Raw gate exit codes are not uniformly zero: legacy lint and conservative reading_options return1. Exact-base raw lint comparison is provided, not hidden. Current lint has10 errors/56 warnings; the base reproduces those10 errors and55 retained warnings, three older warnings disappear, and the kana-headed 亘 alias adds one. The conservative reading-option union and bounded native cases are separate evidence. Metadata's raw report preserves all75 signals; do not infer semantic acceptance from its exit0.
The signed local archive verifies11,258 runtime hashes with15 additions,13 modifications,no removals. Four deterministic packages contain11,259 files including manifest. The test log records497 tests before the citation-only checkpoint, not a new suite execution here. Current validator/manifest and exact committed package logs are supplied. Public CI, downloaded delivery and publication remain pending.
Read actual images from render-locations:46 full captures,17 table-right-edge captures and five unscaled tiles. These are browser evidence only; geometry and hashes are not visual inspection. No author image verdict is supplied. Inspect the complete learner sample and applicable evidence for the assigned facet; declare exact scope and unresolved limits.
Initial reviews are blind. No author scorecards, semantic adjudication or peer findings are included. Keep reads/tool calls serial, complete truncated ranges, use normal permissions and stop on denial.
""")
inventory = {
    path.name: {"bytes": path.stat().st_size, "sha256": sha(path.read_bytes()),
                "lines": len(path.read_text("utf-8").splitlines())}
    for path in sorted(packet.iterdir())
}
(packet / "inventory.json").write_text(json.dumps(inventory, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"snapshot": snapshot, "packet": str(packet), "files": len(inventory),
                  "meaningTargets": 34, "distinctLabels": 1302, "nativeRuns": len(run_index)}))
