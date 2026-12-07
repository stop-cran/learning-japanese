"""Freeze B208's literal checks, mechanisms and image bindings, not writer verdicts."""
from pathlib import Path

F = Path(__file__).parent
setup = (F / "b191_packet.py").read_text("utf-8").split('new = [f"kanji/', 1)[0]
setup = setup.replace("b191", "b208").replace("B191", "B208")
setup = setup.replace("batch-191", "batch-208").replace('"191"', '"208"')
setup = setup.replace('"b208-packet-"', '"b208-mechanical-"')
exec(compile(setup, "B208 mechanical packet setup", "exec"))
assert snapshot == "fa197b9370bb546a22e550997e9005304c63e038"
version = manifest["contentVersion"]
assert version == "8d4d521d814c8152"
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


for name in ("audit", "quiz_safety", "reading_exposure", "reading_options", "lint",
             "meta_scan", "word_quiz", "budget", "grammar"):
    supplied_text("gate-" + name, f"b208-gates-author-v3/{name}.txt")
codes = load("b208-gates-author-v3/results.json")
assert {k for k, v in codes.items() if v != 0} == {"lint"}
json_document("gate-exit-codes", codes)
for name in ("archive", "audit", "budget", "packages"):
    supplied_text("freeze-" + name, f"b208-freeze-gates-v1/{name}.txt")
json_document("freeze", load("b208-review-freeze.json"))
supplied_text("validate", "b208-canonical-v4-validate.txt")
supplied_text("build-manifest", "b208-canonical-v4-manifest.txt")
json_document("canonical-v4-binding", load("b208-canonical-v4.json"))
old_manifest = load("b208-draft-v3/manifest.json")
assert old_manifest["contentVersion"] == "32b499a12825a89c"
assert {n for n, h in manifest["files"].items() if old_manifest["files"].get(n) != h} == {
    "kanji/報.md", "words/巽位.md"}
assert location("b208-draft-v3/kanji/報.md").read_text("utf-8").replace(
    "the left halves are quite different.", "the left halves are different.") == text("kanji/報.md")
assert location("b208-draft-v3/words/巽位.md").read_text("utf-8").replace(
    "not simply 巽位", "not 巽位") == text("words/巽位.md")
for name in manifest["files"]:
    if name.startswith(("kanji/", "words/")) and name.endswith(".md"):
        if old_manifest["files"].get(name) != manifest["files"][name]:
            previous = location("b208-draft-v3/" + name).read_text("utf-8")
            assert previous.split("---", 2)[1] == text(name).split("---", 2)[1]
json_document("legacy-snapshot-binding", {
    "currentSnapshot": snapshot, "currentContentVersion": version,
    "originalGateContentVersion": old_manifest["contentVersion"],
    "originalGateManifestSha256": sha(location("b208-draft-v3/manifest.json").read_bytes()),
    "differences": {"kanji/報.md": "Removed only 'quite' in one English sentence.",
                    "words/巽位.md": "Removed only 'simply' in one English sentence."},
    "allConsumedMetadataUnchanged": True,
    "limits": "Legacy outputs and reverse-kanji port carry the preceding v3 run, not a new execution. The original nonzero lint is retained. Canonical validation/manifest and all four native/Type witnesses use v4; signed-commit archive/audit/budget/packages are fresh.",
})
json_document("reverse-kanji-port", load("b208-author-v3-reverse-kanji.json"))
screen = load("b208-reverse-word-screen.json")
assert screen["contentVersion"] == version and screen["potentialRetainedTargets"] == []
json_document("reverse-word-source-screen", screen)
for name in ("b207_reverse_word_screen.py", "b208_reverse_word_screen.py"):
    supplied_text(Path(name).stem + "-code", name)

native_binding = load("b205-native-source-preselection-v1/receipt.json")
app = native_binding["observedMain"]
assert app == "fb79ecd86659cbb8f6e458aee1acbe6e85cc4f20"
for name, row in native_binding["bindings"].items():
    raw = location("b205-native-source-preselection-v1/" + name).read_bytes()
    assert sha(raw) == row["sha256"]
    document("android-" + Path(name).stem, raw.decode("utf-8"))
