"""Freeze raw B209 checks and mechanisms without writer or peer review verdicts."""
from pathlib import Path
import ast

F = Path(__file__).parent
setup = (F / "b191_packet.py").read_text("utf-8").split('new = [f"kanji/', 1)[0]
setup = setup.replace("b191", "b209").replace("B191", "B209")
setup = setup.replace("batch-191", "batch-209").replace('"191"', '"209"')
setup = setup.replace('"b209-packet-"', '"b209-mechanical-"')
exec(compile(setup, "B209 packet setup", "exec"))
assert snapshot == "b844f9b66ce9a01855f5dd07a466ca3d22f22e1e"
version = manifest["contentVersion"]
assert version == "a2108c4cfdb10a72"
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
    supplied_text("gate-" + name, f"b209-gates-author-v3/{name}.txt")
codes = load("b209-gates-author-v3/results.json")
assert {k for k, v in codes.items() if v} == {"quiz_safety", "lint"}
json_document("gate-exit-codes", codes)
for name in ("archive", "audit", "budget", "packages"):
    supplied_text("freeze-" + name, f"b209-freeze-gates-v1/{name}.txt")
json_document("freeze", load("b209-review-freeze.json"))
for name in ("validate", "manifest"):
    supplied_text(name, f"b209-author-checks-v3/{name}.txt")
json_document("canonical-and-readability", load("b209-author-checks-v3/results.json"))
supplied_text("tools-tests", "b209-final-tools-tests-v3.txt")
json_document("reverse-kanji-port", load("b209-author-v3-bound-reverse-kanji.json"))
screen = load("b209-five-v3-reverse-word-screen.json")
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
    ("kanji", "reading", "b209-native-kanji-v3", "B209.kt", "harnessSha256"),
    ("kanji", "meaning", "b209-native-kanji-v3", "B209.kt", "harnessSha256"),
    ("words", "reading", "b209-native-words-v3", "Replay.kt", "compiledSourceSha256"),
    ("words", "meaning", "b209-native-words-v3", "Replay.kt", "compiledSourceSha256"),
):
    relative, prefix = folder + "/" + mode + "-five", category + "-" + mode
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
    assert sha(location(folder + "/compiler/" + source_name).read_bytes()) == value[source_key]
    assert sha(location(folder + "/compiler/harness.jar").read_bytes()) == value["compiledJarSha256"]
    if mode == "reading":
        supplied_text("native-" + category + "-harness", folder + "/compiler/" + source_name)
    value["rawReportPath"] = str(location(relative + "/report.json"))
    value["rawReportSha256"] = bindings[relative + "/report.json"]
    json_document("native-" + prefix, value)
    run_index.append({k: value[k] for k in ("mode", "contentVersion", "exitCode", "resultLines",
                                         "rawReportPath", "rawReportSha256")})
json_document("native-run-index", run_index)
cases = load("b209-word-cases-v3.json")
json_document("literal-word-cases", {"directGuards": cases["directGuards"], "uniquePairCount": 33})

type_folder = "b209-native-type-five-v3"
type_report = load(type_folder + "/report.json")
assert type_report["contentVersion"] == version and type_report["manifestSha256"] == sha(blob("manifest.json"))
assert type_report["parsedWordsPerStage"] == 5829 and type_report["casesPerStage"] == 31
assert sha(location(type_folder + "/N1ReviewedSpellingType.kt").read_bytes()) == type_report["harnessSha256"]
assert sha(location(type_folder + "/harness.jar").read_bytes()) == type_report["compiledJarSha256"]
json_document("native-type-report", type_report)
stage_hashes = {}
for stage in ("without-target-declarations", "installed"):
    relative = type_folder + "/" + stage
    value = load(relative + ".json")
    hashes = value.pop("allInputHashes")
    assert len(hashes) == 5829 and value["exitCode"] == 0
    stage_hashes[stage] = hashes
    if stage == "installed":
        assert hashes == {n: h for n, h in manifest["files"].items()
                          if n.startswith("words/") and n.endswith(".md")}
    assert sha(location(relative + "-input.tsv").read_bytes()) == value["inputSha256"]
    value["inputArticleHashCount"] = len(hashes)
    for leaf, key in (("stdout.tsv", "stdoutSha256"), ("stderr.txt", "stderrSha256")):
        assert sha(location(relative + "-" + leaf).read_bytes()) == value[key]
        supplied_text("native-type-" + stage + "-" + Path(leaf).stem, relative + "-" + leaf)
    json_document("native-type-" + stage, value)
assert {n for n in stage_hashes["installed"]
        if stage_hashes["installed"][n] != stage_hashes["without-target-declarations"][n]} == {
            f"words/{word}.md" for word in type_report["targetMetadata"]}
supplied_text("native-type-harness", type_folder + "/N1ReviewedSpellingType.kt")

