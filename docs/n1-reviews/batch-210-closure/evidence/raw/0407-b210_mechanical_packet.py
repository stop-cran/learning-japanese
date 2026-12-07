"""Freeze raw checks and mechanisms, without writer or peer review verdicts."""
from pathlib import Path

F = Path(__file__).parent
setup = (F / "b191_packet.py").read_text("utf-8").split('new = [f"kanji/', 1)[0]
setup = setup.replace("b191", "b210").replace("B191", "B210")
setup = setup.replace("batch-191", "batch-210").replace('"191"', '"210"')
setup = setup.replace('"b210-packet-"', '"b210-mechanical-"')
exec(compile(setup, "B210 mechanical packet setup", "exec"))
assert snapshot == "bb68643ca658ebbc8b895b06778a4246c76bdfed"
version = manifest["contentVersion"]
assert version == "ae1dc7be3dcf87fb"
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
    supplied_text("gate-" + name, f"b210-gates-draft-v2/{name}.txt")
codes = load("b210-gates-draft-v2/results.json")
assert {k for k, v in codes.items() if v} == {"lint"}
json_document("gate-exit-codes", codes)
for name in ("archive", "audit", "budget", "packages"):
    supplied_text("freeze-" + name, f"b210-freeze-gates-v1/{name}.txt")
json_document("freeze", load("b210-review-freeze.json"))
for name in ("validate", "manifest"):
    supplied_text(name, f"b210-author-checks-v2/{name}.txt")
json_document("canonical-and-readability", load("b210-author-checks-v2/results.json"))
reverse = load("b210-draft-v2-bound-reverse-kanji.json")
assert reverse["currentContentVersion"] == version
json_document("reverse-kanji-port", reverse)
screen = load("b210-four-v2-reverse-word-screen.json")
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
    ("kanji", "reading", "b210-native-kanji-v1", "B210.kt", "harnessSha256"),
    ("kanji", "meaning", "b210-native-kanji-v1", "B210.kt", "harnessSha256"),
    ("words", "reading", "b210-native-words-v1", "Replay.kt", "compiledSourceSha256"),
    ("words", "meaning", "b210-native-words-v1", "Replay.kt", "compiledSourceSha256"),
):
    relative, prefix = folder + "/" + mode + "-draft-v2", category + "-" + mode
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
    cases = load("b210-" + category + "-cases-v1.json")
    json_document("literal-" + category + "-cases", cases)

type_folder = "b210-native-type-draft-v2"
type_report = load(type_folder + "/report.json")
assert type_report["contentVersion"] == version and type_report["manifestSha256"] == sha(blob("manifest.json"))
assert type_report["parsedWordsPerStage"] == 5833 and type_report["casesPerStage"] == 36
assert sha(location(type_folder + "/N1ReviewedSpellingType.kt").read_bytes()) == type_report["harnessSha256"]
assert sha(location(type_folder + "/harness.jar").read_bytes()) == type_report["compiledJarSha256"]
json_document("native-type-report", type_report)
json_document("native-type-compiler-command", load(type_folder + "/compile-command.json"))
stage_hashes, removed = {}, {}
for stage in ("without-target-declarations", "installed"):
    relative = type_folder + "/" + stage
    value = load(relative + ".json")
    hashes = value.pop("allInputHashes")
    assert len(hashes) == 5833 and value["exitCode"] == 0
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

for name in ("b210_checks.py", "b206_checks.py", "b171_legacy_check.py",
             "b210-draft-v2-gates-effective.py", "b210-draft-v2-reverse-expanded.py",
             "b171_reverse_kanji.py", "b210_native_kanji_v1.py", "b210_native_words_v1.py",
             "b210_native_words_v1.kt", "b210_native_type_v1.py", "b210-reverse-word-v2-effective.py"):
    supplied_text(Path(name).stem + "-code", name)
for name in ("reading_options.py", "reading_exposure.py", "n1_batch_tool.py", "quiz_safety.py"):
    document(name[:-3] + "-code", text("docs/n1-handoffs/2026-11-25/code/lean/" + name))
document("current-audit", text("tools/audit_n1_batch.py"))
staged = load("b210-staged-verification.json")
assert len(staged["bindings"]) == 30
for name, row in staged["bindings"].items():
    raw = blob(name)
    assert sha(raw) == row["sha256"] and len(raw) == row["bytes"], name
staged["freshCommitComparison"] = {"snapshot": snapshot, "matchingBlobs": 30}
json_document("staged-and-committed-blobs", staged)
manifest_record = load("b210-manifest-" + snapshot[:12] + ".json")
assert manifest_record["verifiedRuntimeHashes"] == 11386
assert (manifest_record["addedRuntimePaths"], manifest_record["modifiedRuntimePaths"],
        manifest_record["removedRuntimePaths"]) == (14, 9, 0)
json_document("manifest", manifest_record)

render = load("b210-author-v2-render/results.json")
assert render["contentVersion"] == version and len(render["captures"]) == 36
images = []
for capture in render["captures"]:
    records = [(capture["screenshot"], capture["screenshotSha256"], "full-page")]
    records += [(t["rightEdgeCapture"], t["rightEdgeSha256"], "table-right-edge")
                for t in capture["facts"]["tables"] if "rightEdgeCapture" in t]
    for name, digest, kind in records:
        path = location("b210-author-v2-render/" + name)
        assert sha(path.read_bytes()) == digest
        images.append({"article": capture["article"], "viewport": capture["viewport"],
                       "kind": kind, "path": str(path), "sha256": digest})
