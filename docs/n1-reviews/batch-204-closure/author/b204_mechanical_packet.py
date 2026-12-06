"""Bind raw B204 mechanism, delivery and render evidence without author verdicts."""
from pathlib import Path

F = Path(__file__).parent
setup = (F / "b191_packet.py").read_text("utf-8").split('new = [f"kanji/', 1)[0]
setup = setup.replace("b191", "b204").replace("B191", "B204")
setup = setup.replace("batch-191", "batch-204").replace('"191"', '"204"')
setup = setup.replace('"b204-packet-"', '"b204-mechanical-"')
exec(compile(setup, "B204 mechanical packet setup", "exec"))
assert snapshot == "33545cd8713e21c077d80b8c9db8cc82700bb4ff"
version = manifest["contentVersion"]
assert version == "5026189a7eeb2065"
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


for name in ("b204-six-freeze-v1-reverse-kanji.json",
             "b204-six-freeze-v1-word-reading-proof.json",
             "b204-six-freeze-v1-kanji-meaning-proof.json"):
    value = load(name)
    assert value["baseCommit"] == ledger["baseCommit"]
    json_document(Path(name).stem, value)
for name in ("audit", "quiz_safety", "reading_exposure", "reading_options", "lint",
             "meta_scan", "word_quiz", "budget", "grammar"):
    supplied_text("gate-" + name, f"b204-gates-six-author-v2/{name}.txt")
json_document("gate-exit-codes", load("b204-gates-six-author-v2/results.json"))
supplied_text("pre-review-validate", "b204-freeze-validate.txt")
supplied_text("manifest-build", "b204-freeze-manifest.txt")
diagnostics = load("b204-six-author-v2-diagnostics.json")
json_document("exact-base-diagnostics", {
    key: diagnostics[key] for key in
    ("baseCommit", "contentVersion", "reusedBindings", "baselineReproduction", "rawHashes", "limits")
})

native_binding = load("b204-native-source-author-v2/receipt.json")
assert native_binding["observedMain"] == "a0e338c31369d797c63383471c7d201be88c403a"
for name, row in native_binding["bindings"].items():
    raw = (files / "b204-native-source-author-v2" / name).read_bytes()
    assert sha(raw) == row["sha256"] == row["retainedSha256"]
    document("android-" + Path(name).stem, raw.decode("utf-8"))
json_document("native-source-binding", native_binding)
old = "issue73-supported-integrity-1a6dd734e8ab/native-source"
json_document("native-extraction-provenance", load(old + "/provenance.json"))
supplied_text("android-license", old + "/android/LICENSE")
run_index = []
for directory, compiler, prefix in (
    ("b204-native-reading", "b204-native-reading", "reading"),
    ("b204-native-meaning", "b204-native-meaning", "kanji-meaning"),
    ("b204-native-guards", "b200-native-guards", "word-meaning"),
):
    run_directory = files / directory / "six-author-v2"
    name = f"{directory}/six-author-v2/report.json"
    value = load(name)
    for key, category in (("allKanjiHashes", "kanji"), ("allWordHashes", "words")):
        hashes = value.pop(key, {})
        if hashes:
            assert hashes == {n: h for n, h in manifest["files"].items()
                              if n.startswith(category + "/") and n.endswith(".md")}
        value[category + "HashCount"] = len(hashes)
    assert value["contentVersion"] == version
    assert value["manifestSha256"] == sha(blob("manifest.json")) and value["exitCode"] == 0
    for leaf, key in (("stdout.tsv", "stdoutSha256"), ("stderr.txt", "stderrSha256")):
        assert sha((run_directory / leaf).read_bytes()) == value[key]
        supplied_text("native-" + prefix + "-" + Path(leaf).stem,
                      f"{directory}/six-author-v2/{leaf}")
    if "inputSha256" in value:
        assert sha((run_directory / "kanji.bin").read_bytes()) == value["inputSha256"]
    if "wordInputSha256" in value:
        assert sha((run_directory / "words.bin").read_bytes()) == value["wordInputSha256"]
        assert sha((run_directory / "pairs.tsv").read_bytes()) == value["pairsSha256"]
    compiler_directory = files / compiler / "compiler"
    assert sha((compiler_directory / "Replay.kt").read_bytes()) == value["compiledSourceSha256"]
    assert sha((compiler_directory / "harness.jar").read_bytes()) == value["compiledJarSha256"]
    document("native-" + prefix + "-harness", (compiler_directory / "Replay.kt").read_text("utf-8"))
    value["rawReportPath"] = str(run_directory / "report.json")
    value["rawReportSha256"] = bindings[name]
    value["lastStdoutLine"] = (run_directory / "stdout.tsv").read_text("utf-8").splitlines()[-1]
    json_document("native-" + prefix, value)
    run_index.append({key: value[key] for key in
                      ("contentVersion", "exitCode", "lastStdoutLine", "rawReportPath", "rawReportSha256")})
