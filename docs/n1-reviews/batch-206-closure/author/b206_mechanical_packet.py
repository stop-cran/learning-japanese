"""Freeze B206 raw checks and mechanisms, without author review conclusions."""
from pathlib import Path

F = Path(__file__).parent
setup = (F / "b191_packet.py").read_text("utf-8").split('new = [f"kanji/', 1)[0]
setup = setup.replace("b191", "b206").replace("B191", "B206")
setup = setup.replace("batch-191", "batch-206").replace('"191"', '"206"')
setup = setup.replace('"b206-packet-"', '"b206-mechanical-"')
exec(compile(setup, "B206 mechanical packet setup", "exec"))
assert snapshot == "27f0c05ca057d1db4e4dd7b48db6dc40bda6da3e"
version = manifest["contentVersion"]
assert version == "f908699273b0b8a7"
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
    supplied_text("gate-" + name, f"b206-gates-author-final-v1/{name}.txt")
gate_codes = load("b206-gates-author-final-v1/results.json")
assert {k for k, v in gate_codes.items() if v != 0} == {"reading_options", "lint"}
json_document("gate-exit-codes", gate_codes)
for name in ("validate", "manifest", "audit"):
    supplied_text("freeze-" + name, f"b206-freeze-gates-v1/{name}.txt")
json_document("reverse-kanji", load("b206-author-final-v1-reverse-kanji.json"))

native_binding = load("b205-native-source-preselection-v1/receipt.json")
assert native_binding["observedMain"] == "fb79ecd86659cbb8f6e458aee1acbe6e85cc4f20"
for name, row in native_binding["bindings"].items():
    raw = location("b205-native-source-preselection-v1/" + name).read_bytes()
    assert sha(raw) == row["sha256"]
    document("android-" + Path(name).stem, raw.decode("utf-8"))
json_document("native-source-binding", native_binding)
old = "issue73-supported-integrity-1a6dd734e8ab/native-source"
json_document("native-extraction-provenance", load(old + "/provenance.json"))
supplied_text("android-license", old + "/android/LICENSE")

run_index = []
for relative, compiler, prefix in (
    ("b206-native-installed-reading-v2", "b206-native-preselection-reading-v1/compiler", "kanji-reading"),
    ("b206-native-meaning/author-final-v1", "b206-native-meaning/compiler", "kanji-meaning"),
    ("b206-native-words/meaning-author-final-v1", "b206-native-words/compiler", "word-meaning"),
    ("b206-native-words/reading-author-final-v1", "b206-native-words/compiler", "word-reading"),
):
    value = load(relative + "/report.json")
    for key, category in (("allKanjiHashes", "kanji"), ("allWordHashes", "words")):
        hashes = value.pop(key, {})
        if hashes:
            assert hashes == {n: h for n, h in manifest["files"].items()
                              if n.startswith(category + "/") and n.endswith(".md")}
        value[category + "HashCount"] = len(hashes)
    assert value["contentVersion"] == version and value["exitCode"] == 0
    assert value["manifestSha256"] == sha(blob("manifest.json"))
    for leaf, key in (("stdout.tsv", "stdoutSha256"), ("stderr.txt", "stderrSha256")):
        assert sha(location(relative + "/" + leaf).read_bytes()) == value[key]
        supplied_text("native-" + prefix + "-" + Path(leaf).stem, relative + "/" + leaf)
    binary = "words.bin" if prefix.startswith("word-") else "kanji.bin"
    assert sha(location(relative + "/" + binary).read_bytes()) == value["inputSha256"]
    assert sha(location(compiler + "/Replay.kt").read_bytes()) == value["compiledSourceSha256"]
    assert sha(location(compiler + "/harness.jar").read_bytes()) == value["compiledJarSha256"]
    if prefix != "word-reading":
        supplied_text("native-" + prefix + "-harness", compiler + "/Replay.kt")
    value["rawReportPath"] = str(location(relative + "/report.json"))
    value["rawReportSha256"] = bindings[relative + "/report.json"]
    value["lastStdoutLine"] = location(relative + "/stdout.tsv").read_text("utf-8").splitlines()[-1]
    json_document("native-" + prefix, value)
    run_index.append({k: value[k] for k in ("contentVersion", "exitCode", "lastStdoutLine",
                                           "rawReportPath", "rawReportSha256")})
    if prefix == "kanji-reading":
        assert value["control"]["exitCode"] == 1
        for leaf, key in (("control-stdout.tsv", "stdoutSha256"), ("control-stderr.txt", "stderrSha256")):
            assert sha(location(relative + "/" + leaf).read_bytes()) == value["control"][key]
            supplied_text("native-" + prefix + "-" + Path(leaf).stem, relative + "/" + leaf)
