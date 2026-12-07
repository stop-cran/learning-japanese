"""Freeze the corrected shared sample and bounded confirmation evidence."""
from pathlib import Path
import ast

F = Path(__file__).parent
setup = (F / "b191_packet.py").read_text("utf-8").split('new = [f"kanji/', 1)[0]
setup = setup.replace("b191", "b209").replace("B191", "B209")
setup = setup.replace("batch-191", "batch-209").replace('"191"', '"209"')
setup = setup.replace('"b209-packet-"', '"b209-confirmation-"')
exec(compile(setup, "B209 confirmation setup", "exec"))
assert snapshot == "f58b959706e0b96ab087a58c9a4fdfcde6e56e03"
assert manifest["contentVersion"] == "dd8ea675258e6a6f"
INITIAL = "b844f9b66ce9a01855f5dd07a466ca3d22f22e1e"
bindings = {}


def load(name):
    raw = (files / name).read_bytes()
    bindings[name] = sha(raw)
    return json.loads(raw)


def supplied(prefix, name):
    raw = (files / name).read_bytes()
    bindings[name] = sha(raw)
    document(prefix, raw.decode("utf-8-sig"))


new = [f"kanji/{ch}.md" for ch in ledger["membership"]]
new += sorted({r["article"] for r in ledger["supportMappings"] if r["newArticle"]})
reused = sorted({r["article"] for r in ledger["changedReusedPassages"]})
assert len(new) == 10 and len(reused) == 7
documents("common", ["FILE " + name + "\n" + text(name) for name in new])
documents("reused", ["FILE " + name + "\n" + text(name) for name in reused])
document("article-delta", git("diff", "--unified=4", INITIAL, snapshot,
                              "--", *new, *reused).decode("utf-8"))
documents("new-comparisons", ["FILE " + name + "\n" + text(name)
                              for name in ("kanji/弁.md", "kanji/鋭.md", "words/鋭い.md")])
document("code-contract-delta", git("diff", "--unified=5", INITIAL, snapshot, "--",
                                   "tools/audit_n1_batch.py", "tools/test_audit_n1_batch.py",
                                   "docs/n1-authoring-notes.md").decode("utf-8"))
for name in ("tools/audit_n1_batch.py", "tools/test_audit_n1_batch.py"):
    document("current-" + Path(name).stem, text(name))
validator = text("tools/validate.py")
for node in ast.parse(validator).body:
    if isinstance(node, ast.FunctionDef) and node.name in (
            "parse_android_header", "word_declarations", "valid_word_typing_hint"):
        document("validator-" + node.name,
                 "\n".join(validator.splitlines()[node.lineno - 1:node.end_lineno]))

entries = ET.fromstring(blob("docs/n1-sources/batch-209-jmdict.xml"))
ids = {"1717490", "1614860", "1309520", "1399580", "1250570", "1174890"}
families = [entry for entry in entries.findall("entry") if entry.findtext("ent_seq") in ids]
assert len(families) == len(ids)
documents("families", ["COMPLETE FAMILY " + entry.findtext("ent_seq") + "\n"
                       + ET.tostring(entry, encoding="unicode") + "\n" for entry in families])
json_document("source-adjudication-historical", load("b209-c1-source-adjudication-pending.json"))
json_document("author-rulings", ledger["reviewCorrection"])
json_document("content-ledger", {key: ledger[key] for key in (
    "baseCommit", "selectionBase", "membership", "acceptedBaselineAccounting",
    "draftOnlyAccounting", "supportMappings", "supplementaryMappings",
    "readingDispositions", "curatedProjection", "changedReusedPassages",
    "requiredReciprocalPairs", "wordQuizAudit", "kanjiQuizAudit")})

for facet in ("correctness", "consistency", "comprehensibility"):
    reports = sorted((files / "b209-review-runs" / facet / "initial").glob("report-*.md"))
    assert reports
    documents("prior-" + facet, [
        "ORIGINAL REVIEW " + str(path.relative_to(files)) + "\n" + path.read_text("utf-8")
        for path in reports])
supplied("prior-consistency-addendum", "b209-review-runs/consistency/coverage-addendum/report-1.md")
for prefix, name in (
    ("audit-red", "b209-audit-regression-red.txt"),
    ("audit-green", "b209-audit-regression-green.txt"),
    ("tools-tests", "b209-correction-freeze-tests.txt"),
    ("packages", "b209-correction-packages-check.txt"),
):
    supplied(prefix, name)
json_document("archive", load("b209-manifest-" + snapshot[:12] + ".json"))
json_document("canonical-and-readability", load("b209-author-checks-v4/results.json"))
gates = load("b209-gates-review-corrected-v1/results.json")
assert {key for key, value in gates.items() if value} == {"lint"}
json_document("gate-exit-codes", gates)
for name in ("audit", "quiz_safety", "lint", "meta_scan", "word_quiz", "budget"):
    supplied("gate-" + name, "b209-gates-review-corrected-v1/" + name + ".txt")