json_document("native-run-index", run_index)
for name in ("b204-word-cases.json", "b204-kanji-cases.json"):
    supplied_text(Path(name).stem, name)
supplied_text("native-word-pairs", "b204-native-guards/six-author-v2/pairs.tsv")
mutations = load("b204-native-guard-mutations-v1/receipt.json")
assert all(c["contentVersion"] == version and c["exitCode"] == 1 and c["expectedRejection"]
           for c in mutations["controls"])
json_document("guard-mutations", mutations)
for kind in ("kanji", "words"):
    for leaf in ("stdout.tsv", "stderr.txt"):
        source = f"b204-native-guard-mutations-v1/{kind}/{leaf}"
        raw = location(source).read_bytes()
        control = next(c for c in mutations["controls"] if c["kind"] == kind)
        assert sha(raw) == control["stdoutSha256" if leaf.startswith("stdout") else "stderrSha256"]
        supplied_text("mutation-" + kind + "-" + Path(leaf).stem, source)
for name in (
    "b204_checks.py", "b171_legacy_check.py",
    "b204-six-author-v2-gates-effective.py",
    "b204-six-freeze-v1-reverse-effective.py", "b171_reverse_kanji.py",
    "b204-six-freeze-v1-word-reading-effective.py", "b173_word_reading_proof.py",
    "b204-six-freeze-v1-kanji-meaning-effective.py",
    "b204_native_reading.py", "b204-native-reading-effective.py",
    "b204_native_meaning.py", "b204-native-meaning-effective.py",
    "b204-native-guards-effective.py", "b204_guard_mutations.py",
):
    supplied_text(Path(name).stem + "-code", name)
for name in ("reading_options.py", "reading_exposure.py"):
    document(name[:-3] + "-code", text("docs/n1-handoffs/2026-11-25/code/lean/" + name))

manifest_record = load(f"b204-manifest-{snapshot[:12]}.json")
assert manifest_record["snapshot"] == snapshot and manifest_record["verifiedRuntimeHashes"] == 11290
assert (manifest_record["addedRuntimePaths"], manifest_record["modifiedRuntimePaths"],
        manifest_record["removedRuntimePaths"]) == (18, 6, 0)
json_document("manifest", manifest_record)
package_text = location("b204-review-freeze-packages.txt").read_text("utf-8-sig")
assert snapshot in package_text and "total 11291 files" in package_text
supplied_text("package-check", "b204-review-freeze-packages.txt")
preview = load("b204-six-author-v2-preview/inventory.json")
assert preview["contentVersion"] == version and len(preview["articles"]) == 18
for row in preview["articles"]:
    raw = root.joinpath(*row["article"].split("/")).read_bytes()
    assert sha(raw) == row["rawSha256"]
    assert sha(raw.replace(b"\r\n", b"\n")) == manifest["files"][row["article"]]
json_document("preview-bindings", preview)
capture = load("b204-six-author-v2-render/results.json")
edges = load("b204-six-author-v2-table-edges/receipt.json")
assert capture["contentVersion"] == edges["contentVersion"] == version
assert len(capture["captures"]) == len(edges["captures"]) == 36
for row in capture["captures"]:
    assert sha((files / "b204-six-author-v2-render" / row["screenshot"]).read_bytes()) == row["screenshotSha256"]
for row in edges["captures"]:
    assert sha((files / "b204-six-author-v2-table-edges" / row["screenshot"]).read_bytes()) == row["sha256"]
