"""Freeze raw checks and mechanisms, without writer or peer review verdicts."""
from pathlib import Path

F = Path(__file__).parent
setup = (F / "b191_packet.py").read_text("utf-8").split('new = [f"kanji/', 1)[0]
setup = setup.replace("b191", "b210").replace("B191", "B210")
setup = setup.replace("batch-191", "batch-210").replace('"191"', '"210"')
setup = setup.replace('"b210-packet-"', '"b210-mechanical-"')
exec(compile(setup, "B210 mechanical packet setup", "exec"))
assert snapshot == "8e681945b0c762b3504be9428eb998f1834bc587"
version = manifest["contentVersion"]
assert version == "8a2225bdb5d1b89f"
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
    supplied_text("gate-" + name, f"b210-gates-integrated-v3/{name}.txt")
codes = load("b210-gates-integrated-v3/results.json")
assert {k for k, v in codes.items() if v} == {"lint"}
json_document("gate-exit-codes", codes)
for name in ("audit", "packages"):
    supplied_text("freeze-" + name, f"b210-freeze-gates-v3/{name}.txt")
json_document("freeze", load("b210-review-freeze-v3.json"))
for name in ("validate", "manifest"):
    supplied_text(name, f"b210-author-checks-v3/{name}.txt")
json_document("canonical-and-readability", load("b210-author-checks-v3/results.json"))
reverse = load("b210-integrated-v3-bound-reverse-kanji.json")
assert reverse["currentContentVersion"] == version
json_document("reverse-kanji-port", reverse)
screen = load("b210-six-v3-reverse-word-screen.json")
assert screen["contentVersion"] == version and screen["potentialRetainedTargets"] == []
json_document("reverse-word-source-screen", screen)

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
for category, mode, folder, source_name, source_key in (
    ("kanji", "reading", "b210-native-kanji-v2", "B210.kt", "harnessSha256"),
    ("kanji", "meaning", "b210-native-kanji-v2", "B210.kt", "harnessSha256"),
    ("words", "reading", "b210-native-words-v2", "Replay.kt", "compiledSourceSha256"),
    ("words", "meaning", "b210-native-words-v2", "Replay.kt", "compiledSourceSha256"),
):
    relative, prefix = folder + "/" + mode + "-integrated-v3", category + "-" + mode
    value = load(relative + "/report.json")
    assert value["contentVersion"] == version and value["manifestSha256"] == sha(blob("manifest.json"))
    assert value["exitCode"] == 0 and value["androidRevision"] == app
    hashes = value.pop("allKanjiHashes" if category == "kanji" else "allWordHashes")
    assert hashes == {n: h for n, h in manifest["files"].items()
                      if n.startswith(category + "/") and n.endswith(".md")}
    value["inputArticleHashCount"] = len(hashes)
    value["allInputHashesMatchSignedManifest"] = True
    for leaf, key in (("stdout.tsv", "stdoutSha256"), ("stderr.txt", "stderrSha256")):
        assert sha(location(relative + "/" + leaf).read_bytes()) == value[key]
        supplied_text("native-" + prefix + "-" + Path(leaf).stem, relative + "/" + leaf)
    binary = "kanji.bin" if category == "kanji" else "words.bin"
    assert sha(location(relative + "/" + binary).read_bytes()) == value["inputSha256"]
    assert sha(location(folder + "/compiler/" + source_name).read_bytes()) == value[source_key]
    assert sha(location(folder + "/compiler/harness.jar").read_bytes()) == value["compiledJarSha256"]
    if mode == "reading":
        supplied_text("native-" + category + "-harness", folder + "/compiler/" + source_name)
        json_document("native-" + category + "-compiler-command",
                      load(folder + "/compiler/command.json"))
    value["rawReportPath"] = str(location(relative + "/report.json"))
    value["rawReportSha256"] = bindings[relative + "/report.json"]
    json_document("native-" + prefix, value)
    run_index.append({k: value[k] for k in ("mode", "contentVersion", "exitCode", "resultLines",
                                         "rawReportPath", "rawReportSha256")})
json_document("native-run-index", run_index)
for category in ("word", "kanji"):
    cases = load("b210-" + category + "-cases-v2.json")
    json_document("literal-" + category + "-cases", {
        "directGuards": cases["directGuards"], "uniquePairCount": cases["uniquePairCount"],
        "projection": "Exact executed pair values. Authored provenance commentary is withheld for blind review; raw input hash remains in proof-bindings.",
    })