json_document("native-run-index", run_index)
for name in ("b206-word-cases.json", "b206-kanji-cases.json"):
    original = load(name)
    json_document(Path(name).stem, {"batch": original["batch"],
                                   "directGuards": original["directGuards"],
                                   "uniquePairCount": original["uniquePairCount"],
                                   "scope": original["scope"],
                                   "role": "Literal test pairs; independently adjudicate their semantic validity. Author reasons and verdicts are withheld."})

for relative, prefix, source_names in (
    ("b206-carried-reverse-word-v2", "carried-reverse-word",
     ("n1_b206_reverse_words.py", "N1B206ReverseWords.kt", "n1_b206_word_check.py")),
    ("b206-carried-ureshii-v1", "carried-ureshii",
     ("n1_b206_ureshii_guard.py", "N1UreshiiReachability.kt", "n1_b206_word_check.py",
      "archived-reading_options.py", "native-KanjiReadings.kt", "reading_options.txt")),
):
    binding = load(relative + "/binding.json")
    assert binding["currentContentVersion"] == version
    assert binding["currentManifestSha256"] == sha(blob("manifest.json"))
    for key in ("allConsumedRuntimeHashes", "allConsumedKanjiHashes"):
        if key in binding:
            hashes = binding.pop(key)
            assert all(manifest["files"][name] == digest for name, digest in hashes.items())
            binding[key + "Count"] = len(hashes)
    original = load(relative + "/original-receipt.json")
    assert bindings[relative + "/original-receipt.json"] == binding["originalReceiptSha256"]
    projection = location(relative + "/input-projection.tsv").read_bytes()
    assert sha(projection) == binding["projectionSha256"] == original["inputProjectionSha256"]
    binding["rawBindingPath"] = str(location(relative + "/binding.json"))
    binding["rawBindingSha256"] = bindings[relative + "/binding.json"]
    json_document(prefix + "-binding", binding)
    json_document(prefix + "-receipt", original)
    json_document(prefix + "-projection-location", {
        "path": str(location(relative + "/input-projection.tsv")),
        "sha256": sha(projection), "bytes": len(projection),
        "limits": "Original coordinator input projection, freshly rebound field by field to the current installed files. This packet does not rerun those two executions or turn their reading witnesses into meaning claims.",
    })
    for name in source_names:
        supplied_text(prefix + "-" + Path(name).stem, relative + "/" + name)

for name in ("b206_checks.py", "b171_legacy_check.py",
             "b206-author-final-v1-gates-effective.py",
             "b206-author-final-v1-reverse-effective.py", "b171_reverse_kanji.py",
             "b206_final_replay.py", "b206_installed_kanji_reading.py",
             "b206_native_meaning.py", "b206-native-meaning-effective.py",
             "b206_native_words.py", "b206_native_words.kt",
             "b206_bind_reverse_words.py", "b206_bind_ureshii_proof.py"):
    supplied_text(Path(name).stem + "-code", name)
for name in ("reading_options.py", "reading_exposure.py"):
    document(name[:-3] + "-code", text("docs/n1-handoffs/2026-11-25/code/lean/" + name))

manifest_record = load("b206-manifest-" + snapshot[:12] + ".json")
assert manifest_record["verifiedRuntimeHashes"] == 11323
assert (manifest_record["addedRuntimePaths"], manifest_record["modifiedRuntimePaths"],
        manifest_record["removedRuntimePaths"]) == (14, 3, 0)
json_document("manifest", manifest_record)
package_text = location("b206-review-freeze-packages.txt").read_text("utf-8-sig")
assert snapshot in package_text and "total 11324 files" in package_text
supplied_text("package-check", "b206-review-freeze-packages.txt")
preview = load("b206-author-v3-preview/inventory.json")
assert preview["contentVersion"] == version and len(preview["articles"]) == 12
for row in preview["articles"]:
    raw = root.joinpath(*row["article"].split("/")).read_bytes()
    assert sha(raw) == row["rawSha256"]
    assert sha(raw.replace(b"\r\n", b"\n")) == manifest["files"][row["article"]]
json_document("preview-bindings", preview)
capture = load("b206-author-v3-render/results.json")
assert len(capture["captures"]) == 24
edges = []
for row in capture["captures"]:
    assert sha(location("b206-author-v3-render/" + row["screenshot"]).read_bytes()) == row["screenshotSha256"]
    for table in row["facts"]["tables"]:
        if "rightEdgeCapture" in table:
            assert sha(location("b206-author-v3-render/" + table["rightEdgeCapture"]).read_bytes()) == table["rightEdgeSha256"]
            edges.append({"article": row["article"], "image": table["rightEdgeCapture"],
                          "sha256": table["rightEdgeSha256"]})