composites = {
    p.name: sha(p.read_bytes()) for p in (files / "b204-six-author-v2-table-edges").glob("table-*.png")
}
assert len(composites) == 12
json_document("render-captures", capture)
json_document("render-table-edges", edges)
json_document("render-locations", {
    "snapshot": snapshot, "contentVersion": version,
    "fullImages": str(files / "b204-six-author-v2-render"),
    "tableImagesAndUnscaledComposites": str(files / "b204-six-author-v2-table-edges"),
    "compositeSha256": composites,
    "counts": {"articles": 18, "fullImages": 36, "tablePositionImages": 36, "composites": 12},
    "limits": "Actual GitHub-Markdown/local-CSS captures in headless Edge, not Android or physical-phone evidence. Hashes and requested image reads do not prove pixel exposure. Report actual observed scope and any image omissions.",
})
json_document("proof-bindings", {
    "snapshot": snapshot, "baseCommit": ledger["baseCommit"], "contentVersion": version,
    "inputs": bindings,
    "timing": "Retained proofs and browser captures ran on the dirty accepted-base checkout before this signed freeze. Their original observedHead/uncommitted fields remain unchanged. Current inputs are hash-bound to this commit's unchanged runtime. The manifest/archive and package checks use33545cd8. This packager rehashes inputs; it does not rerun native cases or renders.",
})
put("snapshot.txt", f"""B204 mechanical supplement: {snapshot}; contentVersion {version}.
Shared sample: b204-packet-{snapshot[:12]},12new and6retained articles,127complete dictionary families. This is raw evidence and execution provenance, not author or peer review.
The three current extracted-JVM reports record4544reading draws,25344partial+7296full kanji-meaning draws, and1408partial+864full word-meaning draws. Each reports zero failures within its literal cases. The two private guard-removal fixtures use the same compiled mechanisms and coverage counts; both exit1 as expected. These finite fixtures do not certify every possible pool or the semantics of each guard.
Reports retain their originalc253e650 source labels. A separate fresh retrieval at app maina0e338c31369d797c63383471c7d201be88c403a proves byte identity of FrontMatter,KanjiReadings,QuizBuilder andWords. Full sources, compiled replay text and hashes are supplied. Disclosed enum/resource/Room stand-ins and extraction are not the complete importer, application UI or device path.
The supplemental ports record66direct kanji pairs with198partial fixtures/39600before-and-after draws and57full-pool targets/5700draws; six new word-reading targets/600draws; ten retained fallback prompts and twelve reverse-reading checks. Ports are not asserted equivalent to every native behavior. Their first invocation omitted the required n1lib loader and failed before content checks; the same generated scripts succeeded under the supplied legacy loader.
The shared catalogs contain all2039kanji and5801word primary rows but project selected quiz-label metadata, not complete front matter or every target's actual option vector. Full applicable articles and native mechanisms must resolve candidates; availability is not linguistic inspection.
Raw gate exit codes are not uniformly zero: legacy lint returns1 with11errors/32warnings. Exact accepted-base reproduction has1error/33warnings. Both raw lists and the current public format contract are supplied, not an author disposition. Metadata's raw report preserves49signals; exit0 does not establish semantic acceptance.
The signed local archive verifies11290runtime hashes with18additions,6modifications,no removals. Four deterministic indexed packages contain11291files including manifest. Public CI, downloaded delivery and publication remain pending.
Read actual images from render-locations:36full captures and12unscaled left/middle/right table composites; separate36position images also remain available. Full index00人,01佑,02倖,03倭,04偲,05匡,06叡,07天,08射,09心,10正,11知,12倭人,13偲ぶ,14匡正,15叡知,16天佑,17射倖心. Desktop1280x900 andmobile390x844. These are browser evidence only; geometry and hashes are not visual inspection. No author image verdict is supplied.
Initial reviews are blind. No author scorecards, semantic adjudication or peer findings are included. Keep tool calls serial and finish truncated ranges. Use normal permissions and stop on denial; report image omissions rather than inferring visual exposure.
""")
inventory = {p.name: {"sha256": sha(p.read_bytes()), "bytes": p.stat().st_size,
                       "lines": len(p.read_text("utf-8").splitlines())}
             for p in sorted(packet.iterdir())}
(packet / "inventory.json").write_text(json.dumps(inventory, ensure_ascii=False, indent=2) + "\n",
                                      "utf-8", newline="\n")
print(json.dumps({"snapshot": snapshot, "packet": str(packet), "files": len(inventory),
                  "nativeRuns": len(run_index), "runtimeHashes": 11290}))