historical = load("b209-native-words/meaning-draft-v1/report.json")
historical.pop("allWordHashes")
assert historical["exitCode"] != 0
json_document("historical-six-member-meaning-report", historical)
supplied_text("historical-six-member-meaning-stdout", "b209-native-words/meaning-draft-v1/stdout.tsv")
supplied_text("historical-six-member-meaning-stderr", "b209-native-words/meaning-draft-v1/stderr.txt")
tei = load("b209-reverse-tei-native-v1/report.json")
json_document("historical-six-member-reverse-tei-report", tei)
for leaf, key in (("stdout.tsv", "stdoutSha256"), ("stderr.txt", "stderrSha256")):
    assert sha(location("b209-reverse-tei-native-v1/" + leaf).read_bytes()) == tei[key]
    supplied_text("historical-six-member-reverse-tei-" + Path(leaf).stem,
                  "b209-reverse-tei-native-v1/" + leaf)
deferral = load("b209-pre-deferral/deferral.json")
entry = location("b209-pre-deferral/entry-1581930.xml").read_bytes()
assert sha(entry) == deferral["additionalCompleteFamily"]["sha256"]
document("withdrawn-donor-family-1581930", entry.decode("utf-8"))
json_document("withdrawn-donor-source-observation", {
    "entry": deferral["additionalCompleteFamily"], "source": deferral["sourceEvidence"],
    "limits": "This separate complete family was not in the92-family packet. Publisher observations are carried, not a new retrieval. No writer disposition is supplied here.",
})
supplied_text("historical-reverse-tei-harness", "b209_reverse_tei.kt")

for name in ("b209_checks.py", "b206_checks.py", "b171_legacy_check.py",
             "b209-author-v3-gates-effective.py", "b209-author-v3-bound-reverse-effective.py",
             "b171_reverse_kanji.py", "b209_native_kanji_v3.py", "b209_native_words_v3.py",
             "b209_native_words_v3.kt", "b209_native_type_v3.py", "b209_reverse_word_screen_v3.py"):
    supplied_text(Path(name).stem + "-code", name)
for name in ("reading_options.py", "reading_exposure.py", "n1_batch_tool.py", "quiz_safety.py"):
    document(name[:-3] + "-code", text("docs/n1-handoffs/2026-11-25/code/lean/" + name))
code_paths = ("tools/audit_n1_batch.py", "tools/test_audit_n1_batch.py",
              "tools/test_audit_n1_source_plan.py", "docs/n1-authoring-notes.md")
document("audit-contract-diff", git("diff", "--unified=6", ledger["baseCommit"], snapshot,
                                  "--", *code_paths).decode("utf-8"))
for name in code_paths[:3]:
    document("current-" + Path(name).stem, text(name))
validator = text("tools/validate.py")
for node in ast.parse(validator).body:
    if isinstance(node, ast.FunctionDef) and node.name in ("word_declarations", "valid_word_typing_hint"):
        document("validator-" + node.name,
                 "\n".join(validator.splitlines()[node.lineno - 1:node.end_lineno]))

staged = load("b209-staged-verification.json")
assert len(staged["bindings"]) == 33
for name, row in staged["bindings"].items():
    raw = blob(name)
    assert sha(raw) == row["sha256"] and len(raw) == row["bytes"], name
staged["freshCommitComparison"] = {"snapshot": snapshot, "matchingBlobs": 33}
json_document("staged-and-committed-blobs", staged)
manifest_record = load("b209-manifest-" + snapshot[:12] + ".json")
assert manifest_record["verifiedRuntimeHashes"] == 11372
assert (manifest_record["addedRuntimePaths"], manifest_record["modifiedRuntimePaths"],
        manifest_record["removedRuntimePaths"]) == (15, 7, 0)
json_document("manifest", manifest_record)

render = load("b209-author-render-inspection.json")
assert render["contentVersion"] == version and len(render["images"]) == 45
images = []
for image in render["images"]:
    path = location("b209-author-v2-render/" + image["image"])
    assert sha(path.read_bytes()) == image["sha256"]
    images.append({**image, "path": str(path)})
sources = {}
for row in load("b209-author-v2-preview/inventory.json")["articles"]:
    name = row["article"]
    if name in ("kanji/悌.md", "words/悌.md"):
        continue
    raw = root.joinpath(*name.split("/")).read_bytes()
    assert sha(raw) == row["rawSha256"]
    assert sha(raw.replace(b"\r\n", b"\n")) == manifest["files"][name]
    sources[name] = {"rawSha256": sha(raw), "canonicalSha256": manifest["files"][name]}