assert len(edges) == 7
json_document("render-captures", capture)
json_document("render-locations", {
    "snapshot": snapshot, "contentVersion": version,
    "fullImagesAndTableEdges": str(files / "b206-author-v3-render"),
    "counts": {"articles": 12, "fullImages": 24, "rightEdgeImages": 7},
    "index": ["kanji/壮.md", "kanji/奎.md", "kanji/嬉.md", "kanji/孟.md",
              "kanji/宏.md", "kanji/宥.md", "kanji/春.md", "words/うれしい.md",
              "words/奎.md", "words/孟春.md", "words/宏壮.md", "words/宥める.md"],
    "rightEdges": edges,
    "limits": "Actual GitHub-Markdown/local-CSS captures in headless Edge, not Android or physical-phone evidence. Geometry, hashes and requested reads do not prove pixel exposure. Report actual observed scope and omissions; do not infer missing images or work around a denial."
})
json_document("proof-bindings", {
    "snapshot": snapshot, "baseCommit": ledger["baseCommit"], "contentVersion": version,
    "inputs": bindings,
    "timing": "Four native replays, raw gates and browser captures used the final dirty accepted-base checkout; their original head/uncommitted labels remain intact. The current commit's unchanged runtime is hash-bound to them. Local archive/package checks use the signed candidate. Two coordinator executions are carried with exact final consumed-field bindings. This packager rehashes inputs, not reruns cases or renders.",
})
put("snapshot.txt", f"""B206 raw mechanical supplement: {snapshot}; contentVersion {version}.
Shared sample: b206-packet-{snapshot[:12]}, nine new and three retained articles, 89 complete dictionary families and 121 comparison articles. This is evidence, not author or peer acceptance.
The four fresh native JVM replays record 6,016 kanji-reading draws, 21,504 partial plus 7,552 full kanji-meaning draws, 16,896 counterfactual and 16,896 guarded partial word-meaning draws plus 6,656 full draws, and 1,024 word-reading draws. Their literal cases return zero candidate failures. Kanji-reading's unsafe control exposes 1,023/6,016; word-reading's isolated synthetic 孟子 control exposes the attested もうじ in 64/64. Neither control is installed or credited as teaching.
Full pinned FrontMatter, KanjiReadings, QuizBuilder and Words sources and compiled replay text are supplied. App revision fb79ecd86659cbb8f6e458aee1acbe6e85cc4f20 is the recorded source. The word replay uses the current eleven-field WordCard and real typingAlternatives values. Python YAML-to-binary serialization is not the native importer/entity/database; original typing_hint fields are not consumed and no Type-grading result is claimed. Disclosed compile stand-ins and finite source-bound JVM witnesses are not Android UI, scheduling, gating, fonts or a physical device.
Meaning cases are literal expectations, not a linguistic oracle. They use 56 kanji pairs and 22 word pairs, direct symmetric/non-transitive exclusions and disclosed partial-pool constructions. The meaning counterfactual removes only the four new words' direct exclusions from the current corpus; it is not an earlier published corpus. The four selected words have primary-only protected sets in this fixture, not proof that no unrecorded readings exist. The undersized camera/hotel reading diagnostic permits two or three options rather than calling fewer than four undrawable.
Two separate coordinator proofs are carried with fresh complete consumed-field bindings: reverse-word reading effects (7,862 projected rows) and 嬉's preferred-slot behavior (2,050 rows). Their original receipts, code, projected-input locations and actual results are supplied. The binding operations are not new selector executions. The first is not a meaning-mode result; the second includes omission sensitivity controls and must be compared with the archived reading_options mechanism, not treated as an unexplained override.
All nine raw retained gates are included with exact exit codes. reading_options exits 1 with one reported problem; legacy lint exits 1 with nine errors/five warnings. quiz_safety and meta_scan return zero with warnings/signals; the latter records 12 whole-run and three substring signals. Canonical freeze validation reports zero errors and the canonical audit passes. No full unit suite was run for this content-only change. These observations do not dispose of a linguistic or format concern by themselves.
The signed local archive verifies 11,323 runtime hashes, 14 additions, three modifications and no removals. Four deterministic indexed packages contain 11,324 files including manifest. These are local committed checks; public CI, downloaded delivery and publication remain pending.
Read actual images via render-locations: 24 full screenshots and seven right-edge mobile table captures. Desktop 1280x900 and mobile 390x844. These are final-version browser-only captures, with no supplied author visual verdict or document score. Inspect what your facet requires, disclose omitted or inaccessible images and do not claim pixel coverage from metadata.
Initial reviews are blind. No author guard adjudication, scorecards, earlier formatting alternatives or peer findings are included. Keep tool calls strictly serial and finish truncated ranges. Use normal permissions and stop on denial.
""")
inventory = {p.name: {"sha256": sha(p.read_bytes()), "bytes": p.stat().st_size,
                       "lines": len(p.read_text("utf-8").splitlines())}
             for p in sorted(packet.iterdir())}
(packet / "inventory.json").write_text(json.dumps(inventory, ensure_ascii=False, indent=2) + "\n",
                                      "utf-8", newline="\n")
print(json.dumps({"snapshot": snapshot, "packet": str(packet), "files": len(inventory),
                  "nativeRuns": len(run_index), "runtimeHashes": 11323}))
