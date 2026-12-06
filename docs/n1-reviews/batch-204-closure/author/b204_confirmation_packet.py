"""Bind the revised sample and the evidence needed by its original reviewers."""
from pathlib import Path

F = Path(__file__).parent
setup = (F / "b191_packet.py").read_text("utf-8").split('new = [f"kanji/', 1)[0]
setup = setup.replace("b191", "b204").replace("B191", "B204")
setup = setup.replace("batch-191", "batch-204").replace('"191"', '"204"')
setup = setup.replace('"b204-packet-"', '"b204-confirmation-stage-"')
exec(compile(setup, "B204 confirmation setup", "exec"))
assert snapshot == "0633ae36089d0a86b6a6ca195966d195c9daff58"
initial = "33545cd8713e21c077d80b8c9db8cc82700bb4ff"
version = manifest["contentVersion"]
assert version == "53ee7b2312be6034"
common = files / ("b204-packet-" + snapshot[:12])
destination = files / ("b204-confirmation-" + snapshot[:12])
assert not destination.exists()
bindings = {}


def retained(name):
    raw = files.joinpath(*name.split("/")).read_bytes()
    bindings[name] = sha(raw)
    return raw


def json_file(prefix, name):
    value = json.loads(retained(name))
    json_document(prefix, value)
    return value


def text_file(prefix, name):
    document(prefix, retained(name).decode("utf-8-sig"))


new = [f"kanji/{c}.md" for c in ledger["membership"]]
new += sorted({r["article"] for r in ledger["supportMappings"] if r["newArticle"]})
reused = sorted({r["article"] for r in ledger["changedReusedPassages"]})
assert len(new) == 12 and len(reused) == 6
document("review-diff", git("diff", "--unified=5", initial, snapshot,
                            "--", *new, "manifest.json").decode("utf-8"))
document("ledger-diff", git("diff", "--unified=3", initial, snapshot, "--",
                            "docs/n1-sources/batch-204-progress.json").decode("utf-8"))
for name in reused:
    assert git("show", initial + ":" + name) == blob(name), name
prose_refs = set()
for name in new:
    body = text(name).split("---", 2)[2]
    for target in re.findall(r"\]\(([^)#]+\.md)(?:#[^)]*)?\)", body):
        if target.startswith(("https:", "http:")):
            continue
        path = (root / Path(name).parent / target).resolve()
        if path.parent.name in ("kanji", "words"):
            prose_refs.add(path.relative_to(root).as_posix())
prose_refs -= set(new + reused)
documents("prose-comparison", ["FILE " + name + "\n" + text(name)
                              for name in sorted(prose_refs)])
json_document("prose-comparison-index", {
    "articles": sorted(prose_refs),
    "scope": "Complete existing articles linked in the12 new learner bodies. New and retained shared-sample files are not duplicated here. This is a navigation aid, not linguistic acceptance of their whole historical content.",
})
documents("existing-help-constituents", ["FILE " + name + "\n" + text(name)
                                       for name in ("kanji/助.md", "kanji/救.md")])
for name in ("kanji/助.md", "kanji/救.md"):
    assert git("show", ledger["baseCommit"] + ":" + name) == blob(name)
families = {e.findtext("ent_seq"): e for e in ET.fromstring(
    blob("docs/n1-sources/batch-204-jmdict.xml"))}
assert len(families) == 127
hiei_ids = {eid for eid, entry in families.items()
            if "比叡山" in [node.text for node in entry.findall("k_ele/keb")]}
assert len(hiei_ids) == 1
support_ids = hiei_ids | {"1539010", "1618230", "2427880"}
assert support_ids <= families.keys()
documents("support-alternative-families",
          [ET.tostring(families[eid], encoding="unicode") for eid in sorted(support_ids)])
json_document("support-alternative-index", {
    "completeEntryIds": sorted(support_ids), "hieiEntryIds": sorted(hiei_ids),
    "existingConstituents": ["kanji/助.md", "kanji/救.md"],
    "scope": "Complete relevant lexical families and actual existing constituent cards. Presence alone is not word eligibility, selection or publication.",
})
json_file("owner-tag-policy", "b204-support-policy-news2-original.json")
json_file("literal-kanji-cases", "b204-kanji-cases-review-v1.json")
json_file("literal-word-cases", "b204-word-cases-review-v1.json")
json_file("prose-reflow-invariants", "b204-prose-reflow-v1.json")
for name in ("b204-correctness-finding-check-v1.json",
             "b204-correctness-process-exception.json"):
    json_file(Path(name).stem, name)
for name in ("audit", "quiz_safety", "reading_exposure", "reading_options", "lint",
             "meta_scan", "word_quiz", "budget", "grammar"):
    text_file("gate-" + name, f"b204-gates-six-review-v1/{name}.txt")
