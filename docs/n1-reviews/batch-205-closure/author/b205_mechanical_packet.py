"""Freeze raw B205 checks, mechanisms and render locations without author verdicts."""
from pathlib import Path

F = Path(__file__).parent
setup = (F / "b191_packet.py").read_text("utf-8").split('new = [f"kanji/', 1)[0]
setup = setup.replace("b191", "b205").replace("B191", "B205")
setup = setup.replace("batch-191", "batch-205").replace('"191"', '"205"')
setup = setup.replace('"b205-packet-"', '"b205-mechanical-"')
exec(compile(setup, "B205 mechanical packet setup", "exec"))
assert snapshot == "1319c8e35ea327d6c9742c0a6ca7d9d3b1a875b1"
version = manifest["contentVersion"]
assert version == "e43c81ed1ef15980"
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
    supplied_text("gate-" + name, f"b205-gates-review-freeze-v1/{name}.txt")
gate_codes = load("b205-gates-review-freeze-v1/results.json")
assert gate_codes["lint"] == 1 and all(v == 0 for k, v in gate_codes.items() if k != "lint")
json_document("gate-exit-codes", gate_codes)
supplied_text("canonical-validate", "b205-freeze-validate.txt")
supplied_text("manifest-build", "b205-freeze-manifest.txt")
supplied_text("unittest", "b205-author-final-gates-v1/unittest.txt")
for name in ("b205-review-freeze-v1-reverse-kanji.json",
             "b205-review-freeze-v1-word-reading-proof.json"):
    json_document(Path(name).stem, load(name))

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
    ("b205-native-reading/author-v3", "b205-native-reading/author-v3/compiler", "kanji-reading"),
    ("b205-native-meaning/author-v3", "b205-native-meaning/compiler", "kanji-meaning"),
    ("b205-native-words-v2/meaning-guarded-v2", "b205-native-words-v2/compiler", "word-meaning"),
    ("b205-native-words-v2/reading-guarded-v2", "b205-native-words-v2/compiler", "word-reading"),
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
json_document("native-run-index", run_index)
for name in ("b205-word-cases-v2.json", "b205-kanji-cases.json"):
    original = load(name)
    json_document(Path(name).stem, {"schemaVersion": original["schemaVersion"],
                                   "directGuards": original["directGuards"],
                                   "limits": original["limits"],
                                   "role": "Literal test pairs; independently adjudicate their semantic validity. Author reasons are withheld."})
pre = load("b205-native-words-v2/meaning-pre-guards-v2/report.json")
post = load("b205-native-words-v2/meaning-guarded-v2/report.json")
assert pre["exitCode"] == 1 and pre["contentVersion"] == "9c9e1de8e63ddc91"
for key in ("compiledSourceSha256", "compiledJarSha256", "literalCasesSha256", "sourceBindingSha256"):
    assert pre[key] == post[key]
old_hashes = pre.pop("allWordHashes")
changed = sorted(n for n, digest in old_hashes.items() if post["allWordHashes"][n] != digest)
assert changed == sorted(f"words/{w}.md" for w in ("叶える", "叶う", "快哉", "嘉納"))
pre["wordHashCount"] = len(old_hashes)
pre["wordHashesChangedByFinalSnapshot"] = changed
json_document("pre-guard-negative-run", pre)
for leaf, key in (("stdout.tsv", "stdoutSha256"), ("stderr.txt", "stderrSha256")):
    rel = "b205-native-words-v2/meaning-pre-guards-v2/" + leaf
    assert sha(location(rel).read_bytes()) == pre[key]
    supplied_text("pre-guard-" + Path(leaf).stem, rel)
for name in ("b205_checks.py", "b171_legacy_check.py",
             "b205-review-freeze-v1-gates-effective.py",
             "b205-review-freeze-v1-reverse-effective.py", "b171_reverse_kanji.py",
             "b205-review-freeze-v1-word-reading-effective.py",
             "b205_native_reading.py", "b205_native_meaning.py",
             "b205_native_words.py", "b205_native_words.kt"):
    supplied_text(Path(name).stem + "-code", name)
for name in ("reading_options.py", "reading_exposure.py"):
    document(name[:-3] + "-code", text("docs/n1-handoffs/2026-11-25/code/lean/" + name))
supplied_text("label-discovery", "b205-author-meaning-tier-compact-v2.txt")
json_document("label-discovery-boundary", {
    "sourceContentVersion": "9c9e1de8e63ddc91", "currentContentVersion": version,
    "labelCount": 1103,
    "scope": "Deduplicated prior full-corpus fallback-tier labels for seven word targets. Labels and titles are unchanged; four new word exclusion lists were subsequently expanded. This prior projection is not asserted to be each current pool's option vector, all partial pools, a full-corpus linguistic review or a semantic verdict.",
})
manifest_record = load("b205-manifest-" + snapshot[:12] + ".json")
assert manifest_record["verifiedRuntimeHashes"] == 11309
assert (manifest_record["addedRuntimePaths"], manifest_record["modifiedRuntimePaths"],
        manifest_record["removedRuntimePaths"]) == (19, 4, 0)
json_document("manifest", manifest_record)
package_text = location("b205-review-freeze-packages.txt").read_text("utf-8-sig")
assert snapshot in package_text and "total 11310 files" in package_text
supplied_text("package-check", "b205-review-freeze-packages.txt")
preview = load("b205-author-v3-preview/inventory.json")
assert preview["contentVersion"] == version and len(preview["articles"]) == 17
for row in preview["articles"]:
    raw = root.joinpath(*row["article"].split("/")).read_bytes()
    assert sha(raw) == row["rawSha256"]
    assert sha(raw.replace(b"\r\n", b"\n")) == manifest["files"][row["article"]]