json_document("reverse-word", load("b209-correction-v4-reverse-word-screen.json"))
json_document("reverse-kanji", load("b209-correction-v4-bound-reverse-kanji.json"))

for category, mode, folder in (
    ("kanji", "meaning", "b209-native-kanji-v4"),
    ("kanji", "reading", "b209-native-kanji-v4"),
    ("words", "meaning", "b209-native-words-v3"),
    ("words", "reading", "b209-native-words-v3"),
):
    relative = folder + "/" + mode + "-corrected-v1"
    value = load(relative + "/report.json")
    hashes = value.pop("allKanjiHashes" if category == "kanji" else "allWordHashes")
    expected = {name: digest for name, digest in manifest["files"].items()
                if name.startswith(category + "/") and name.endswith(".md")}
    assert hashes == expected
    assert value["exitCode"] == 0 and value["contentVersion"] == manifest["contentVersion"]
    assert value["manifestSha256"] == sha(blob("manifest.json"))
    value["inputArticleHashCount"] = len(hashes)
    value["allInputHashesMatchSignedManifest"] = True
    value["rawReportPath"] = str(files / relative / "report.json")
    value["rawReportSha256"] = bindings[relative + "/report.json"]
    for leaf, key in (("stdout.tsv", "stdoutSha256"), ("stderr.txt", "stderrSha256")):
        assert sha((files / relative / leaf).read_bytes()) == value[key]
        supplied("native-" + category + "-" + mode + "-" + Path(leaf).stem, relative + "/" + leaf)
    json_document("native-" + category + "-" + mode, value)

type_folder = "b209-native-type-review-corrected-v1"
type_report = load(type_folder + "/report.json")
assert type_report["contentVersion"] == manifest["contentVersion"]
assert type_report["manifestSha256"] == sha(blob("manifest.json"))
json_document("native-type-report", type_report)
stage_hashes = {}
for stage in ("without-target-declarations", "installed"):
    relative = type_folder + "/" + stage
    value = load(relative + ".json")
    hashes = value.pop("allInputHashes")
    assert len(hashes) == 5829 and value["exitCode"] == 0
    stage_hashes[stage] = hashes
    if stage == "installed":
        assert hashes == {name: digest for name, digest in manifest["files"].items()
                          if name.startswith("words/") and name.endswith(".md")}
    value["inputArticleHashCount"] = len(hashes)
    for leaf, key in (("stdout.tsv", "stdoutSha256"), ("stderr.txt", "stderrSha256")):
        assert sha((files / (relative + "-" + leaf)).read_bytes()) == value[key]
        supplied("native-type-" + stage + "-" + Path(leaf).stem, relative + "-" + leaf)
    json_document("native-type-" + stage, value)
json_document("native-type-actually-changed-inputs", sorted(
    name for name in stage_hashes["installed"]
    if stage_hashes["installed"][name] != stage_hashes["without-target-declarations"][name]))

for prefix, name in (
    ("controlled-don", "b209-guard-counterexamples/meaning-initial/report.json"),
    ("controlled-kei", "b209-kei-guard-counterexamples/meaning-initial/report.json"),
):
    value = load(name)
    hashes = value.pop("allKanjiHashes", None)
    if hashes is not None:
        value["inputArticleHashCount"] = len(hashes)
    value["rawReportPath"] = str(files / name)
    value["rawReportSha256"] = bindings[name]
    json_document(prefix, value)

render = load("b209-review-corrected-v1-render/results.json")
assert render["contentVersion"] == manifest["contentVersion"]
images = []
for capture in render["captures"]:
    name, viewport = capture["article"], capture["viewport"]
    for image, digest, kind in [(capture["screenshot"], capture["screenshotSha256"], "full-page")] + [
        (table["rightEdgeCapture"], table["rightEdgeSha256"], "table right edge")
        for table in capture["facts"]["tables"] if "rightEdgeCapture" in table]:
        path = files / "b209-review-corrected-v1-render" / image
        assert sha(path.read_bytes()) == digest
        images.append({"article": name, "viewport": viewport, "kind": kind,
                       "path": str(path), "sha256": digest})