json_file("gate-exit-codes", "b204-gates-six-review-v1/results.json")
text_file("validation", "b204-review-v1-validate.txt")
text_file("manifest-build", "b204-review-v1-manifest.txt")
diagnostics = json.loads(retained("b204-six-review-v1-diagnostics.json"))
json_document("exact-base-diagnostics", {
    key: diagnostics[key] for key in
    ("baseCommit", "contentVersion", "reusedBindings", "baselineReproduction",
     "rawHashes", "revisionComparison", "limits")
})

source_binding = json_file("native-source-binding", "b204-native-source-author-v2/receipt.json")
assert source_binding["observedMain"] == "a0e338c31369d797c63383471c7d201be88c403a"
for name, row in source_binding["bindings"].items():
    raw = retained("b204-native-source-author-v2/" + name)
    assert sha(raw) == row["sha256"] == row["retainedSha256"]
    document("android-" + Path(name).stem, raw.decode("utf-8"))
text_file("android-license", "issue73-supported-integrity-1a6dd734e8ab/native-source/android/LICENSE")
initial_manifest = json.loads(git("show", initial + ":manifest.json"))
native_rows, harnesses = [], {}


def native_run(prefix, directory, compiler, expected_version, binary, binary_key):
    value = json.loads(retained(directory + "/report.json"))
    expected_manifest = manifest if expected_version == version else initial_manifest
    assert value["contentVersion"] == expected_version
    assert value["manifestSha256"] == sha(
        blob("manifest.json") if expected_version == version
        else git("show", initial + ":manifest.json"))
    for key, category in (("allKanjiHashes", "kanji/"), ("allWordHashes", "words/"),
                          ("candidateWordHashes", "words/")):
        if key in value:
            hashes = value.pop(key)
            expected = {name: digest for name, digest in expected_manifest["files"].items()
                        if name.startswith(category) and name.endswith(".md")}
            if key == "candidateWordHashes":
                del expected["words/叡知.md"]
                assert value["contentSnapshot"] == snapshot
            assert hashes == expected, prefix
            value[key + "Count"] = len(hashes)
    assert sha(retained(directory + "/" + binary)) == value[binary_key]
    if "pairsSha256" in value:
        assert sha(retained(directory + "/pairs.tsv")) == value["pairsSha256"]
        text_file(prefix + "-pairs", directory + "/pairs.tsv")
    for leaf, key in (("stdout.tsv", "stdoutSha256"), ("stderr.txt", "stderrSha256")):
        assert sha(retained(directory + "/" + leaf)) == value[key]
        text_file(prefix + "-" + Path(leaf).stem, directory + "/" + leaf)
    for leaf, key in (("Replay.kt", "compiledSourceSha256"), ("harness.jar", "compiledJarSha256")):
        assert sha(retained(compiler + "/" + leaf)) == value[key]
    digest = value["compiledSourceSha256"]
    if digest not in harnesses:
        harnesses[digest] = "harness-" + digest[:12]
        text_file(harnesses[digest], compiler + "/Replay.kt")
    value["compiledSourcePacketPrefix"] = harnesses[digest]
    value["rawReportPath"] = str(files.joinpath(*directory.split("/")) / "report.json")
    value["rawReportSha256"] = bindings[directory + "/report.json"]
    value["lastStdoutLine"] = retained(directory + "/stdout.tsv").decode("utf-8").splitlines()[-1]
    json_document(prefix + "-report", value)
    native_rows.append({key: value[key] for key in (
        "rawReportPath", "rawReportSha256", "contentVersion", "exitCode", "lastStdoutLine"
    )})
    return value


for prefix, directory, compiler, binary, binary_key in (
    ("current-reading", "b204-native-reading/six-review-v1",
     "b204-native-reading/compiler", "kanji.bin", "inputSha256"),
    ("current-kanji-meaning", "b204-review-native-meaning-broad-v1/six-review-v1",
     "b204-review-native-meaning-broad-v1/compiler", "kanji.bin", "inputSha256"),
    ("current-word-meaning", "b204-review-native-guards-v1/six-review-v1",
     "b200-native-guards/compiler", "words.bin", "wordInputSha256"),
):
    assert native_run(prefix, directory, compiler, version, binary, binary_key)["exitCode"] == 0
for prefix, directory, binary in (
    ("four-guards", "b204-review-native-meaning-v1", "kanji.bin"),
    ("two-contrasts", "b204-review-native-word-contrast-v1", "words.bin"),
):
    reports = []
    for phase, expected_version, expected_exit in (
        ("red", "5026189a7eeb2065", 1), ("green", version, 0)
    ):
        value = native_run(prefix + "-" + phase, directory + "/" + phase,
                           directory + "/compiler", expected_version, binary, "inputSha256")
        assert value["exitCode"] == expected_exit
        reports.append(value)
    for field in ("compiledSourceSha256", "compiledJarSha256"):
        assert reports[0][field] == reports[1][field]
