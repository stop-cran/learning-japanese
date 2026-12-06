"""Bind the revised B203 sample, exact diff and retained follow-up evidence."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b203_packet.py").read_text("utf-8")
for before, after in (
    ("4dceeea9541e674633d5a7419694160651a6a6b7", "fa83f731a870bb959707f7cd64e4b54c7b8a69bf"),
    ("31b7c75578fc1f07", "b088cf159de0befb"),
    ("b203-panel-state.json", "b203-confirm-panel-state.json"),
    ("B203 blind shared sample:", "B203 revised confirmation sample:"),
    ("matching b203-mechanical-", "matching b203-confirmation-"),
    ('"reusedReadingSafetyAdditions", "senseBoundaries",',
     '"reusedReadingSafetyAdditions", "senseBoundaries", "readingSafetyQualifications",'),
    ("Initial reviews are blind to other reviewers and author adjudication.",
     "This is a follow-up to the retained initial blind reviews, not another blind round."),
):
    assert before in source, before
    source = source.replace(before, after)
exec(compile(source, "B203 revised common packet", "exec"))

initial = "4dceeea9541e674633d5a7419694160651a6a6b7"
common = packet
packet = files / ("b203-confirmation-" + snapshot[:12])
packet.mkdir(exist_ok=False)
bindings = {}


def local(name):
    return files.joinpath(*name.split("/"))


def retained(name):
    raw = local(name).read_bytes()
    bindings[name] = sha(raw)
    return raw


def json_file(prefix, name):
    value = json.loads(retained(name))
    json_document(prefix, value)
    return value


def text_file(prefix, name):
    document(prefix, retained(name).decode("utf-8-sig"))


document("review-diff", git("diff", "--unified=5", initial, snapshot).decode("utf-8"))
document("auditor-code", "FILE tools/audit_n1_batch.py\n" + text("tools/audit_n1_batch.py"))
document("auditor-tests", "FILE tools/test_audit_n1_batch.py\n" + text("tools/test_audit_n1_batch.py"))
validator = text("tools/validate.py").splitlines()
document("validator-hint-code", "FILE tools/validate.py; lines 178-226\n"
         + "\n".join(validator[177:226]))
for stage in ("red", "red-2", "green"):
    name = "b203-typing-audit-" + stage
    json_file("audit-" + stage + "-run", name + "/run.json")
    text_file("audit-" + stage + "-output", name + "/stderr.txt")
green = json.loads(local("b203-typing-audit-green/run.json").read_bytes())
for name, digest in green["inputs"].items():
    raw = root.joinpath(*name.split("/")).read_bytes()
    assert sha(raw) == digest, name
    assert raw.replace(b"\r\n", b"\n") == blob(name).replace(b"\r\n", b"\n"), name
json_file("validation-runs", "b203-review-gates-v2/results.json")
for name in ("validate", "manifest", "tests", "audit"):
    text_file("validation-" + name, "b203-review-gates-v2/" + name + ".txt")
tests = local("b203-review-gates-v2/tests.txt").read_text("utf-8")
assert "Ran 504 tests in 76.066s" in tests and "\nOK\n" in tests

gates = json_file("current-diagnostic-exits", "b203-gates-review-final/results.json")
assert gates == {
    "audit": 0, "quiz_safety": 0, "reading_exposure": 0, "reading_options": 1,
    "lint": 1, "meta_scan": 0, "word_quiz": 0, "budget": 0, "grammar": 0,
}
for name in gates:
    text_file("current-diagnostic-" + name, "b203-gates-review-final/" + name + ".txt")
json_file("current-reading-inventory", "b203-gates-review-final/supplemental-readings.json")
reading_diagnostic = local("b203-gates-review-final/reading_options.txt").read_text("utf-8")
assert reading_diagnostic.count("HIT (can be drawn):") == 1
assert "unlisted reading い (--extra list)" in reading_diagnostic
assert "PROBLEM:" not in reading_diagnostic and reading_diagnostic.endswith("1 problem(s)\n")
document("legacy-reading-options-code",
         text("docs/n1-handoffs/2026-11-25/code/lean/reading_options.py"))

runtime_manifest = blob("manifest.json")
assert sha(runtime_manifest) == "ab3a3e48b65451a79ec43abb3aa51b7bbc7d983f979b8fdccf7362a1b2c1d66f"
native_rows = []
harnesses = {}
for directory, label, prefix, current, compiler in (
    ("b203-review-native/typing", "before-cue", "typing-before", False, None),
    ("b203-review-native/typing", "after-cue", "typing-current", True, None),
    ("b203-review-native/reading", "availability-after-edits", "availability-current", True, None),
    ("b203-native-guards", "review-current", "word-meaning-current", True, "b200-native-guards"),
    ("b203-native-reading", "review-current", "reading-sampled-current", True, "b203-native-reading"),
    ("b203-native-meaning", "review-current", "kanji-meaning-current", True, "b203-native-meaning"),
):
    directory = directory + "/" + label
    value = json.loads(retained(directory + "/report.json"))
    if current:
        assert value["exitCode"] == 0
        assert value["contentVersion"] == manifest["contentVersion"]
        assert value["manifestSha256"] == sha(runtime_manifest)
    else:
        assert value["exitCode"] == 1 and value["contentVersion"] == "31b7c75578fc1f07"
    for leaf, key in (("stdout.tsv", "stdoutSha256"), ("stderr.txt", "stderrSha256")):
        assert sha(retained(directory + "/" + leaf)) == value[key]
        text_file(prefix + "-" + Path(leaf).stem, directory + "/" + leaf)
    if "inputHashesSha256" in value:
        hashes_raw = retained(directory + "/input-hashes.json")
        assert sha(hashes_raw) == value["inputHashesSha256"]
        hashes = json.loads(hashes_raw)
        assert len(hashes) == value["inputFiles"]
        if current:
            assert all(manifest["files"][name] == digest for name, digest in hashes.items())
        assert sha(local(directory + "/inputs.bin").read_bytes()) == value["binaryInputSha256"]
        compiler_dir = local(directory).parent / ("compiler-" + value["compiledSourceSha256"][:12])
    else:
        compiler_dir = local(compiler) / "compiler"
        for key, category in (("allWordHashes", "words/"), ("allKanjiHashes", "kanji/")):
            if key in value:
                hashes = value.pop(key)
                assert hashes == {name: digest for name, digest in manifest["files"].items()
                                  if name.startswith(category) and name.endswith(".md")}
                value[key + "Count"] = len(hashes)
        binary, key = ("words.bin", "wordInputSha256") if compiler == "b200-native-guards" else (
            "kanji.bin", "inputSha256")
        assert sha(local(directory + "/" + binary).read_bytes()) == value[key]
    for leaf, key in (("Replay.kt", "compiledSourceSha256"), ("harness.jar", "compiledJarSha256")):
        assert sha((compiler_dir / leaf).read_bytes()) == value[key]
    source_digest = value["compiledSourceSha256"]
    if source_digest not in harnesses:
        harnesses[source_digest] = "harness-" + source_digest[:12]
        document(harnesses[source_digest], (compiler_dir / "Replay.kt").read_text("utf-8"))
    value["compiledSourcePacketPrefix"] = harnesses[source_digest]
    value["rawReportPath"] = str(local(directory + "/report.json"))
    value["rawReportSha256"] = bindings[directory + "/report.json"]
    value["lastStdoutLine"] = local(directory + "/stdout.tsv").read_text("utf-8").splitlines()[-1]
    json_document(prefix + "-report", value)
    native_rows.append({key: value[key] for key in
                        ("rawReportPath", "rawReportSha256", "contentVersion", "exitCode", "lastStdoutLine")})
typing_before = json.loads(local("b203-review-native/typing/before-cue/report.json").read_bytes())
typing_after = json.loads(local("b203-review-native/typing/after-cue/report.json").read_bytes())
for key in ("compiledSourceSha256", "compiledJarSha256"):
    assert typing_before[key] == typing_after[key]
json_document("native-run-index", native_rows)

for name in ("retrieval.json", "retrieval-02.json"):
    retrieval = json_file("boundary-" + Path(name).stem, "b203-production-boundary-c253e650/" + name)
    for row in retrieval["files"]:
        raw = retained("b203-production-boundary-c253e650/" + row["path"])
        assert sha(raw) == row["sha256"]
        document("boundary-" + Path(row["path"]).stem, raw.decode("utf-8"))
old = "issue73-supported-integrity-1a6dd734e8ab/native-source/"
provenance = json_file("native-source-provenance", old + "provenance.json")
for name in (
    "android/app/src/main/java/io/github/stopcran/kanji/data/SrsMapping.kt",
    "android/app/src/main/java/io/github/stopcran/kanji/ui/WordQuizViewModel.kt",
    "android/app/src/main/java/io/github/stopcran/kanji/ui/WordQuizScreen.kt",
):
    raw = retained(old + name)
    assert sha(raw) == provenance["sha256"][name]
    document("boundary-" + Path(name).stem, raw.decode("utf-8"))
text_file("native-license", old + "android/LICENSE")

meaning = json_file("corrected-meaning-proof", "b203-review-meaning-regressions.json")
assert meaning["contentVersion"] == manifest["contentVersion"]
assert meaning["manifestSha256"] == sha(runtime_manifest)
assert len(meaning["pairs"]) == 7 and len(meaning["partialPoolChecks"]) == 14
assert meaning["sampledBeforeAndAfterDraws"] == meaning["sampledPartialBeforeAndAfterDraws"] == 2800
assert all(row["beforeFourOptionAvailable"] and not row["afterFourOptionAvailable"]
           and row["beforeTotalChoices"] == 4 and row["afterTotalChoices"] == 3
           and row["afterWrongChoices"] == 2 for row in meaning["partialPoolChecks"])
for name in (
    "b203_review_native.py", "b203_review_word_meaning.py",
    "b203-review-word-meaning-effective.py", "b203-review-word-meaning-effective-v2.py",
):
    text_file(Path(name).stem + "-code", name)

preview = json_file("revised-preview-bindings", "b203-review-v1-preview/inventory.json")
render = json_file("revised-render", "b203-review-v1-render/results.json")
right = json_file("revised-right-edge-and-tiles", "b203-review-v1-right/results.json")
assert {item["contentVersion"] for item in (preview, render, right)} == {manifest["contentVersion"]}
assert len(preview["articles"]) == 4 and len(render["captures"]) == 8
assert len(right["rightEdgeCaptures"]) == 2 and len(right["tiles"]) == 4
for row in preview["articles"]:
    raw = root.joinpath(*row["article"].split("/")).read_bytes()
    assert sha(raw) == row["rawSha256"]
    assert sha(raw.replace(b"\r\n", b"\n")) == manifest["files"][row["article"]]
for row in render["captures"]:
    assert sha(retained("b203-review-v1-render/" + row["screenshot"])) == row["screenshotSha256"]
for row in right["rightEdgeCaptures"]:
    assert sha(retained("b203-review-v1-right/" + row["screenshot"])) == row["sha256"]
for row in right["tiles"]:
    assert sha(retained("b203-review-v1-right/" + row["path"])) == row["sha256"]
json_document("render-locations", {
    "snapshot": snapshot, "contentVersion": manifest["contentVersion"],
    "fullImages": str(files / "b203-review-v1-render"),
    "rightEdgeImagesAndTiles": str(files / "b203-review-v1-right"),
    "counts": {"articles": 4, "fullImages": 8, "rightEdgeImages": 2, "unscaledTiles": 4},
    "limits": "Browser evidence, not Android or physical-phone/font acceptance. Hashes and geometry are not visual review. The typing cue is front matter and not shown in these article renders.",
})

json_file("archive-crlf-diagnosis", "b203-confirm-archive-crlf-diagnosis.json")
archive_raw = git("-c", "core.autocrlf=false", "archive", "--format=tar", snapshot)
with tarfile.open(fileobj=io.BytesIO(archive_raw), mode="r:") as archive:
    members = [member for member in archive.getmembers() if member.isfile()]
    names = [member.name for member in members]
    assert len(names) == len(set(names))
    binary_sections = {"images", "audio", "listeningTaskAudio", "listeningTaskImages", "readingImages"}
    checked = 0
    for section, mapping in manifest.items():
        if not isinstance(mapping, dict):
            continue
        for name, digest in mapping.items():
            raw = archive.extractfile(name).read()
            if section not in binary_sections:
                raw = raw.replace(b"\r\n", b"\n")
            assert sha(raw) == digest, name
            checked += 1
    assert archive.extractfile("manifest.json").read() == runtime_manifest
before = json.loads(git("show", ledger["baseCommit"] + ":manifest.json"))
old_payload = {(section, name): digest for section, rows in before.items()
               if isinstance(rows, dict) for name, digest in rows.items()}
new_payload = {(section, name): digest for section, rows in manifest.items()
               if isinstance(rows, dict) for name, digest in rows.items()}
assert not old_payload.keys() - new_payload.keys()
assert len(new_payload.keys() - old_payload.keys()) == 14
assert len([key for key in old_payload if old_payload[key] != new_payload[key]]) == 5
assert checked == 11272 and len(names) == 11280 and len(manifest["files"]) == 10204
archive_record = {
    "snapshot": snapshot, "baseCommit": ledger["baseCommit"], "archiveSha256": sha(archive_raw),
    "archiveOptions": ["-c", "core.autocrlf=false", "archive", "--format=tar"],
    "manifestSha256": sha(runtime_manifest), "contentVersion": manifest["contentVersion"],
    "manifestFilesMap": len(manifest["files"]), "verifiedRuntimeHashes": checked,
    "exportedRegularFiles": len(names), "additions": 14, "modifications": 5, "removals": 0,
    "limit": "Local immutable Git archive with a process-only CRLF override; not the post-publication GitHub ZIP or anonymous download. The failed default-config attempt and exact CRLF control are retained separately; repository configuration and source blobs were not changed.",
}
json_document("committed-runtime", archive_record)
(files / ("b203-manifest-" + snapshot[:12] + ".json")).write_text(
    json.dumps(archive_record, indent=2) + "\n", "utf-8", newline="\n")
command = json_file("package-command", "b203-confirm-packages-fa83f731a870-command.json")
assert command["exitCode"] == 0 and snapshot in command["command"]
text_file("package-check", "b203-confirm-packages-fa83f731a870.txt")
instructions = text(".github/copilot-instructions.md")
document("n1-contract", "### N1 kanji batches\n" + instructions.split(
    "### N1 kanji batches", 1)[1].split("## Worked example", 1)[0])
put("snapshot.txt", f"""B203 confirmation supplement: {snapshot}; contentVersion {manifest['contentVersion']}.
Initial review snapshot: {initial}; accepted base: {ledger['baseCommit']}.
Read the exact review-diff plus the revised common sample at {common}.
Only four learner files changed since the initial review: kanji/亮.md, kanji/伽.md, words/五.md, words/亮察.md. Frozen identities, readings, practice projection and direct exclusions are unchanged.
The exact-reuse audit now supports a separately declared word-only typingHintChange. Its current raw declaration and canonical value checks, exact metadata preservation, seven focused regression methods, original expected-red run and 107-test targeted green run are supplied. The full suite records504 tests; valid numeric-looking cues remain text. This is a bounded safeguard, not a generic metadata override.
The current raw diagnostic exits are explicit: reading_options=1 and lint=1. The legacy reading analyzer always unions three fallback-tier keys with curated candidates; its raw report names one 伍/い HIT but no sampled PROBLEM. Keep this signal and the reduced伍+伊 native counterexample rather than claiming a universal parser guard. Assess the supported production pool boundary from the complete supplied Stacks/SrsMapping/ReadingData/ViewModel/Padding sources and current native availability harness.
The availability witness runs the actual Stacks/selection code and exhausts all four供choices in four supported pools (16 draws); the production data flow is source-traced, not a database or Compose replay. Current sampled reading evidence covers23 pools/1,472 draws. Current native word-meaning evidence covers7 pairs,448 partial and320 full draws; kanji meaning covers9 pairs,3,456 partial and1,536 full draws. These literal subsets and compile-only stand-ins retain their own limitations.
The Type RED/GREEN use the same compiled source and JAR. Grading of五/伍/ご/5 is unchanged; the after-cue run verifies the dedicated spelling caption. The corrected meaning-port record distinguishes four-option availability from a drawable three-option question and records2,800 full and2,800 partial before/after draws.
The metadata-only audit change and contributor notes do not change runtime input. Existing raw executions retain their actual observedHead/dirty-state labels; this packet binds their unchanged input hashes to the signed revision rather than pretending they ran at this HEAD.
The local committed archive verifies11,272 runtime hashes; manifest.files alone has10,204 entries. There are11,280 exported regular files and11,273 package files including manifest. The deterministic four-package check is current. No official delivery count advances before publication.
The revised four-article browser sample has8 full captures,2 right-edge captures and4 unscaled tiles. Inspect actual images via render-locations as appropriate; requests/hashes alone do not prove pixels were seen. No Android/phone/font certification is supplied.
This is original-reviewer confirmation, not a fresh blind review. Review only the assigned facet and scoped coverage; preserve initial reports and disclose carried versus fresh coverage. Keep all tool calls serial and stop on denial. No peer report or author visual/linguistic scorecard is included here.
""")
json_document("proof-bindings", {
    "snapshot": snapshot, "baseCommit": ledger["baseCommit"],
    "contentVersion": manifest["contentVersion"], "inputs": bindings,
    "method": "Rehashed retained reports, current input inventories and compiled artifacts. Archive and package checks use the signed revision. Prior execution timestamps and model/source limitations are not rewritten.",
})
inventory = {
    path.name: {"sha256": sha(path.read_bytes()), "bytes": path.stat().st_size,
                "lines": len(path.read_text("utf-8").splitlines())}
    for path in sorted(packet.iterdir())
}
(packet / "inventory.json").write_text(json.dumps(inventory, ensure_ascii=False, indent=2) + "\n",
                                      "utf-8", newline="\n")
print(json.dumps({
    "snapshot": snapshot, "common": str(common),
    "commonInventorySha256": sha((common / "inventory.json").read_bytes()),
    "confirmation": str(packet), "confirmationFiles": len(inventory),
    "confirmationInventorySha256": sha((packet / "inventory.json").read_bytes()),
}, ensure_ascii=False))