assert len(images) == 47
sources = {}
for row in load("b210-author-v2-preview/inventory.json")["articles"]:
    name = row["article"]
    raw = root.joinpath(*name.split("/")).read_bytes()
    assert sha(raw) == row["rawSha256"]
    assert sha(raw.replace(b"\r\n", b"\n")) == manifest["files"][name]
    sources[name] = {"rawSha256": sha(raw), "canonicalSha256": manifest["files"][name]}
assert len(sources) == 18
json_document("render-locations", {
    "snapshot": snapshot, "contentVersion": version, "renderer": render["renderer"],
    "browser": render["browser"], "viewports": {"desktop": [1280, 900], "mobile": [390, 844]},
    "sources": sources, "images": images, "limits": render["limits"],
    "timing": "All eighteen displayed bodies and the preview headers bind this signed content. Hash checks and automated layout checks are not pixel inspection; no writer visual verdict is supplied.",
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
    "limits": "Text scan of eighteen active articles only. Does not verify native font inventory, Android rendering, or clear the separate historical font issue.",
})
json_document("proof-bindings", {
    "snapshot": snapshot, "baseCommit": ledger["baseCommit"], "contentVersion": version,
    "inputs": bindings,
    "timing": "Native witnesses ran before signing; every installed input hash matches the signed manifest. Archive/audit/budget/packages ran at the signed commit. No public CI, GitHub archive or release download has yet been checked for this candidate.",
})
put("snapshot.txt", f"""B210 mechanical supplement: {snapshot}; contentVersion {version}.
Shared blind learner/source packet: b210-packet-{snapshot[:12]}. Nine new and nine retained articles;114 committed complete JMdict families plus three additional reverse-screen families;163 complete comparison articles; unfiltered2071-kanji/5833-word catalogs. Evidence here is not writer or peer acceptance.
Four current-content JVM witnesses: Kanji Reading five selected keys,143 pools,9152 draws,zero measured violations; Kanji Meaning45 direct pairs,17280 partial and6400 full draws,zero measured violations; Word Reading four targets,16 pools,1024 draws,zero measured violations; Word Meaning19 direct pairs,23 targets,14592 counterfactual and14592 installed partial draws plus5888 full draws,zero final measured violations. Consult source for exact definitions and sparse-pool limits.
Real core/extracted Android revision: fb79ecd86659cbb8f6e458aee1acbe6e85cc4f20. Kanji and Type use the real core. Word selectors use exact native fragments, all eleven WordCard fields and a disclosed six-value WordDirection stand-in. Real Type parses5833 words and36 selected cases per stage. Six target identities are eligible for declaration removal in the control; only three have declarations. Nine whole rows change, but only two verdicts: 押捺/押す Wrong to Alternative, and 押捺/おす Wrong to KanaOnly. KanaOnly is not full correct recall. Four earlier controls remain unchanged. Actual grades do not establish linguistic exclusivity.
Exact-baseline reverse kanji port: ten fallback prompts,zero newly reachable meaning options,eight reading checks,zero new non-name or name-only collisions. One name-only 秀/しょう Starter-plus-holder case is drawable both before and after; it is not newly introduced. This is a source/ported calculation, not fresh native reverse execution. Full-pin reverse word join:219335 families,four new donor keys,5829 retained identities,seven matched families,zero potential targets.
Legacy lint remains exit1 with15 errors/31 warnings. Its original output and code are supplied. Other eight scoped diagnostics exit0; canonical validation reports0 errors. Whole-file readability still fails on two unchanged baseline 'simply' occurrences; no green whole-file claim. No repository validator/audit/code changes or new full-tools test run belong to this candidate.
Fresh signed-commit checks verify11386 runtime hashes,14 additions,nine modifications,no removals. Four indexed packages contain11387 files including manifest. All30 staged blobs match the commit; inherited committed CRLF in 名 is preserved and the explicit cr-at-eol whitespace mode is recorded. Local checks do not substitute for future public exact-SHA CI or download receipts.
Rendering:36 full-page images and11 mobile table-right-edge captures for all18 articles. Headers and bodies bind ae1dc7be3dcf87fb. GFM/local CSS in headless Edge at1280x900 and390x844 is not native Android or physical-phone evidence. Inspect appropriate images and report exact actual coverage; image generation and hashes are not visual review.
No writer rubric, selection adjudication or peer findings are supplied. Review the assigned facet and scoped coverage separately. Tools remain strictly serial, one direct call per response; complete truncated reads and stop on denial. No edits, publication, nested agents or persistent processes.
""")
inventory = {p.name: {"sha256": sha(p.read_bytes()), "bytes": p.stat().st_size,
                       "lines": len(p.read_text("utf-8").splitlines())}
             for p in sorted(packet.iterdir())}
(packet / "inventory.json").write_text(json.dumps(inventory, ensure_ascii=False, indent=2) + "\n",
                                      "utf-8", newline="\n")
print(json.dumps({"snapshot": snapshot, "packet": str(packet), "files": len(inventory),
                  "nativeWitnesses": len(run_index), "typeCases": 36,
                  "runtimeHashes": 11386, "renderImages": len(images),
                  "rareGlyphMatches": rare}, ensure_ascii=False))