hiei = native_run("hiei-current-hypothesis", "b204-confirmation-hiei-alternative-v1",
                  "b204-confirmation-hiei-alternative-v1/compiler",
                  version, "words.bin", "inputSha256")
assert hiei["exitCode"] == 1 and hiei["lastStdoutLine"] == "result\t5801\t2\t128\t114"
assert hiei["expected"]["validAlternative"] == "ひえいさん"
fixture = "b204-draft-v1/words/比叡山.md"
assert sha(retained(fixture)) == hiei["privateFixtureHashes"]["words/比叡山.md"]
text_file("hiei-private-fixture", fixture)
json_document("native-run-index", native_rows)
cached = Path(r"C:\Users\romanko\AppData\Local\Temp\1796544972605-copilot-tool-output-43cfd8d651dc4cf7a0cc65ee37bbb8f3.txt")
cached_raw = cached.read_bytes()
nikkoku = cached_raw.decode("utf-8").split(
    "## [精選版 日本国語大辞典](", 1)[1].split("\n## ", 1)[0]
assert "### ひえい‐ざん【比叡山】" in nikkoku and "「ひえいさん」とも" in nikkoku
json_document("hiei-nikkoku-observation", {
    "url": "https://kotobank.jp/word/比叡山-118873",
    "publisher": "精選版 日本国語大辞典", "heading": "ひえい‐ざん【比叡山】",
    "shortClause": "「ひえいさん」とも", "observedOn": "2026-12-06",
    "retainedToolOutputSha256": sha(cached_raw), "reinspectedLines": [16, 22],
    "qualification": "Author inspection of the named Nikkoku section. The alternate is not from the adjacent Digital Daijisen entry or the pinned JMdict primary. This supplied observation is not the receiving reviewer's own fresh retrieval.",
})
for name in ("b204_confirmation_hiei_probe.py", "b204-confirmation-hiei-probe-effective.py",
             "b204_review_meaning_probe.py", "b204_word_contrast_probe.py",
             "b204-revision-native-meaning-effective.py", "b204-revision-native-guards-effective.py"):
    text_file(Path(name).stem + "-code", name)

preview = json_file("preview-bindings", "b204-review-v1-preview/inventory.json")
captures = json_file("render-captures", "b204-review-v1-render/results.json")
edges = json_file("render-table-edges", "b204-review-v1-table-edges/receipt.json")
assert {x["contentVersion"] for x in (preview, captures, edges)} == {version}
for row in preview["articles"]:
    assert row["rawSha256"] == sha(root.joinpath(*row["article"].split("/")).read_bytes())
    assert manifest["files"][row["article"]] == sha(blob(row["article"]).replace(b"\r\n", b"\n"))
for row in captures["captures"]:
    assert sha(retained("b204-review-v1-render/" + row["screenshot"])) == row["screenshotSha256"]
for row in edges["captures"]:
    assert sha(retained("b204-review-v1-table-edges/" + row["screenshot"])) == row["sha256"]
composites = {}
for path in sorted((files / "b204-review-v1-table-edges").glob("table-*.png")):
    composites[path.name] = sha(retained(path.relative_to(files).as_posix()))
