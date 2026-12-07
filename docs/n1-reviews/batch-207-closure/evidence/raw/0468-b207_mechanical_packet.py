"""Freeze raw B207 mechanisms and checks without author adjudication."""
from pathlib import Path

F = Path(__file__).parent
setup = (F / "b191_packet.py").read_text("utf-8").split('new = [f"kanji/', 1)[0]
setup = setup.replace("b191", "b207").replace("B191", "B207")
setup = setup.replace("batch-191", "batch-207").replace('"191"', '"207"')
setup = setup.replace('"b207-packet-"', '"b207-mechanical-"')
exec(compile(setup, "B207 mechanical packet setup", "exec"))
assert snapshot == "832e38bf973109d7bbac23b803214bafc272ffe8"
version = manifest["contentVersion"]
assert version == "494c5621c64b6a0a"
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
    supplied_text("gate-" + name, f"b207-gates-author-v3/{name}.txt")
codes = load("b207-gates-author-v3/results.json")
assert {k for k, v in codes.items() if v != 0} == {"reading_options", "lint"}
json_document("gate-exit-codes", codes)
for name in ("archive", "audit", "budget", "packages"):
    supplied_text("freeze-" + name, f"b207-freeze-gates-v1/{name}.txt")
json_document("freeze", load("b207-review-freeze.json"))
supplied_text("validate", "b207-final-author-validate.txt")
supplied_text("unit-tests", "b207-unit-tests.txt")
json_document("reverse-kanji-port", load("b207-author-v4-reverse-kanji.json"))
screen = load("b207-reverse-word-screen.json")
assert screen["contentVersion"] == version and screen["potentialRetainedTargets"] == []
json_document("reverse-word-source-screen", screen)
supplied_text("reverse-word-source-screen-code", "b207_reverse_word_screen.py")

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

carry = load("b207-final-author-binding/binding.json")
assert carry["currentContentVersion"] == version
assert carry["currentManifestSha256"] == sha(blob("manifest.json"))
old_manifest = load("b207-draft-v3/manifest.json")
assert old_manifest["contentVersion"] == carry["beforeContentVersion"] == "71699c55863f5498"
assert {n for n, h in manifest["files"].items() if old_manifest["files"].get(n) != h} == {"kanji/嶺.md"}
old_mine = location("b207-draft-v3/kanji/嶺.md").read_text("utf-8")
assert old_mine.replace("not simply [見]", "not [見]") == text("kanji/嶺.md")
assert old_mine.split("---", 2)[1] == text("kanji/嶺.md").split("---", 2)[1]
json_document("final-header-and-word-binding", carry)
supplied_text("final-header-and-word-binding-code", "b207_final_author_binding.py")
run_index = []
for category, mode, folder, compiler, source_name, source_key in (
    ("kanji", "reading", "b207-native-kanji-v2", "b207-native-kanji-v2/compiler", "B207.kt", "harnessSha256"),
    ("kanji", "meaning", "b207-native-kanji-v2", "b207-native-kanji-v2/compiler", "B207.kt", "harnessSha256"),
    ("words", "reading", "b207-native-words-v3", "b207-native-words-v3/compiler", "Replay.kt", "compiledSourceSha256"),
    ("words", "meaning", "b207-native-words-v3", "b207-native-words-v3/compiler", "Replay.kt", "compiledSourceSha256"),
):
    relative, prefix = folder + "/" + mode + "-final-author", category + "-" + mode
    value = load(relative + "/report.json")
    assert value["contentVersion"] == old_manifest["contentVersion"]
    assert value["manifestSha256"] == sha(location("b207-draft-v3/manifest.json").read_bytes())
    assert value["exitCode"] == 0 and value["androidRevision"] == app
    hashes = value.pop("allKanjiHashes" if category == "kanji" else "allWordHashes")
    expected = {n: h for n, h in old_manifest["files"].items() if n.startswith(category + "/") and n.endswith(".md")}
    assert hashes == expected
    value["inputArticleHashCount"] = len(hashes)
    value["currentHashDifferences"] = [n for n, h in hashes.items() if manifest["files"][n] != h]
    assert value["currentHashDifferences"] == (["kanji/嶺.md"] if category == "kanji" else [])
    for leaf, key in (("stdout.tsv", "stdoutSha256"), ("stderr.txt", "stderrSha256")):
        assert sha(location(relative + "/" + leaf).read_bytes()) == value[key]
        supplied_text("native-" + prefix + "-" + Path(leaf).stem, relative + "/" + leaf)
    binary = "kanji.bin" if category == "kanji" else "words.bin"
    assert sha(location(relative + "/" + binary).read_bytes()) == value["inputSha256"]
    assert sha(location(compiler + "/" + source_name).read_bytes()) == value[source_key]
    assert sha(location(compiler + "/harness.jar").read_bytes()) == value["compiledJarSha256"]
    if mode == "reading":
        supplied_text("native-" + category + "-harness", compiler + "/" + source_name)
    if value.get("control"):
        assert value["control"]["exitCode"] == 1
        for leaf, key in (("control-stdout.tsv", "stdoutSha256"), ("control-stderr.txt", "stderrSha256")):
            assert sha(location(relative + "/" + leaf).read_bytes()) == value["control"][key]
            supplied_text("native-" + prefix + "-" + Path(leaf).stem, relative + "/" + leaf)
    value["rawReportPath"] = str(location(relative + "/report.json"))
    value["rawReportSha256"] = bindings[relative + "/report.json"]
    json_document("native-" + prefix, value)
    run_index.append({k: value[k] for k in ("mode", "contentVersion", "exitCode", "resultLines",
                                           "rawReportPath", "rawReportSha256")})