json_document("preview-bindings", preview)
capture = load("b205-author-v3-render/results.json")
edges = load("b205-author-v3-table-edges/results.json")
details = load("b205-author-v3-render-detail/inventory.json")
assert len(capture["captures"]) == 34 and len(edges["captures"]) == 10 and len(details) == 5
for row in capture["captures"]:
    assert sha(location("b205-author-v3-render/" + row["screenshot"]).read_bytes()) == row["screenshotSha256"]
for row in edges["captures"]:
    assert sha(location("b205-author-v3-table-edges/" + row["image"]).read_bytes()) == row["sha256"]
for row in details:
    assert sha(location("b205-author-v3-render-detail/" + row["image"]).read_bytes()) == row["sha256"]
json_document("render-captures", capture)
json_document("render-table-edges", edges)
json_document("render-details", details)
json_document("render-locations", {
    "snapshot": snapshot, "contentVersion": version,
    "fullImages": str(files / "b205-author-v3-render"),
    "mobileRightEdgeImages": str(files / "b205-author-v3-table-edges"),
    "longPageUnscaledCrops": str(files / "b205-author-v3-render-detail"),
    "counts": {"articles": 17, "fullImages": 34, "rightEdgeImages": 10, "detailCrops": 5},
    "index": ["叶", "哉", "啄", "喬", "嘉", "圭", "快", "木", "納", "角",
              "叶う", "叶える", "啄木", "喬木", "嘉納", "圭角", "快哉"],
    "limits": "Actual GitHub-Markdown/local-CSS captures in headless Edge, not Android or physical-phone evidence. Geometry, hashes and requested reads do not prove pixel exposure. Report actual observed scope and omissions; do not infer missing images or work around a denial."
})
json_document("proof-bindings", {
    "snapshot": snapshot, "baseCommit": ledger["baseCommit"], "contentVersion": version,
    "inputs": bindings,
    "timing": "Native witnesses, unit suite and captures ran on the dirty accepted-base checkout; their original head/uncommitted labels remain intact. The current commit's unchanged runtime is hash-bound to them. Legacy gates, local archive and package checks use the signed candidate. This packager rehashes inputs, not reruns native cases or renders.",
})
put("snapshot.txt", f"""B205 raw mechanical supplement: {snapshot}; contentVersion {version}.
Shared sample: b205-packet-{snapshot[:12]}, 13 new and four retained articles, 130 complete dictionary families and 125 comparison articles. This is evidence, not author or peer acceptance.
The four native JVM reports record 4,928 kanji-reading draws, 11,136 partial plus 4,480 full kanji-meaning draws, 28,416 counterfactual and 28,416 guarded partial word-meaning draws plus 9,984 full draws, and 1,792 word-reading draws. Their literal cases return zero current failures. The same 37-pair word harness on the older 28-pair metadata exits 1 with 7,178 occurrences; it is not a semantic oracle.
Full pinned FrontMatter, KanjiReadings, QuizBuilder and Words sources and compiled replay text are supplied. App revision fb79ecd86659cbb8f6e458aee1acbe6e85cc4f20 was retrieved 2026-12-06. Only Words differs from the earlier four-source binding, adding a default-empty typingAlternatives field; the actual current 11-field WordCard is used. Python YAML-to-binary serialization is not the native importer/entity/database; two existing typing_alternatives lists are passed, while 15 typing_hint records are not consumed. Enum, exception and other disclosed compile stand-ins are not Android UI, scheduling, gating, fonts or a device.
The meaning counterfactual removes only the seven new words' direct exclusions from the current corpus; it is not a prior published corpus. The reading inventory includes separately qualified conservative alternatives rather than changing frozen metadata. Kana-only カメラ/ホテル controls are filtered from reading-provider pools by hasReadingToLearn; an available two- or three-option draw is not mislabeled undrawable for lacking four.
All nine retained gates are included with raw exit codes. Legacy lint exits 1 with 6 errors/15 warnings; quiz_safety exits 0 with 22 warnings; meta_scan exits 0 with 17 whole-run and 8 substring signals. Canonical validation and the 510-test unit suite pass. These facts do not dispose of a linguistic or format concern by themselves.
The signed local archive verifies 11,309 runtime hashes, 19 additions, four modifications, no removals. Four deterministic indexed packages contain 11,310 files including manifest. These are local committed checks; public CI, immutable downloaded delivery and publication remain pending.
Read actual images via render-locations: 34 full screenshots, ten right-edge mobile table captures and five exact unscaled crops for the long 納/角 pages. Desktop 1280x900 and mobile 390x844. These are browser-only evidence; no author visual verdict or document score is supplied. Inspect what your facet requires, disclose omitted or inaccessible images and do not claim pixel coverage from metadata.
Initial reviews are blind. No author guard adjudication, scorecards, earlier formatting alternatives or peer findings are included. Keep tool calls strictly serial and finish truncated ranges. Use normal permissions and stop on denial.
""")
inventory = {p.name: {"sha256": sha(p.read_bytes()), "bytes": p.stat().st_size,
                       "lines": len(p.read_text("utf-8").splitlines())}
             for p in sorted(packet.iterdir())}
(packet / "inventory.json").write_text(json.dumps(inventory, ensure_ascii=False, indent=2) + "\n",
                                      "utf-8", newline="\n")
print(json.dumps({"snapshot": snapshot, "packet": str(packet), "files": len(inventory),
                  "nativeRuns": len(run_index), "runtimeHashes": 11309}))