assert len(sources) == 17
json_document("render-locations", {
    "snapshot": snapshot, "currentContentVersion": version,
    "captureHeaderContentVersion": render["captureHeaderContentVersion"],
    "renderer": render["renderer"], "browser": render["browser"], "viewports": render["viewports"],
    "sources": sources, "images": images, "limits": render["limits"],
    "timing": "All current bodies are byte-identical to the v2 captures; the displayed preview header is historical. No author pixel verdict or new pixel exposure is inferred by these hash checks.",
})
json_document("proof-bindings", {
    "snapshot": snapshot, "baseCommit": ledger["baseCommit"], "contentVersion": version,
    "inputs": bindings,
    "timing": "Current native and Type witnesses ran before signing; all consumed installed hashes match the signed manifest. Fresh hash checks do not rerun them. Archive/audit/budget/packages are fresh at this signed commit. Publication and public CI remain pending.",
})
put("snapshot.txt", f"""B209 mechanical supplement: {snapshot}; contentVersion {version}.
Shared learner/source packet: b209-packet-{snapshot[:12]}. Ten new and seven retained complete articles,92 committed complete JMdict families plus21 reverse-screen families,147 complete comparison articles, and unfiltered2066-kanji/5829-word metadata catalogs are available there. Raw evidence here is not author/peer acceptance.
Four current-content JVM witnesses: Kanji Reading five prompts,48 pools,3072 draws,zero protected-reading exposures; Kanji Meaning45 direct pairs,17280 partial/5632 full draws,zero tracked failures; Word Reading five targets,20 pools,1280 draws,zero protected-reading exposures; Word Meaning33 direct pairs,32 pools,25344 counterfactual/25344 guarded partial draws and8192 full draws,zero final tracked failures. Read the code for definitions and bounds, including sparse pools with fewer choices.
Real core/extracted Android revision: fb79ecd86659cbb8f6e458aee1acbe6e85cc4f20. Kanji and Type use the real core. Word selectors use exact native fragments, all eleven WordCard fields and a disclosed six-value WordDirection stand-in. Actual Type parses5829 words and31 selected inputs in two stages; six targets' declarations are removed in the control. There are24 changed result rows, including hint changes; do not equate this with24 grading changes. Four prior controls are included.
The historical six-member Word Meaning run exposed the 忠恕/惇厚 pair; raw output is preserved separately. Current sources, titles, exclusions, hints and Type alternatives are supplied for independent judgment. Native grade acceptance is not proof of unrestricted lexical substitutability; valid but unrecognized spellings/readings are not thereby invalid Japanese.
The separate withdrawn 悌 donor trial uses retained 弟 and controlled three/four-card pools. Full-corpus samples showed0/64 exposures; the partial pool showed64/64 with the donor,0/64 without/after removal, and64/64 despite reciprocal meaning exclusions. Its full additional family1581930 and carried publisher observation are separate from the main92 families. These are selector inputs, not proof of current UI/scheduler reachability or an app fix.
Current reverse kanji port: ten fallback prompts,28 reading checks,zero new non-name collisions; three newly drawable イ cases are KANJIDIC2 name-only for 壱/炊/肥 in Starter-plus-target-plus-惟 pools. Current full-pin reverse word source join:219335 families,five new donor keys,5824 retained identities,26 matched families,zero potential targets. A source join is not native reverse execution.
Legacy quiz_safety retains exit1 with1 error/24 warnings; lint retains exit1 with10 errors/15 warnings. The other seven diagnostics exit0. Original outputs and checker code are supplied without relabeling. Canonical validation reports0 errors; the520-test tools suite passed. The tightly scoped audit change and its tests/contract diff are included for the consistency facet.
Fresh signed-commit archive checks verify11372 runtime hashes,15 additions,seven changes,no removals. Four indexed packages contain11373 files including manifest. All33 staged blobs match the commit; three inherited CRLF blobs are preserved and the explicit cr-at-eol whitespace mode is recorded. Inherited U+2EAF in 総 is not cleared for Android by a Windows preview.
Rendering:34 full images and11 mobile table-right-edge captures for17 active bodies. All images carry the earlier six-member preview header e9f820e791a54c52; all displayed article bodies are hash-bound to the signed candidate. They are GFM/local CSS in headless Edge, not Android/physical-phone/font acceptance. Inspect appropriate images and report actual pixel coverage; hashes and requests are not visual inspection.
No writer rubric, prior facet report or adjudication is supplied. Review the assigned facet and scoped coverage separately. Tools remain strictly serial, one direct call per response; complete truncated reads and stop on denial. No edits, publication, nested agents or persistent processes.
""")
inventory = {p.name: {"sha256": sha(p.read_bytes()), "bytes": p.stat().st_size,
                       "lines": len(p.read_text("utf-8").splitlines())}
             for p in sorted(packet.iterdir())}
(packet / "inventory.json").write_text(json.dumps(inventory, ensure_ascii=False, indent=2) + "\n",
                                      "utf-8", newline="\n")
print(json.dumps({"snapshot": snapshot, "packet": str(packet), "files": len(inventory),
                  "nativeWitnesses": len(run_index), "typeCases": 31,
                  "runtimeHashes": 11372, "renderImages": len(images)}))