json_document("native-run-index", run_index)
cases = load("b207-word-cases-v2.json")
json_document("literal-word-cases", {k: cases[k] for k in ("batch", "directGuards", "uniquePairCount", "scope")})

type_report = load("b207-native-type-v2/report.json")
assert type_report["contentVersion"] == old_manifest["contentVersion"]
assert type_report["parsedWordsPerStage"] == 5818 and type_report["casesPerStage"] == 18
assert sha(location("b207-native-type-v2/N1ReviewedSpellingType.kt").read_bytes()) == type_report["harnessSha256"]
assert sha(location("b207-native-type-v2/harness.jar").read_bytes()) == type_report["compiledJarSha256"]
json_document("native-type-report", type_report)
for stage in ("without-target-hints", "installed"):
    relative = "b207-native-type-v2/" + stage
    value = load(relative + ".json")
    hashes = value.pop("allInputHashes")
    assert len(hashes) == 5818 and value["exitCode"] == 0
    if stage == "installed":
        assert hashes == {n: h for n, h in manifest["files"].items() if n.startswith("words/") and n.endswith(".md")}
    assert sha(location(relative + "-input.tsv").read_bytes()) == value["inputSha256"]
    value["inputArticleHashCount"] = len(hashes)
    for leaf, key in (("stdout.tsv", "stdoutSha256"), ("stderr.txt", "stderrSha256")):
        assert sha(location(relative + "-" + leaf).read_bytes()) == value[key]
        supplied_text("native-type-" + stage + "-" + Path(leaf).stem, relative + "-" + leaf)
    json_document("native-type-" + stage, value)
supplied_text("native-type-harness", "b207-native-type-v2/N1ReviewedSpellingType.kt")
for name in ("b207_checks.py", "b171_legacy_check.py", "b207-author-v3-gates-effective.py",
             "b207-author-v4-reverse-effective.py", "b171_reverse_kanji.py",
             "b207_native_kanji_v2.py", "b207_native_words_v3.py", "b207_native_words_v3.kt",
             "b207_type_cues_v2.py"):
    supplied_text(Path(name).stem + "-code", name)
for name in ("reading_options.py", "reading_exposure.py", "n1_batch_tool.py"):
    document(name[:-3] + "-code", text("docs/n1-handoffs/2026-11-25/code/lean/" + name))

staged = load("b207-staged-verification.json")
assert len(staged["bindings"]) == 30
for name, row in staged["bindings"].items():
    raw = blob(name)
    assert sha(raw) == row["sha256"] and len(raw) == row["bytes"], name
staged["freshCommitComparison"] = {"snapshot": snapshot, "matchingBlobs": 30}
json_document("staged-and-committed-blobs", staged)
manifest_record = load("b207-manifest-" + snapshot[:12] + ".json")
assert manifest_record["verifiedRuntimeHashes"] == 11339
assert (manifest_record["addedRuntimePaths"], manifest_record["modifiedRuntimePaths"],
        manifest_record["removedRuntimePaths"]) == (16, 6, 0)
json_document("manifest", manifest_record)

render = load("b207-final-render-bindings.json")
assert render["contentVersion"] == version and len(render["sources"]) == 17
assert len(render["captures"]) == 34
render.pop("authorObservation")
render["freshVsCarried"] = "Thirty-two images retain exact normalized article bytes from v3; two full images and one table edge for 嶺 were captured after the single English-token change. This binding is not a new capture or a reviewer pixel-coverage claim."
edge_count = 0
for name, row in render["sources"].items():
    raw = root.joinpath(*name.split("/")).read_bytes()
    assert sha(raw) == row["rawSha256"]
    assert sha(raw.replace(b"\r\n", b"\n")) == manifest["files"][name]
    row["canonicalManifestSha256"] = manifest["files"][name]
for row in render["captures"]:
    assert sha(Path(row["path"]).read_bytes()) == row["screenshotSha256"]
    row.pop("actuallyInspected")
    for edge in row["rightEdgeImages"]:
        assert sha(Path(edge["path"]).read_bytes()) == edge["sha256"]
        edge.pop("actuallyInspected")
        edge_count += 1