json_document("native-source-binding", native_binding)
android = Path.home() / "scratch" / "realcontent-b205" / "kanji-cards-android"
extra_sources = {}
for relative in ("content/ContentParser.kt", "words/TypedAnswer.kt"):
    name = "core/src/main/kotlin/io/github/stopcran/kanji/core/" + relative
    raw = subprocess.check_output(["git", "-C", str(android), "show", app + ":" + name])
    extra_sources[name] = {"revision": app, "sha256": sha(raw), "bytes": len(raw)}
    document("android-" + Path(name).stem, raw.decode("utf-8"))
json_document("native-type-source-binding", extra_sources)
old = "issue73-supported-integrity-1a6dd734e8ab/native-source"
json_document("native-extraction-provenance", load(old + "/provenance.json"))
supplied_text("android-license", old + "/android/LICENSE")
run_index = []
for category, mode, folder, compiler, source_name, source_key in (
    ("kanji", "reading", "b208-native-kanji-v2", "b208-native-kanji-v2/compiler", "B208.kt", "harnessSha256"),
    ("kanji", "meaning", "b208-native-kanji-v2", "b208-native-kanji-v2/compiler", "B208.kt", "harnessSha256"),
    ("words", "reading", "b208-native-words-v2", "b208-native-words-v2/compiler", "Replay.kt", "compiledSourceSha256"),
    ("words", "meaning", "b208-native-words-v2", "b208-native-words-v2/compiler", "Replay.kt", "compiledSourceSha256"),
):
    relative, prefix = folder + "/" + mode + "-author-v4", category + "-" + mode
    value = load(relative + "/report.json")
    assert value["contentVersion"] == version and value["manifestSha256"] == sha(blob("manifest.json"))
    assert value["exitCode"] == 0 and value["androidRevision"] == app
    hashes = value.pop("allKanjiHashes" if category == "kanji" else "allWordHashes")
    expected = {n: h for n, h in manifest["files"].items()
                if n.startswith(category + "/") and n.endswith(".md")}
    assert hashes == expected
    value["inputArticleHashCount"] = len(hashes)
    value["allInputHashesMatchSignedManifest"] = True
    for leaf, key in (("stdout.tsv", "stdoutSha256"), ("stderr.txt", "stderrSha256")):
        assert sha(location(relative + "/" + leaf).read_bytes()) == value[key]
        supplied_text("native-" + prefix + "-" + Path(leaf).stem, relative + "/" + leaf)
    binary = "kanji.bin" if category == "kanji" else "words.bin"
    assert sha(location(relative + "/" + binary).read_bytes()) == value["inputSha256"]
    assert sha(location(compiler + "/" + source_name).read_bytes()) == value[source_key]
    assert sha(location(compiler + "/harness.jar").read_bytes()) == value["compiledJarSha256"]
    if mode == "reading":
        supplied_text("native-" + category + "-harness", compiler + "/" + source_name)
    value["rawReportPath"] = str(location(relative + "/report.json"))
    value["rawReportSha256"] = bindings[relative + "/report.json"]
    json_document("native-" + prefix, value)
    run_index.append({k: value[k] for k in ("mode", "contentVersion", "exitCode", "resultLines",
                                           "rawReportPath", "rawReportSha256")})
json_document("native-run-index", run_index)
cases = load("b208-word-cases-v2.json")
json_document("literal-word-cases", {k: cases[k] for k in ("batch", "directGuards", "uniquePairCount", "scope")})

retired = "b208-native-words-v1/reading-draft-v1"
failed = load(retired + "/report.json")
failed.pop("allWordHashes")
assert failed["exitCode"] == 1 and failed["contentVersion"] == "65f99d489ba85e9e"
for leaf, key in (("stdout.tsv", "stdoutSha256"), ("stderr.txt", "stderrSha256")):
    assert sha(location(retired + "/" + leaf).read_bytes()) == failed[key]
    supplied_text("retired-reading-" + Path(leaf).stem, retired + "/" + leaf)
json_document("retired-reading-report", failed)