type_folder = "b210-native-type-integrated-v3"
type_report = load(type_folder + "/report.json")
assert type_report["contentVersion"] == version and type_report["manifestSha256"] == sha(blob("manifest.json"))
assert type_report["parsedWordsPerStage"] == 5835 and type_report["casesPerStage"] == 62
assert sha(location(type_folder + "/N1ReviewedSpellingType.kt").read_bytes()) == type_report["harnessSha256"]
assert sha(location(type_folder + "/harness.jar").read_bytes()) == type_report["compiledJarSha256"]
assert len(type_report["changes"]) == 25 and len(type_report["gradeChanges"]) == 12
json_document("native-type-report", type_report)
json_document("native-type-compiler-command", load(type_folder + "/compile-command.json"))
stage_hashes, removed = {}, {}
for stage in ("without-target-declarations", "installed"):
    relative = type_folder + "/" + stage
    value = load(relative + ".json")
    hashes = value.pop("allInputHashes")
    assert len(hashes) == 5835 and value["exitCode"] == 0
    stage_hashes[stage] = hashes
    if stage == "installed":
        assert hashes == {n: h for n, h in manifest["files"].items()
                          if n.startswith("words/") and n.endswith(".md")}
    else:
        removed = value["removedDeclarations"]
    assert sha(location(relative + "-input.tsv").read_bytes()) == value["inputSha256"]
    value["inputArticleHashCount"] = len(hashes)
    for leaf, key in (("stdout.tsv", "stdoutSha256"), ("stderr.txt", "stderrSha256")):
        assert sha(location(relative + "-" + leaf).read_bytes()) == value[key]
        supplied_text("native-type-" + stage + "-" + Path(leaf).stem, relative + "-" + leaf)
    json_document("native-type-" + stage, value)
assert {n for n in stage_hashes["installed"]
        if stage_hashes["installed"][n] != stage_hashes["without-target-declarations"][n]} == {
            n for n, fields in removed.items() if fields}
supplied_text("native-type-harness", type_folder + "/N1ReviewedSpellingType.kt")

for name in ("b210_integrated_gates.py", "b171_legacy_check.py",
             "b210-integrated-v3-reverse-expanded.py", "b171_reverse_kanji.py",
             "b210_native_kanji_v2.py", "b210_native_words_v2.py",
             "b210_native_words_v2.kt", "b210_native_type_v2.py", "b210_reverse_word_screen_v3.py"):
    supplied_text(Path(name).stem + "-code", name)
for name in ("reading_options.py", "reading_exposure.py", "n1_batch_tool.py", "quiz_safety.py"):
    document(name[:-3] + "-code", text("docs/n1-handoffs/2026-11-25/code/lean/" + name))
document("current-audit", text("tools/audit_n1_batch.py"))
candidate = load("b210-candidate-bindings-v3.json")
assert candidate["snapshot"] == snapshot and len(candidate["bindings"]) == 33
for name, row in candidate["bindings"].items():
    raw = blob(name)
    assert sha(raw) == row["sha256"] and len(raw) == row["bytes"], name
candidate["freshCommitComparison"] = {"snapshot": snapshot, "matchingBlobs": 33}
json_document("candidate-committed-blobs", candidate)
supplied_text("full-tools-tests", "b210-integrated-v3-unittest.txt")
manifest_record = load("b210-manifest-" + snapshot[:12] + ".json")
assert manifest_record["verifiedRuntimeHashes"] == 11388
assert (manifest_record["addedRuntimePaths"], manifest_record["modifiedRuntimePaths"],
        manifest_record["removedRuntimePaths"]) == (16, 10, 0)
json_document("manifest", manifest_record)

render = load("b210-author-v3-render/results.json")
assert render["contentVersion"] == version and len(render["captures"]) == 42
images = []
for capture in render["captures"]:
    records = [(capture["screenshot"], capture["screenshotSha256"], "full-page")]
    records += [(t["rightEdgeCapture"], t["rightEdgeSha256"], "table-right-edge")
                for t in capture["facts"]["tables"] if "rightEdgeCapture" in t]
    for name, digest, kind in records:
        path = location("b210-author-v3-render/" + name)
        assert sha(path.read_bytes()) == digest
        images.append({"article": capture["article"], "viewport": capture["viewport"],
                       "kind": kind, "path": str(path), "sha256": digest})
assert len(images) == 54
sources = {}
for row in load("b210-author-v3-preview/inventory.json")["articles"]:
    name = row["article"]
    raw = root.joinpath(*name.split("/")).read_bytes()
    assert sha(raw) == row["rawSha256"]
    assert sha(raw.replace(b"\r\n", b"\n")) == manifest["files"][name]
    sources[name] = {"rawSha256": sha(raw), "canonicalSha256": manifest["files"][name]}
assert len(sources) == 21
json_document("render-locations", {
    "snapshot": snapshot, "contentVersion": version, "renderer": render["renderer"],
    "browser": render["browser"], "viewports": {"desktop": [1280, 900], "mobile": [390, 844]},
    "sources": sources, "images": images, "limits": render["limits"],
    "timing": "All twenty-one displayed bodies and the preview headers bind this signed content. Hash checks and automated layout checks are not pixel inspection; no writer visual verdict is supplied.",
})
json_document("render-layout-facts", render)
rare = {}
for name in sources:
    points = sorted({ord(c) for c in text(name) if
                     0x2E80 <= ord(c) <= 0x2FDF or 0x3400 <= ord(c) <= 0x4DBF or
                     0xF900 <= ord(c) <= 0xFAFF or 0x20000 <= ord(c) <= 0x2FFFF})
    if points:
        rare[name] = [f"U+{point:04X}" for point in points]