assert len(images) == 45
json_document("render-locations", {
    "snapshot": snapshot, "contentVersion": manifest["contentVersion"],
    "renderer": render["renderer"], "browser": render["browser"],
    "images": images, "limits": render["limits"],
})
put("snapshot.txt", f"""B209 correction confirmation: {snapshot}
Initial reviewed snapshot: {INITIAL}. Accepted/selection base: {ledger['baseCommit']}.
Content version: {manifest['contentVersion']}; manifest SHA256 {sha(blob('manifest.json'))}.
Signed local candidate, not published. Both unpublished commits have local G signatures with 9D94B9D311BD26A7 and stop-cran@list.ru. Public verification is still pending.
Shared sample remains ten complete new articles (common-*.txt) plus seven complete retained articles (reused-*.txt). The article-delta files show all eight changed articles from the initial reviewed snapshot. FILE headings add one line; subtract that header when citing source lines. Retained review scope remains changed passages/direct interactions, not re-certification of inherited teaching.
Use your original facet and separate scoped-coverage verdict. Your original report(s) are included under prior-<facet>; C2's bounded addendum is also included. Initial reviews were blind. Author-rulings are hypotheses/dispositions to assess, not instructions to approve. Reconcile findings as resolved, partially resolved, unresolved, withdrawn or optional, and check all changed passages for regressions.
Corrections: clarify named 敦厚 dictionary headwords and deliberate 惇厚 teaching spelling; no frequency ranking adopted. Add four direct Kanji Meaning safeguards. Narrow 忠恕's practice clue to the sourced Confucian principle while preserving its broader meaning; remove the two cross-Type alternatives. 惣菜 now cues 惣 or お. Move the existing 恕 contrast to Notes. Define source-only on 惣. Optional prose polish was not applied.
The source-adjudication-historical file is the preserved PRE-EDIT observation, not current completion state. Families contains all five complete primary word entries plus 鋭い1174890. New-comparisons contains complete retained 弁, 鋭 and 鋭い. All earlier complete sources/comparison bodies and mechanisms remain available in b209-packet-b844f9b66ce9 and b209-mechanical-b844f9b66ce9. Their old learner text/native results are historical, not this candidate.
Current finite evidence: 49 direct Kanji Meaning pairs, 33 direct Word Meaning pairs, five selected Kanji Reading prompts and five Word Reading targets. The Type run parses5829 words with31 inputs/stage:22 changed rows, only three grading changes (meal alternatives). Controlled before/guard/reverted 惇 and 慧 experiments are separate author-supplied evidence, not reviewer reruns or current UI reachability.
Audit code and tests now reject Android/YAML raw-list disagreements, shadowed declarations and same-value malformed rewrites. Full current tool/test source and the actual delta are supplied for C2. Eight counterexamples failed before the fix;118 targeted and523 full-suite tests passed. The separate freeze run again passed523 tests; canonical validation returned0 errors and rebuilt the same manifest.
quiz_safety now exits0 after the Notes move. Legacy phonetic/classification lint still exits1 with10 errors and15 warnings; its original output is supplied and not relabeled green. All other current listed gates exit0. The signed local Git archive verifies11372 runtime hashes,15 additions/seven changes/no removals. Four reproducible indexed packages contain11373 files including the manifest. These are local checks, not future exact-GitHub-ZIP/CI/package-publication receipts.
All45 fresh screenshots have the current content-version header and current article bodies:34 full-page and11 mobile table edges. Read render-locations for exact paths. The writer inspected21 fresh images for eight changed articles and carried24 earlier inspections for nine unchanged bodies; that is not your pixel evidence. State your own actual pixel scope. GFM/local CSS in Windows headless Edge is not Android/phone/font acceptance.
Accepted progress remains1071/1228 additions,157 absent. These five candidates are not yet accepted. Source-only readings, nanori limits, the withdrawn 悌 donor trial, older reading issues and inherited U+2EAF remain separately qualified; this correction does not claim to resolve them.
Tools strictly serial: one direct call per response, no parallel wrappers, nested agents, edits, commits, publication or persistent processes. Complete truncated reads and stop on denial without another path/tool workaround. Report exposed response model separately from a requested label and do not infer hidden dispatch. State evidence not read and unchanged scopes carried from your initial review.
""")
json_document("proof-bindings", {
    "snapshot": snapshot, "baseCommit": ledger["baseCommit"],
    "contentVersion": manifest["contentVersion"], "inputs": bindings,
    "limits": "Fresh byte binding verifies the supplied evidence's identity. It does not re-execute earlier native probes or establish reviewer comprehension or pixel exposure.",
})
inventory = {path.name: {"sha256": sha(path.read_bytes()), "bytes": path.stat().st_size,
                         "lines": len(path.read_text("utf-8").splitlines())}
             for path in sorted(packet.iterdir())}
(packet / "inventory.json").write_text(json.dumps(inventory, ensure_ascii=False, indent=2) + "\n",
                                      "utf-8", newline="\n")
print(json.dumps({"snapshot": snapshot, "packet": str(packet), "files": len(inventory),
                  "sharedTexts": sorted(name for name in inventory if name.startswith(("common-", "reused-"))),
                  "freshRenderImagesAvailable": len(images)}))