type_report = load("b208-native-type-v4/report.json")
assert type_report["contentVersion"] == version and type_report["manifestSha256"] == sha(blob("manifest.json"))
assert type_report["parsedWordsPerStage"] == 5824 and type_report["casesPerStage"] == 17
assert sha(location("b208-native-type-v4/N1ReviewedSpellingType.kt").read_bytes()) == type_report["harnessSha256"]
assert sha(location("b208-native-type-v4/harness.jar").read_bytes()) == type_report["compiledJarSha256"]
json_document("native-type-report", type_report)
stage_hashes = {}
for stage in ("without-target-hints", "installed"):
    relative = "b208-native-type-v4/" + stage
    value = load(relative + ".json")
    hashes = value.pop("allInputHashes")
    assert len(hashes) == 5824 and value["exitCode"] == 0
    stage_hashes[stage] = hashes
    if stage == "installed":
        assert hashes == {n: h for n, h in manifest["files"].items() if n.startswith("words/") and n.endswith(".md")}
    assert sha(location(relative + "-input.tsv").read_bytes()) == value["inputSha256"]
    value["inputArticleHashCount"] = len(hashes)
    for leaf, key in (("stdout.tsv", "stdoutSha256"), ("stderr.txt", "stderrSha256")):
        assert sha(location(relative + "-" + leaf).read_bytes()) == value[key]
        supplied_text("native-type-" + stage + "-" + Path(leaf).stem, relative + "-" + leaf)
    json_document("native-type-" + stage, value)
assert {n for n in stage_hashes["installed"]
        if stage_hashes["installed"][n] != stage_hashes["without-target-hints"][n]} == {
            f"words/{word}.md" for word in type_report["targetHints"]}
supplied_text("native-type-harness", "b208-native-type-v4/N1ReviewedSpellingType.kt")
for name in ("b208_checks.py", "b206_checks.py", "b171_legacy_check.py",
             "b208-author-v3-gates-effective.py", "b208-author-v3-reverse-effective.py",
             "b171_reverse_kanji.py", "b208_native_kanji_v2.py",
             "b208_native_words_v2.py", "b208_native_words_v2.kt",
             "b208_type_cues_v3.py", "b208_type_cues_v4.py"):
    supplied_text(Path(name).stem + "-code", name)
for name in ("reading_options.py", "reading_exposure.py", "n1_batch_tool.py"):
    document(name[:-3] + "-code", text("docs/n1-handoffs/2026-11-25/code/lean/" + name))

staged = load("b208-staged-verification.json")
assert len(staged["bindings"]) == 32
for name, row in staged["bindings"].items():
    raw = blob(name)
    assert sha(raw) == row["sha256"] and len(raw) == row["bytes"], name
staged["freshCommitComparison"] = {"snapshot": snapshot, "matchingBlobs": 32}
json_document("staged-and-committed-blobs", staged)
manifest_record = load("b208-manifest-" + snapshot[:12] + ".json")
assert manifest_record["verifiedRuntimeHashes"] == 11357
assert (manifest_record["addedRuntimePaths"], manifest_record["modifiedRuntimePaths"],
        manifest_record["removedRuntimePaths"]) == (18, 7, 0)
json_document("manifest", manifest_record)

render = load("b208-final-render-bindings.json")
assert render["contentVersion"] == version and len(render["sources"]) == 19
assert len(render["captures"]) == 38
render.pop("authorObservation")
edge_count = 0
for name, row in render["sources"].items():
    raw = root.joinpath(*name.split("/")).read_bytes()
    assert sha(raw) == row["rawSha256"]
    assert sha(raw.replace(b"\r\n", b"\n")) == manifest["files"][name]
for row in render["captures"]:
    assert sha(Path(row["path"]).read_bytes()) == row["screenshotSha256"]
    row.pop("actuallyInspected")
    row.pop("observation")
    for edge in row["rightEdgeImages"]:
        assert sha(Path(edge["path"]).read_bytes()) == edge["sha256"]
        edge.pop("actuallyInspected")
        edge_count += 1