assert len(composites) == 12
json_document("render-locations", {
    "snapshot": snapshot, "contentVersion": version,
    "fullImages": str(files / "b204-review-v1-render"),
    "tableImagesAndUnscaledComposites": str(files / "b204-review-v1-table-edges"),
    "compositeSha256": composites,
    "counts": {"articles": 18, "fullImages": 36, "tablePositionImages": 36, "composites": 12},
    "index": ["人", "佑", "倖", "倭", "偲", "匡", "叡", "天", "射", "心", "正", "知",
              "倭人", "偲ぶ", "匡正", "叡知", "天佑", "射倖心"],
    "limits": "Actual GitHub-Markdown/local-CSS captures, not Android or physical-phone evidence. Report actual observed pixels and omissions; geometry and hashes are not visual review.",
})
archive = json_file("committed-runtime", "b204-manifest-" + snapshot[:12] + ".json")
assert archive["snapshot"] == snapshot and archive["verifiedRuntimeHashes"] == 11290
package_prefix = "b204-confirm-packages-" + snapshot[:12]
command = json_file("package-command", package_prefix + "-command.json")
assert command["exitCode"] == 0 and snapshot in command["command"]
text_file("package-check", package_prefix + ".txt")
json_document("proof-bindings", {
    "snapshot": snapshot, "baseCommit": ledger["baseCommit"], "contentVersion": version,
    "inputs": bindings,
    "timing": "Current positive proofs and renders retain their pre-freeze execution labels and are bound to unchanged0633ae36 runtime bytes. The separately recompiled Hiei hypothesis and archive/package checks ran against0633ae36. Original reports, failures and model records are not rewritten.",
})
put("snapshot.txt", f"""B204 original-reviewer confirmation: {snapshot}; contentVersion {version}.
Initial review: {initial}; accepted main/base: {ledger['baseCommit']}.
Shared complete sample: {common}; common inventory SHA256 {sha((common / 'inventory.json').read_bytes())}.
Read the exact review-diff, common-*.txt (all12 new articles), reused-*.txt (all6 retained articles), and the source/evidence needed for your assigned facet. The six retained files are unchanged since the initial review. Frozen metadata, six practice readings,19reading dispositions and12reciprocal pairs are unchanged.
The revised common packet has142 complete comparison articles and127 complete dictionary families. This supplement separately collects all{len(prose_refs)} body-linked existing comparison articles as a navigation aid. Correctness completion must address consequential previously unread claims, not silently equate supplied files with reading them.
Changed teaching corrects匡's工-in-匠 comparison to斤, adds整 and叡's眼/弁/帝 direct guards, removes天佑's運/幸運 guards, replaces pipeline jargon, adds selective kana and unwraps the12new articles. Review each change and its interactions; these statements are not acceptance decisions.
The four untagged supports still require row-specific decisions. Read the original support policy together with owner-tag-policy: news2/spec2 qualify. Actual助 and救 cards already existed. Complete佑助/匡救/偲ばれる and比叡山 families are supplied; neither a claimed missing constituent nor proper-noun status alone establishes rejection.
The new Hiei hypothesis was independently recompiled by the writer on this exact committed corpus:5800candidate words excluding叡知 plus one retained private比叡山 fixture. Actual ReadingOptions returns the source-attestedひえいさん as wrong50/64times in the large pool and64/64times in the small pool,114/128total. The actual Nikkoku heading/short clause is supplied separately from adjacent Daijisen and pinned JMdict. Inspect the evidence; this is not a seventh publication candidate, an automatic waiver or a native-import/UI/phone certification.
Current literal native checks cover71reading cases/4544draws;70kanji pairs/26880partial+7808full draws;20word pairs/1280partial+800full draws. Four-guard RED/GREEN is1536/2304to0; legitimate-contrast RED/GREEN is128/128to0. Each pair uses identical compiled source/JAR. The new guards do not justify removing useful contrasts or treating exclusions as transitive.
Originalc253e650 source labels remain. Fresha0e338c3 source bindings prove byte identity of the four supplied mechanisms; compile-only enum/Room/resource stand-ins and Python word serialization are disclosed, not complete Android execution.
Raw legacy lint remainsexit1,11errors/32warnings. Current and exact-baseline diagnostic lists are supplied.49metadata signals persist; four added Notes-location warnings remain visible. Review the current format contract rather than erasing verified formation fields to satisfy an obsolete linter.
Local immutable archive checks11290runtime hashes; four indexed packages have11291files includingmanifest. Accepted delivery remains1043/1228,185absent. Public CI, downloads and publication remain pending.
Revised render locations contain36full images and12unscaled table composites; index00-17 is in render-locations. Inspect appropriate actual images, complete truncated reads, and disclose any requested-but-unseen images. GFM/browser scope is not Android/phone scope.
Use your own retained initial report and state each finding's resolved/partially resolved/unresolved/withdrawn/optional disposition with evidence. Correct prior inaccurate premises or process claims explicitly. Initial independence remains historical; this is a follow-up, not a fresh blind review. Assess your assigned facet and scoped coverage separately, retaining consequential uncertainty. Do not edit production, commit, push or post. Use normal permissions and stop on denial. One direct tool call at a time; no parallel or batched tool calls.
""")
inventory = {p.name: {"sha256": sha(p.read_bytes()), "bytes": p.stat().st_size,
                       "lines": len(p.read_text("utf-8").splitlines())}
             for p in sorted(packet.iterdir())}
(packet / "inventory.json").write_text(json.dumps(inventory, ensure_ascii=False, indent=2) + "\n",
                                      "utf-8", newline="\n")
packet.rename(destination)
print(json.dumps({
    "snapshot": snapshot, "commonInventorySha256": sha((common / "inventory.json").read_bytes()),
    "confirmation": str(destination), "confirmationFiles": len(inventory),
    "confirmationInventorySha256": sha((destination / "inventory.json").read_bytes()),
    "completeProseComparisonArticles": len(prose_refs), "nativeRuns": len(native_rows),
}, ensure_ascii=False))
