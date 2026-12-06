"""Bind retained B203 mechanical evidence to the signed shared candidate."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b191_packet.py").read_text("utf-8").split('new = [f"kanji/', 1)[0]
source = source.replace("b191", "b203").replace("B191", "B203")
source = source.replace("batch-191", "batch-203").replace('"191"', '"203"')
source = source.replace('"b203-packet-"', '"b203-mechanical-"')
exec(compile(source, "B203 mechanical packet setup", "exec"))
assert snapshot == "4dceeea9541e674633d5a7419694160651a6a6b7"
version = manifest["contentVersion"]
assert version == "31b7c75578fc1f07"
bindings = {}


def location(name):
    return files.joinpath(*name.split("/"))


def load(name):
    raw = location(name).read_bytes()
    bindings[name] = sha(raw)
    return json.loads(raw)


def supplied_text(prefix, name):
    raw = location(name).read_bytes()
    bindings[name] = sha(raw)
    document(prefix, raw.decode("utf-8-sig"))


for name in (
    "b203-author-final-reverse-kanji.json", "b203-author-final-word-reading-proof.json",
    "b203-author-final-kanji-meaning-proof.json",
):
    value = load(name)
    assert value["baseCommit"] == ledger["baseCommit"]
    json_document(Path(name).stem, value)
for name in ("audit", "quiz_safety", "reading_exposure", "reading_options", "lint",
             "meta_scan", "word_quiz", "budget", "grammar"):
    supplied_text("gate-" + name, f"b203-gates-author-final/{name}.txt")
json_document("gate-exit-codes", load("b203-gates-author-final/results.json"))
supplied_text("tooling-tests", "b203-tooling-tests-pre-review.txt")
supplied_text("pre-review-validate", "b203-freeze-validation.txt")
instructions = text(".github/copilot-instructions.md")
document("n1-contract", "### N1 kanji batches\n" + instructions.split(
    "### N1 kanji batches", 1)[1].split("## Worked example", 1)[0])
diagnostics = load("b203-author-final-diagnostics.json")
json_document("exact-base-diagnostics", {
    key: diagnostics[key] for key in
    ("baseCommit", "contentVersion", "reusedBindings", "baselineReproduction", "rawHashes", "limits")
})

label_folder = files / "b203-labels-author-final"
label_inventory = load("b203-labels-author-final/inventory.json")
assert len(label_inventory) == 22
for name, row in label_inventory.items():
    raw = (label_folder / name).read_bytes()
    assert sha(raw) == row["sha256"]
    put(name, raw.decode("utf-8"))
meaning = load("b203-author-final-meaning-regressions.json")
assert len(meaning["pairs"]) == 7 and len(meaning["partialPoolChecks"]) == 14
json_document("meaning-pairs", {
    key: meaning[key] for key in
    ("initialSnapshot", "correctedTree", "pairs", "partialPoolChecks",
     "sampledBeforeAndAfterDraws", "nativeRevision", "nativeSourceSha256",
     "counterfactualScope", "limits")
})
unguarded = load("b203-author-final-unguarded-meaning.json")
word_inputs = unguarded.pop("allWordInputHashes")
assert len(word_inputs) == 5795 and unguarded["uncommittedChangesIncluded"]
assert unguarded["contentVersion"] == version
for name, digest in word_inputs.items():
    raw = root.joinpath(*name.split("/")).read_bytes()
    assert sha(raw) == digest, name
    assert sha(raw.replace(b"\r\n", b"\n")) == manifest["files"][name], name
unguarded["rawReportPath"] = str(files / "b203-author-final-unguarded-meaning.json")
unguarded["rawReportSha256"] = bindings["b203-author-final-unguarded-meaning.json"]
unguarded["verifiedWordInputCount"] = len(word_inputs)
json_document("unguarded-meaning", unguarded)
json_document("label-index", {
    "targets": 12, "distinctLabels": 2000, "reversePairs": 491, "kanjiFullPoolTargets": 42,
    "labelInventorySha256": bindings["b203-labels-author-final/inventory.json"],
    "method": "Complete unfiltered current label shards and exact per-target vectors. No semantic filtering or author inspection verdicts.",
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
assert sha((files / "b203-native-QuizBuilder.kt").read_bytes()) == (
    "c3208d21958b053becfbb90fef78877f2ad67caf87b97924ee4f633c0e4c91ee")
json_document("native-source-binding", {
    "contentSnapshot": snapshot, "contentVersion": version,
    "androidSnapshot": native_binding["androidSnapshot"],
    "sourceFiles": native_binding["sourceFiles"],
    "identicalSelectorInputs": native_binding["identicalSelectorInputs"],
    "priorBindingSha256": bindings["b201-native-source-binding.json"],
    "method": "Rehashed retained immutable source files and older selector inputs; no new network retrieval or native execution while building this packet.",
    "limits": "Older Python-port revision labels remain unchanged. Byte identity is not general semantic port equivalence, a new full application test or physical-device evidence.",
})
old = files / "issue73-supported-integrity-1a6dd734e8ab" / "native-source"
provenance = load("issue73-supported-integrity-1a6dd734e8ab/native-source/provenance.json")
for name, digest in provenance["sha256"].items():
    assert sha(old.joinpath(*name.split("/")).read_bytes()) == digest
json_document("native-extraction-provenance", provenance)
supplied_text("android-license", "issue73-supported-integrity-1a6dd734e8ab/native-source/android/LICENSE")
supplied_text("android-FrontMatter",
              "issue73-supported-integrity-1a6dd734e8ab/native-source/android/core/src/main/kotlin/io/github/stopcran/kanji/core/content/FrontMatter.kt")

run_index = []
runs = [
    ("b203-native-reading", "initial-red", "reading-before", False),
    ("b203-native-reading", "curated-green", "reading-after", False),
    ("b203-native-reading", "author-final", "reading-current", True),
    ("b203-native-meaning", "initial-red", "kanji-meaning-before", False),
    ("b203-native-meaning", "author-green", "kanji-meaning-current", True),
    ("b203-native-guards", "initial-red", "word-before", False),
    ("b203-native-guards", "guard-green", "word-after", False),
    ("b203-native-guards", "author-final", "word-current", True),
]
for directory, label, prefix, current in runs:
    run_directory = files / directory / label
    name = f"{directory}/{label}/report.json"
    value = load(name)
    kanji_hashes = value.pop("allKanjiHashes", {})
    word_hashes = value.pop("allWordHashes", {})
    for leaf, key in (("stdout.tsv", "stdoutSha256"), ("stderr.txt", "stderrSha256")):
        assert sha((run_directory / leaf).read_bytes()) == value[key]
        supplied_text("native-" + prefix + "-" + Path(leaf).stem, f"{directory}/{label}/{leaf}")
    if "inputSha256" in value:
        assert sha((run_directory / "kanji.bin").read_bytes()) == value["inputSha256"]
    if "wordInputSha256" in value:
        assert sha((run_directory / "words.bin").read_bytes()) == value["wordInputSha256"]
        assert sha((run_directory / "pairs.tsv").read_bytes()) == value["pairsSha256"]
    if current:
        assert value["contentVersion"] == version
        assert value["manifestSha256"] == sha(blob("manifest.json"))
        for category, hashes in (("kanji", kanji_hashes), ("words", word_hashes)):
            if hashes:
                assert hashes == {name: digest for name, digest in manifest["files"].items()
                                  if name.startswith(category + "/") and name.endswith(".md")}
        compiler = files / directory / "compiler"
        if directory == "b203-native-guards":
            compiler = files / "b200-native-guards" / "compiler"
        assert sha((compiler / "Replay.kt").read_bytes()) == value["compiledSourceSha256"]
        assert sha((compiler / "harness.jar").read_bytes()) == value["compiledJarSha256"]
        document("native-" + prefix + "-harness", (compiler / "Replay.kt").read_text("utf-8"))
        assert value["exitCode"] == 0
    value["rawReportPath"] = str(run_directory / "report.json")
    value["rawReportSha256"] = bindings[name]
    value["kanjiHashCount"] = len(kanji_hashes)
    value["wordHashCount"] = len(word_hashes)
    value["lastStdoutLine"] = (run_directory / "stdout.tsv").read_text("utf-8").splitlines()[-1]
    json_document("native-" + prefix, value)
    run_index.append({key: value[key] for key in
                      ("contentVersion", "exitCode", "lastStdoutLine", "rawReportPath", "rawReportSha256")})
json_document("native-run-index", run_index)
supplied_text("native-word-cases", "b203-word-cases.json")
supplied_text("native-word-pairs", "b203-native-guards/author-final/pairs.tsv")

for name in (
    "b203_checks.py", "b203-author-final-gates-effective.py",
    "b203-author-final-word-reading-effective.py", "b173_word_reading_proof.py",
    "b203-author-final-kanji-meaning-effective.py", "b203-author-final-word-meaning-effective.py",
    "b176_meaning_regressions.py", "b173_meaning_regressions.py",
    "b203-author-final-reverse-effective.py", "b171_reverse_kanji.py",
    "b203-author-final-unguarded-meaning-effective.py", "b203_semantic_labels.py",
    "b203_native_guards.py", "b203-native-guards-effective.py",
    "b203_native_reading.py", "b203-native-reading-effective.py", "b203_native_meaning.py",
):
    supplied_text(Path(name).stem + "-code", name)
for name in ("reading_options.py", "reading_exposure.py"):
    document(name[:-3] + "-code", text("docs/n1-handoffs/2026-11-25/code/lean/" + name))

manifest_record = load(f"b203-manifest-{snapshot[:12]}.json")
assert manifest_record["snapshot"] == snapshot and manifest_record["verifiedRuntimeHashes"] == 11272
json_document("manifest", manifest_record)
package_text = (files / "b203-review-freeze-packages.txt").read_text("utf-8-sig")
assert snapshot in package_text and "total 11273 files" in package_text
supplied_text("package-check", "b203-review-freeze-packages.txt")
preview = load("b203-author-final-preview/inventory.json")
assert preview["contentVersion"] == version and len(preview["articles"]) == 14
for row in preview["articles"]:
    raw = root.joinpath(*row["article"].split("/")).read_bytes()
    assert sha(raw) == row["rawSha256"]
    assert sha(raw.replace(b"\r\n", b"\n")) == manifest["files"][row["article"]]
json_document("preview-bindings", preview)
capture = load("b203-author-final-render/results.json")
right = load("b203-author-final-right/results.json")
assert len(capture["captures"]) == 28 and len(right["rightEdgeCaptures"]) == 9
assert len(right["tiles"]) == 2 and capture["contentVersion"] == right["contentVersion"] == version
for row in capture["captures"]:
    assert sha((files / "b203-author-final-render" / row["screenshot"]).read_bytes()) == row["screenshotSha256"]
for row in right["rightEdgeCaptures"]:
    assert sha((files / "b203-author-final-right" / row["screenshot"]).read_bytes()) == row["sha256"]
for row in right["tiles"]:
    assert Path(row["path"]).name == row["path"], row["path"]
    assert sha((files / "b203-author-final-right" / row["path"]).read_bytes()) == row["sha256"]
json_document("render-captures", capture)
json_document("render-right-edge-and-tiles", right)
json_document("render-locations", {
    "snapshot": snapshot, "contentVersion": version,
    "fullImages": str(files / "b203-author-final-render"),
    "rightEdgeImagesAndTiles": str(files / "b203-author-final-right"),
    "counts": {"articles": 14, "fullImages": 28, "rightEdgeImages": 9, "unscaledTiles": 2},
    "limits": "Actual GitHub-Markdown/local-CSS captures in headless Edge, not Android or physical-phone evidence. Hash checks are not visual review; report the images actually inspected.",
})
json_document("proof-bindings", {
    "snapshot": snapshot, "baseCommit": ledger["baseCommit"], "contentVersion": version,
    "inputs": bindings,
    "timing": "Current retained proofs and browser captures ran on the dirty accepted-base checkout before this signed freeze. Their original observedHead/uncommitted fields remain unchanged. Their inputs are now verified against this commit's unchanged runtime. The 497-test log is the original pre-review run. Exact committed archive and package checks use 4dceeea9. This packager rehashes inputs; it does not rerun tests, native witnesses or renders.",
})
put("snapshot.txt", f"""B203 mechanical supplement: {snapshot}; contentVersion {version}.
Shared sample: b203-packet-{snapshot[:12]}, nine new and five retained articles, 86 complete dictionary families. This is raw evidence and execution provenance, not author or peer review.
The n1-contract shard preserves the current N1 amendments to the historical support proposal, including the owner's qualifying news2/spec2 priority decision.
Word meanings: seven direct pairs, fourteen directional partial fixtures, and 2,800 recorded before/after port draws. Its counterfactual removes only the three B203 guard declarations, including reused 五; it is not accepted main. Current unfiltered vectors cover twelve targets, 2,000 labels and 491 reverse pairs. The two unpaired new words have a separate 200-draw proof. Use per-target mappings; the label union is not a common option pool.
Kanji meanings:37 pairs,111 partial fixtures,42 full-pool targets. Word readings:four new targets,100 draws each,zero reported problems. Reverse-kanji evidence uses exact accepted-base blobs; three newly drawable name-only readings remain identified. Personal-name readings are not teaching targets.
The three current extracted-JVM reports record1,472 伍-reading draws; nine kanji-meaning pairs with3,456 partial and1,536 full draws; and seven word-meaning pairs with448 partial and320 full draws. Each reports zero failures. Historical RED and GREEN files retain their own contentVersions and exact stdout: they are different author stages, not claimed accepted-main runs. Source revisionc253e650 and parser/entity/selector extraction plus disclosed stand-ins are not a full Android application or device test. Older port revision labels remain unchanged.
Raw gate exit codes are not uniformly zero: legacy lint returns1. The current raw lint has13 errors and20 warnings; the exact-base reproduction has3 errors and20 warnings. Both raw lists and the current public format contract are supplied, not an author disposition. Metadata's raw report preserves its27 signals; do not infer semantic acceptance from its exit0.
The signed local archive verifies11,272 runtime hashes with14 additions,5 modifications,no removals. Four deterministic packages contain11,273 files including manifest. The test log records497 tests before the signed freeze, not a new suite execution here. Current validator, exact committed manifest and package logs are supplied. Public CI, downloaded delivery and publication remain pending.
Read actual images from render-locations:28 full captures,9 table-right-edge captures and two unscaled tiles. These are browser evidence only; geometry and hashes are not visual inspection. No author image verdict is supplied. Inspect the complete learner sample and applicable evidence for the assigned facet; declare exact scope and unresolved limits.
Initial reviews are blind. No author scorecards, semantic adjudication or peer findings are included. Keep reads/tool calls serial, complete truncated ranges, use normal permissions and stop on denial.
""")
inventory = {
    path.name: {"bytes": path.stat().st_size, "sha256": sha(path.read_bytes()),
                "lines": len(path.read_text("utf-8").splitlines())}
    for path in sorted(packet.iterdir())
}
(packet / "inventory.json").write_text(json.dumps(inventory, ensure_ascii=False, indent=2) + "\n",
                                      "utf-8", newline="\n")
print(json.dumps({"snapshot": snapshot, "packet": str(packet), "files": len(inventory),
                  "meaningTargets": 12, "distinctLabels": 2000, "nativeRuns": len(run_index)}))