assert edge_count == 13
json_document("render-captures", render)
json_document("render-locations", {
    "snapshot": snapshot, "contentVersion": version,
    "counts": {"articles": 19, "fullImages": 38, "rightEdgeImages": 13},
    "images": [{k: row[k] for k in ("article", "viewport", "path", "screenshotSha256", "rightEdgeImages")}
               for row in render["captures"]],
    "limits": render["limits"],
})
json_document("proof-bindings", {
    "snapshot": snapshot, "baseCommit": ledger["baseCommit"], "contentVersion": version,
    "inputs": bindings,
    "timing": "All four current native option witnesses and both Type stages ran on v4 before the commit; every canonical input hash now matches the signed manifest. Fresh hash checks do not rerun those executions. Legacy v3 diagnostics and the reverse-kanji port are carried across two English-adverb removals; all metadata is unchanged. Archive, audit, budget and packages ran on the signed commit. Public CI/delivery remain pending.",
})
put("snapshot.txt", f"""B208 raw mechanical supplement: {snapshot}; contentVersion {version}.
Shared sample: b208-packet-{snapshot[:12]}, twelve new/seven retained complete articles,144 committed complete dictionary families plus9 reverse-screen families,152 complete comparison articles and unfiltered metadata catalogs. Evidence is not author/peer acceptance.
Four native JVM option witnesses used the exact current v4 content before the local commit; all2061 kanji/all5824 word hashes are freshly matched to the signed manifest. Kanji Reading: six queued keys,101 pools,6464 draws,zero protected-reading exposures. Kanji Meaning:62 literal pairs,23808 partial and8576 full draws,zero tracked failures. Word Reading: six targets,24 pools,1536 draws,zero protected-reading exposures. Word Meaning:24 literal pairs,30 pools,18432 counterfactual/18432 guarded partial draws and7680 full draws,zero final tracked failures. Inspect original outputs and complete code for exact definitions/bounds, not counts alone.
Actual Android source/core revision: fb79ecd86659cbb8f6e458aee1acbe6e85cc4f20. Kanji trials use the real core. Word trials use exact bound native fragments, all eleven WordCard fields and a disclosed six-value WordDirection compile stand-in. Actual Type uses ContentParser/TypedAnswer,5824 words and17 supplied inputs in two stages; the counterfactual removes only five hints. All sampled grades remain unchanged. Inspect 俊彦/俊足, whose actual Wrong result is not a declaration of linguistic invalidity, and the retained Alternative/hint controls.
The earlier unpublished 山彦 input produced172 protected やまひこ exposures and exit1. Its original report/output are retained. The current candidate does not add that question; this is not an engine fix, a native repair of that old question or a clearance of retained 峰/ね. 彦星 was not a separate executed trial. Kanji native protection covers frozen arrays; supplemental publisher readings remain separate retained-port evidence.
The reverse-kanji evidence is the existing bounded port, carried from v3: ten fallback prompts, four reverse-reading checks, no new recorded collisions. The full-pin reverse-word source screen reads219335 families, six new whole-word donor keys and5818 retained primary identities;16 families match and zero potential retained targets result. That is a source join, not a native reverse execution; nine matched families supplement the144 committed source entries in the common packet.
Legacy gates are v3, before removing only 'quite' from 報 and 'simply' from 巽位. All affected front matter is unchanged. Lint retains exit1 with13 errors/30 warnings; the other eight recorded diagnostic commands exit0. The original implementation and unedited output are supplied, not relabelled clean. Canonical v4 validation reports zero errors, manifest was regenerated, and the signed-snapshot audit passes. No fresh unit-suite execution is claimed for this content-only batch.
Fresh local signed-commit archive checks verify11357 runtime hashes,18 additions,seven changes,no removals. Four deterministic indexed packages contain11358 files including manifest. All32 staged blobs were freshly matched to the commit; none has CRLF. The five RareHan ranges are scanned in affected Markdown, not a font/device acceptance test. No public CI, immutable downloaded ZIP, public packages or publication is claimed.
Rendering:38 full images and13 mobile table-edge captures for19 articles, at exact paths in render-locations. Four full images plus 報's table edge are v4; the other46 captures carry byte-identical article bodies from v3. GFM/local responsive CSS in headless Edge, desktop1280x900/mobile390x844, not Android/physical-phone/fonts/accessibility. Inspect images appropriate to your facet and state actual pixel coverage; hashes and metadata are not visual reads.
Initial reviewers are blind. No writer diagnostic reconciliation, guard rationale, scorecard, rejected formatting trial or peer report is supplied. Keep tools strictly serial, one direct call per response; complete truncated reads and stop on denial rather than using other tools or paths.
""")
inventory = {p.name: {"sha256": sha(p.read_bytes()), "bytes": p.stat().st_size,
                       "lines": len(p.read_text("utf-8").splitlines())}
             for p in sorted(packet.iterdir())}
(packet / "inventory.json").write_text(json.dumps(inventory, ensure_ascii=False, indent=2) + "\n",
                                      "utf-8", newline="\n")
print(json.dumps({"snapshot": snapshot, "packet": str(packet), "files": len(inventory),
                  "currentContentNativeWitnesses": len(run_index), "typeWitness": True,
                  "runtimeHashes": 11357, "fullImages": 38, "edgeImages": edge_count}))