json_document("rare-glyph-screen", {
    "scope": sorted(sources), "matchedCodepoints": rare,
    "limits": "Text scan of twenty-one active articles only. Does not verify native font inventory, Android rendering, or clear the separate historical font issue.",
})
json_document("proof-bindings", {
    "snapshot": snapshot, "baseCommit": ledger["baseCommit"], "contentVersion": version,
    "inputs": bindings,
    "timing": "Expanded native witnesses, canonical/readability checks, full tools tests, renders and committed archive/package checks ran on this signed integrated tree; every installed input hash matches its manifest. No public CI, GitHub archive or release download has yet been checked for this candidate.",
})
put("snapshot.txt", f"""B210 integrated mechanical supplement: {snapshot}; contentVersion {version}.
Shared sample: b210-packet-{snapshot[:12]}. Eleven new and ten retained articles;120 complete committed JMdict families plus four additional reverse-screen families;172 complete comparison articles; unfiltered2071-kanji/5835-word catalogs. Evidence here is not writer or peer acceptance.
The integrated base is1fe8f3b5f6728febec851b7ea5b4ea8ce3ddd359; selection remains5bb77c76a45629d2f11dc3ac1ba9dcf2b7f90873. Both signed candidate ancestors are preserved, and upstream使/用 blobs are unchanged. Metadata/reading source-index files equal the integrated base. This is a local signed candidate, not publication.
Current-content JVM witnesses: Kanji Reading five selected keys,143 pools,9152 draws,zero measured violations; Kanji Meaning46 direct pairs,17664 partial and6528 full draws,zero measured violations. Word Reading six targets,24 pools,1536 draws,zero measured violations. Word Meaning28 direct pairs,29 targets,21504 counterfactual and21504 installed partial draws plus7424 full draws,zero final measured violations. Consult source for sparse-pool limits and exact operations.
Android revision: fb79ecd86659cbb8f6e458aee1acbe6e85cc4f20. Kanji and Type use the real core; Word selectors use exact native fragments, all eleven WordCard fields and a disclosed six-value WordDirection stand-in. Real Type parses5835 words and62 selected cases per stage. The current-corpus control strips Type declarations from nine eligible target identities; six actually have declarations. Twenty-five whole rows differ, including hints; twelve verdicts change. KanaOnly is not full correct recall. Four earlier controls remain unchanged. Actual grades do not establish linguistic exclusivity.
Exact-base reverse kanji port: ten fallback prompts,zero newly reachable meaning options,eight reading checks,zero new non-name or name-only collisions. The name-only秀/しょう Starter-plus-holder witness already occurs before and after; it is not newly introduced. This is a port, not fresh native reverse execution. The full-pin word join scans219335 families,six new donor keys,5829 retained identities,ten matched families and zero potential retained targets.
Legacy lint remains exit1 with15 errors/35 warnings. All original output and code are supplied. The four added warnings concern retained印's source/curation fields and retained目印's citation line. The errors match the earlier structure-allowlist/inherited-row set; this is not a clean legacy-lint result. The other eight scoped diagnostics exit0; canonical validation reports0 errors. Whole-file readability remains nonzero for unchanged 'simply' in押 and押す. The current full tools suite ran526 tests and returned OK. No client/audit/validator code was changed.
Exact committed archive checking verifies11388 runtime hashes:16 additions,ten modifications,no removals against the integrated base. Four indexed packages contain11389 entries including manifest. All33 candidate blobs are bound. All three unpublished candidate commits have locally valid registered-key signatures with the stop-cran committer identity; remote verification still belongs to publication. Local checks do not substitute for exact-SHA public CI or served-download receipts.
Rendering:42 full-page images and12 mobile table-right-edge captures for all21 articles. Headers and bodies bind8a2225bdb5d1b89f. The renderer is GitHub GFM/local CSS in headless Edge at1280x900 and390x844, not native Android or physical-phone evidence. Inspect appropriate images and report exact actual coverage; generation, hashes and layout assertions are not visual review.
No author rubric, selection adjudication or peer findings are supplied. Review the assigned facet and scoped coverage separately. Tools remain strictly serial, one direct call per response; finish truncated reads and stop on denial. No edits, publication, nested agents or persistent processes.
""")
inventory = {p.name: {"sha256": sha(p.read_bytes()), "bytes": p.stat().st_size,
                       "lines": len(p.read_text("utf-8").splitlines())}
             for p in sorted(packet.iterdir())}
(packet / "inventory.json").write_text(json.dumps(inventory, ensure_ascii=False, indent=2) + "\n",
                                      "utf-8", newline="\n")
print(json.dumps({"snapshot": snapshot, "packet": str(packet), "files": len(inventory),
                  "nativeWitnesses": len(run_index), "typeCases": 62,
                  "runtimeHashes": 11388, "renderImages": len(images),
                  "rareGlyphMatches": rare}, ensure_ascii=False))