assert edge_count == 10
json_document("render-captures", render)
json_document("render-locations", {
    "snapshot": snapshot, "contentVersion": version,
    "counts": {"articles": 17, "fullImages": 34, "rightEdgeImages": 10},
    "images": [{k: row[k] for k in ("article", "viewport", "path", "screenshotSha256", "rightEdgeImages")}
               for row in render["captures"]],
    "limits": render["limits"],
})
json_document("proof-bindings", {
    "snapshot": snapshot, "baseCommit": ledger["baseCommit"], "contentVersion": version,
    "inputs": bindings,
    "timing": "Native runs used the installed v3 draft. Current v4 differs in one English body token; every consumed kanji header and every word byte are unchanged. Full kanji.bin bytes are not claimed equal across that body edit. This packager checks hashes and bindings, not new JVM executions. Archive, audit, budget and packages are fresh signed-commit local checks. Public CI and delivery remain pending.",
})
put("snapshot.txt", f"""B207 raw mechanical supplement: {snapshot}; contentVersion {version}.
Shared sample: b207-packet-{snapshot[:12]}, eleven new and six retained complete articles, 147 full dictionary families, 97 complete comparison articles and unfiltered metadata catalogs. Evidence is not author/peer acceptance.
Four original native JVM option witnesses used draft v3, CV71699c55863f5498. After removing one English filler token from 嶺, the current v4 has identical consumed kanji headers and all word bytes. The binding is fresh; those executions are carried, not rerun. The full kanji.bin includes bodies and is not byte-identical to a hypothetical new serialization.
Kanji Reading: seven deduplicated keys, 47 pools, 3008 draws, zero candidate exposures; replacing only 嶺's preferred donors with 根/今/目 yields 226 exposures and exit1. Starter donor lower bounds are not universally three. Kanji Meaning: 37 literal direct pairs, 14208 partial and 4224 full draws, zero tracked failures. Word Reading: eight targets, 34 pools, 2176 draws, zero new-target failures but 136 pre-existing 峰/ね exposures. Word Meaning: 21 literal pairs, 28 pools, 16128 counterfactual/16128 guarded partial draws plus7168 full draws, zero final tracked failures. Inspect raw outputs, controls and complete native code, not just these counts.
Actual Android core JAR and source revision: fb79ecd86659cbb8f6e458aee1acbe6e85cc4f20. Kanji runs use the real core. Word runs use bound native fragments and a disclosed WordDirection compile stand-in, with Python field serialization. Type uses the real ContentParser and TypedAnswer, 5818 words and18 supplied inputs in two stages; the counterfactual removes only six hints, all sampled grades stay unchanged. Six actual cues appear in the installed stage. These finite witnesses do not certify arbitrary pools, all semantic alternatives or full importer/Room/UI/scheduler/device behavior.
The reverse-kanji result is a retained port. The separate full pinned-dictionary reverse-word screen reads219335 entries, six new whole-word donor keys,5812 retained primary identities and12 matching families; zero potential targets is a source-screen result, NOT a fresh native reverse-word execution.
Raw legacy reading_options exits1 and lint exits1; their original output and implementation are supplied for independent assessment. Do not silently count diagnostic failures as clean gates. Canonical validation has zero errors; canonical signed-snapshot audit passes. The recorded515-test unit execution is carried from authoring, not rerun by this packager.
Fresh local signed-commit archive checks verify11339 runtime hashes,16 additions,six changes,no removals. Four deterministic indexed packages contain11340 files including manifest. Thirty staged blobs were freshly compared to the signed commit. A targeted 水 normalization changes its raw line endings; use the companion CR-ignoring diff to identify teaching changes. No public CI, immutable downloaded ZIP, public package feed or publication is claimed.
Rendering:34 full images and10 mobile table-right-edge captures for17 articles, supplied at exact paths in render-locations. Desktop1280x900/mobile390x844, GFM/local-CSS in headless Edge, not Android/physical-phone/font acceptance. Inspect required images and report your actual pixel scope; metadata availability or a hash is not a visual read.
Initial reviewers are blind. No author diagnostic reconciliation, guard rationale, scorecard, rejected formatting trial or peer report is supplied. Keep tools strictly serial, one direct call per response, complete truncated reads, and stop on denied access rather than alternate paths/tools.
""")
inventory = {p.name: {"sha256": sha(p.read_bytes()), "bytes": p.stat().st_size,
                       "lines": len(p.read_text("utf-8").splitlines())}
             for p in sorted(packet.iterdir())}
(packet / "inventory.json").write_text(json.dumps(inventory, ensure_ascii=False, indent=2) + "\n",
                                      "utf-8", newline="\n")
print(json.dumps({"snapshot": snapshot, "packet": str(packet), "files": len(inventory),
                  "optionExecutionsCarried": len(run_index), "typeWitness": True,
                  "runtimeHashes": 11339, "fullImages": 34, "edgeImages": edge_count}))
