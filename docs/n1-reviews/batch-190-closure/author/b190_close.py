"""Archive B190's completed reviews without modifying their original evidence."""
import hashlib
import json
import re
import subprocess
from pathlib import Path, PurePosixPath

ROOT = Path.cwd()
FILES = Path(__file__).parent
OUT = ROOT / "docs/n1-reviews/batch-190-closure"
LEDGER = ROOT / "docs/n1-sources/batch-190-progress.json"
INITIAL = "b5c7955c2f3854b0449bcbd9271ca4828701a323"
REVIEW = "c825cd88c7d78d6e56ef4ccf05e4580426278c5a"
BEFORE = "e8b355ee61730be9ef1af81db607f602fa595bfa"
HEAD = "8645767c66d5218b01244d8e67dc7f2a07d43fd1"
MODELS = {"claude": "claude-sonnet-5.5", "gpt": "gpt-6.2-sol", "grok": "grok-4.7"}
FACETS = {"claude": "correctness and scoped coverage",
          "gpt": "consistency, quiz safety and scoped coverage",
          "grok": "comprehensibility and scoped coverage"}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def read(path):
    return json.loads(path.read_bytes())


def save(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n",
                    encoding="utf-8", newline="\n")


def git(*args):
    return subprocess.check_output(
        ["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false", *args], cwd=ROOT)


acceptance = read(FILES / "b190-acceptance.json")
ledger = read(LEDGER)
assert acceptance["snapshot"] == REVIEW and acceptance["preClosureHead"] == HEAD
assert acceptance["actionableUnresolved"] == [] and acceptance["normalArchivalAuthorized"]
assert acceptance["acceptedReviewers"] == list(MODELS)
assert not OUT.exists()
assert git("rev-parse", "HEAD").decode().strip() == HEAD
assert git("rev-parse", "origin/main").decode().strip() == ledger["baseCommit"]
assert not git("status", "--porcelain").strip()
git("merge-base", "--is-ancestor", REVIEW, HEAD)
assert set(git("diff", "--name-only", REVIEW, HEAD).decode().splitlines()) == {
    ".github/copilot-instructions.md", "docs/n1-authoring-notes.md",
}
runtime = ["kanji", "words", "articles", "strokes", "manifest.json"]
assert not git("diff", "--name-only", REVIEW, HEAD, "--", *runtime, "docs/n1-sources")
assert set(git("diff", "--name-only", BEFORE, REVIEW, "--", *runtime)
           .decode().splitlines()) == {"words/褐色.md", "manifest.json"}
old_word = git("show", BEFORE + ":words/褐色.md")
new_word = git("show", REVIEW + ":words/褐色.md")
old_header = "quiz_exclusions: [茶色, 茶色い, 茶]".encode()
new_header = "quiz_exclusions: [茶色, 茶色い, 茶, 紺]".encode()
assert old_word.count(old_header) == 1
assert old_word.replace(old_header, new_header) == new_word

gates = FILES / "b190-gates-publication"
assert {p.stem: int(p.read_text("utf-8-sig").strip())
        for p in gates.glob("*.exit")} == {
    "audit": 0, "budget": 0, "manifest": 0, "packages": 0, "validate": 0,
}
audit = read(gates / "audit.txt")
assert audit["manifestFresh"] and audit["exactBaseRuntimePreservedOutsideRecordedChanges"]
assert [audit[k] for k in ("draftKanji", "newWords", "changedReusedArticles",
                          "requiredReciprocalPairs", "readingDispositions",
                          "curatedOfferedKeys", "sourceOnlyOfferedKeys",
                          "dictionaryFamilies")] == [10, 18, 14, 32, 25, 14, 0, 177]
manifest = read(FILES / f"b190-manifest-{HEAD[:12]}.json")
assert manifest["snapshot"] == HEAD and manifest["verifiedRuntimeHashes"] == 10880
assert manifest["contentVersion"] == audit["contentVersion"] == "457b37df4e5fb8e0"
assert not manifest["missingOrMismatchedRuntimePaths"]
assert [manifest[k] for k in ("addedRuntimePaths", "modifiedRuntimePaths",
                              "removedRuntimePaths")] == [38, 14, 0]
proof = read(FILES / "b190-local-proofs.json")
assert len(proof["newArticleLintErrors"]) == 14
assert len(proof["newArticleLintWarnings"]) == len(proof["verifiedLegacyAliasWarnings"]) == 1
assert {stage: [len(proof["preExistingLint"][stage][kind])
                for kind in ("errors", "warnings")] for stage in ("base", "draft")} == {
    "base": [26, 55], "draft": [26, 52],
}

reviewed_paths = git("diff", "--name-only", ledger["baseCommit"], REVIEW, "--",
                     *runtime, "docs/n1-sources").decode().splitlines()
reviewed_paths.remove("docs/n1-sources/batch-190-progress.json")
integration = {
    "reviewedSnapshot": REVIEW, "integratedSnapshot": HEAD, "merged": False,
    "upstream": ledger["baseCommit"], "selectionBase": ledger["selectionBase"],
    "documentationOnlyDescendant": True, "reviewedPaths": reviewed_paths,
    "reviewedPathsUnchanged": True,
    "documentationChanges": [".github/copilot-instructions.md", "docs/n1-authoring-notes.md"],
    "limits": "Documentation-only descendant, not a new linguistic review. Closure and publication metadata are not learner files.",
}
save(FILES / "b190-integration-evidence.json", integration)

captures = {}


def plan(source, relative):
    relative_path = PurePosixPath(relative)
    assert not relative_path.is_absolute() and ".." not in relative_path.parts
    assert ":" not in relative and "\\" not in relative
    assert source.resolve().is_relative_to(FILES.resolve()), source
    assert source.is_file() and relative not in captures, (source, relative)
    assert source.suffix not in {".jsonl", ".html", ".htm", ".png", ".zip", ".stderr"}
    data = source.read_bytes()
    assert not re.search(rb"(?:ghp_[A-Za-z0-9]{36}|github_pat_[A-Za-z0-9_]{30,})", data), relative
    if source.suffix in {".txt", ".json", ".md"}:
        assert not any(marker in data for marker in (
            b"<environment_context>", b"<system_reminder>", b"<developer>",
        )), relative
    captures[relative] = (source, data)


reports = []
runs = FILES / "b190-review-runs"
for name in MODELS:
    trace = read(runs / f"{name}-initial-trace.json")
    assert trace["snapshot"] == INITIAL
    assert trace["requestedModel"] == MODELS[name]
    assert trace["dispatchModels"] == trace["responseModels"] == [MODELS[name]]
    assert len(trace["completeSharedArticlesVerified"]) == 28
    assert trace["sharedArticlesWithoutExactFullReturn"] == []
    assert trace["maxConcurrentToolCalls"] == trace["maxToolRequestsPerResponse"] == (
        3 if name == "claude" else 1)
for path in sorted(runs.glob("*.md")):
    prefix = path.stem
    name = prefix.split("-")[0]
    record_path = runs / (prefix + ("-trace.json" if (runs / (prefix + "-trace.json")).exists()
                                  else "-receipt.json"))
    record = read(record_path)
    if "reportSha256" in record:
        assert sha(path.read_bytes()) == record["reportSha256"], prefix
    else:
        assert prefix == "claude-authorized"
    assert sha((runs / (prefix + ".jsonl")).read_bytes()) == record["logSha256"], prefix
    assert record["responseModels"] == record["dispatchModels"] == [MODELS[name]]
    if prefix == "claude-followup":
        assert len(record["confirmationFilesVerified"]) == 22
        assert not record["confirmationFilesWithoutExactFullReturn"]
        assert record["maxConcurrentToolCalls"] == record["maxToolRequestsPerResponse"] == 1
    if prefix.endswith("-allowlisted"):
        assert len(record["successfulCompleteFiles"]) == (4 if name == "claude" else 75)
        assert record["maxConcurrentToolCalls"] == record["maxToolRequestsPerResponse"] == 1
    reports.append({
        "report": "reports/" + path.name, "sha256": sha(path.read_bytes()),
        "snapshot": record["snapshot"], "responseModel": MODELS[name],
        "facet": FACETS[name], "stage": prefix,
        "acceptedScope": {
            "claude-followup": "Full serial af2 replay; later e8 residual and c825 delta are separate.",
            "claude-allowlisted": "Bounded e8 residual correctness confirmation.",
            "gpt-allowlisted": "Full e8 consistency/quiz confirmation; c825 resolves its later color finding.",
        }.get(prefix, "Historical initial or failed attempt; see reconciliation, not independent final approval."),
    })
for path in sorted(runs.iterdir()):
    if path.suffix == ".md" or path.name.endswith(("-trace.json", "-receipt.json")):
        plan(path, "reports/" + path.name)

for path in sorted((FILES / "b190-postreview-runs-c825cd88c7d7").iterdir()):
    if path.suffix == ".md" or path.name.endswith("-receipt.json"):
        plan(path, "reports/postreview-cli/" + path.name)
        if path.suffix == ".md":
            reports.append({
                "report": "reports/postreview-cli/" + path.name,
                "sha256": sha(path.read_bytes()), "snapshot": REVIEW,
                "responseModel": MODELS["claude"], "facet": FACETS["claude"],
                "stage": "unsuccessful CLI access attempt",
                "acceptedScope": "None; no approval is inferred from process exit zero.",
            })

app = FILES / "b190-app-review-runs"
app_log_captures = []
for name, model in MODELS.items():
    receipt = read(app / f"{name}-app-audited-receipt.json")
    assert receipt["snapshot"] == REVIEW
    assert receipt["selectedModel"] == model
    assert set(receipt["responseModelCounts"]) == {model}
    assert receipt["maxToolCallsPerResponse"] == 1 and receipt["toolsNonOverlapping"]
    assert len(receipt["views"]) == {"claude": 13, "gpt": 12, "grok": 37}[name]
    assert len(receipt["coverage"]) == (35 if name == "grok" else 11)
    assert all(row["completeRequiredTextVerified"] for row in receipt["coverage"])
    raw = (FILES.parent.parent / receipt["sessionId"] / "events.jsonl").read_bytes()
    digest, length, found = hashlib.sha256(), 0, False
    for line in raw.splitlines(keepends=True):
        digest.update(line)
        length += len(line)
        if digest.hexdigest() == receipt["sourceEventLogSha256"]:
            found = True
            break
    assert found, ("Captured event-log prefix changed", name)
    app_log_captures.append({
        "reviewer": name, "captureSha256": receipt["sourceEventLogSha256"],
        "captureBytes": length, "currentBytes": len(raw), "currentSha256": sha(raw),
        "capturedPrefixPreserved": True,
    })
    for report in receipt["reports"]:
        data = (app / report["file"]).read_bytes()
        assert sha(data) == report["sha256"]
        final = report["file"] == {
            "claude": "claude-confirmation-2.md", "gpt": "gpt-confirmation-1.md",
            "grok": "grok-confirmation-1.md",
        }[name]
        reports.append({
            "report": "reports/app/" + report["file"], "sha256": report["sha256"],
            "snapshot": REVIEW, "responseModel": model, "facet": FACETS[name],
            "stage": "fresh App replacement",
            "acceptedScope": (
                "All 42 articles plus c825 delta." if name == "grok"
                else "Direct c825 color-exclusion delta only."
            ) if final else "Probe or superseded report; retained, not final approval.",
        })
for path in sorted(app.iterdir()):
    assert path.suffix in {".md", ".json"}, path
    plan(path, "reports/app/" + path.name)
save(FILES / "b190-app-log-capture-prefixes.json", app_log_captures)

for directory, inventory_name, destination in (
    ("b190-packet-b5c7955c2f38-v2", "inventory.json", "packet"),
    ("b190-packet-b5c7955c2f38-v2", "confirmation-inventory.json", "first-confirmation-packet"),
    ("b190-final-packet-e8b355ee6173", "confirmation-inventory.json", "confirmation-packet"),
    ("b190-postreview-packet-c825cd88c7d7", "inventory.json", "postreview-packet"),
):
    source = FILES / directory
    inventory = read(source / inventory_name)
    for name, record in inventory.get("files", inventory).items():
        payload = (source / name).read_bytes()
        assert len(payload) == record["bytes"] and sha(payload) == record["sha256"]
        plan(source / name, destination + "/" + name)
    plan(source / inventory_name, destination + "/" + inventory_name)
for directory, destination in (
    ("b190-packet-b5c7955c2f38-v2", "first-confirmation-packet"),
    ("b190-final-packet-e8b355ee6173", "confirmation-packet"),
):
    for path in sorted((FILES / directory).glob("*task.txt")):
        plan(path, destination + "/" + path.name)

directories = [
    "b190-review-evidence", "b190-author-draft-initial",
    "b190-author-draft-first-correction", "b190-confirmation-build-incomplete",
] + sorted(p.name for p in FILES.glob("b190-gates-*") if p.is_dir())
for name in directories:
    directory = FILES / name
    assert directory.is_dir(), name
    for path in sorted(directory.rglob("*")):
        if path.is_file():
            plan(path, "author/" + name + "/" + path.relative_to(directory).as_posix())
excluded = {
    "b190-issue-refresh.json", "b190-reconciliation.md",
    "b190_allowlisted_review.py", "b190_allowlisted_serial_review.py",
    "b190_authorized_review.py",
}
for path in sorted(FILES.glob("b190*")):
    if path.is_file() and path.name not in excluded:
        assert path.suffix in {".py", ".json", ".txt", ".kt", ".md"}, path
        plan(path, "author/" + path.name)
for name in ("b171_publish.py", "b188_ci_run.py", "b171_manifest_evidence.py",
             "b173_meaning_regressions.py"):
    plan(FILES / name, "author/" + name)

identity = (
    "Blind initial Claude correctness, GPT consistency/quiz safety and Grok comprehensibility "
    "reviews shared all28 new articles; each included scoped coverage. CLI request, dispatch "
    "and response families verified as claude-sonnet-5.5, gpt-6.2-sol and grok-4.7. "
    "Initial Claude's max3 concurrent calls remain noncompliant. A complete serial22-payload "
    "af2 correctness replay plus4 e8 residual payloads replaces that process evidence; GPT "
    "returned75 complete e8 payloads. Fresh Desktop App replacements then confirmed the c825 "
    "delta for correctness and quiz safety, and the full42-article scope for comprehension. "
    "App selected/response families verified independently; no separate App dispatch claim. "
    "Their13/12/37 views and19/14/39 response records have max1 tool request per response; "
    "Grok's truncated external return is completed by its later range. Originals, superseded "
    "reports and failed access attempts are retained. The successful probe exercised no "
    "approval dialog. Source delivery, hashes and model identity do not prove comprehension, "
    "native-speaker, native/device, arbitrary-pool or whole-set acceptance."
)
reconciliation = (FILES / "b190-reconciliation.md").read_bytes()
OUT.mkdir(parents=True)
captured = {}
for relative, (source, data) in captures.items():
    target = OUT / relative
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(data)
    assert source.read_bytes() == data, ("Original changed during capture", source)
    captured[relative] = {"bytes": len(data), "sha256": sha(data)}
(OUT / "reconciliation.md").write_bytes(reconciliation)
ledger["integration"] = {key: value for key, value in integration.items()
                         if key not in {"reviewedPaths", "limits"}}
save(OUT / "provenance.json", {
    "batch": 190, "base": ledger["baseCommit"], "selectionBase": ledger["selectionBase"],
    "initialSnapshot": INITIAL, "reviewedSnapshot": REVIEW, "integratedSnapshot": HEAD,
    "reports": reports, "reviewIdentity": identity, "integration": ledger["integration"],
    "reconciliation": "reconciliation.md", "reconciliationSha256": sha(reconciliation),
    "teachingDiffSha256": sha(git("diff", INITIAL, REVIEW, "--", "words", "kanji")),
    "appLogCapturePrefixes": app_log_captures,
    "limits": acceptance["limits"],
})
save(OUT / "capture-inventory.json", {
    "snapshot": REVIEW, "files": captured,
    "purpose": "Owner-authorized normal closure archive after in-place reviews finished. Original bytes, reports and line endings are preserved; copies were not reviewer access workarounds.",
})
ledger.update(status="review closed; publication pending", initialSnapshot=INITIAL,
              reviewedSnapshot=REVIEW, integratedSnapshot=HEAD,
              reviewClosure="../n1-reviews/batch-190-closure/provenance.json")
ledger["accounting"].update(reviewClosedPendingRecordsWithCards=928, localUnreviewedDrafts=0)
assert ledger["accounting"]["publishedPendingRecordsWithCards"] == 918
assert ledger["accounting"]["undelivered"] == 310 and not ledger["runtimePublished"]
ledger["finalCandidateChecks"] = {
    "snapshot": HEAD, "reviewedRuntimeSnapshot": REVIEW,
    "contentVersion": manifest["contentVersion"], "contentValidatorErrors": 0,
    "batchAudit": "passed", "indexedPackageCheckPassed": True,
    "exactCommittedRuntimeHashesVerified": 10880,
    "cardScopedOfferedReadings": 14, "selectedReadingRows": 14,
    "readingDispositions": 25, "dictionaryFamilies": 177,
    "legacyLint": "Raw combined40 errors/53 warnings, not green. Exact base26/55; reused candidate26/52 after three metadata-reference warnings are removed. New cards add14 obsolete-schema diagnostics and one source-verified alternate-primary-array warning.",
    "readingOptions": "One raw conservative fallback-onlyサイ diagnostic; the deficit-aware reconciliation fills three curated slots in all8 outcomes of26 named pools. This is not a raw pass or arbitrary-pool/native certification.",
    "selectorChanges": "Only quiz_exclusions changed for藩主,衰える,褐色 relative to the original review. The c825 delta adds only紺 to褐色; all body prose and other selector inputs are unchanged from e8.",
    "manifestDelta": {"additions": 38, "modifications": 14, "removals": 0},
    "evidence": "docs/n1-reviews/batch-190-closure/author",
}
ledger["wordQuizAudit"]["evidence"] = (
    "Source-backed direct protections preserve45 word pairs and all prior edges. "
    "The complete e8 review covered49 label targets and1224 actual labels, including "
    "samples outside the printed cutoff. Separate initial/corrected corpus proofs cover "
    "藩主/諸侯 and衰える/しぼむ; the c825 proof covers褐色/紺 in both target roles "
    "and full/partial pools. Each c825 pool has400 total draws across two targets and "
    "two snapshots, not400 per direction. Corrected forbidden hits are zero and the "
    "partial pool retains two wrong choices. The current initial meaning prompt has no "
    "inline reading cue; optional reading help does not disambiguate it automatically. "
    "The18-target word-reading proof and reverse checks retain their own bound snapshots. "
    "These are bounded source-equivalent ports, not unrestricted substitution, native "
    "Android, arbitrary-pool or device certification."
)
corrections = ledger["sources"]["reviewCorrections"]
corrections["status"] = "Review closed with original serial replay/confirmations and disclosed fresh App replacement confirmations; publication pending."
corrections["coverageDisposition"] = (
    "GPT withdrew the format-defect finding after reading the complete existing "
    "qualified-source-only contract. Eight specifically disputed written uses remain "
    "unverified and unpracticed. No invented example, removed metadata or policy exception."
)
corrections["meaningSafety"] = corrections["meaningSafety"].replace(
    "shows its written form without the reading",
    "initially shows its written form without an inline reading cue; optional reading help may reveal the reading on request",
)
corrections["reviewProcess"] = identity
corrections["limits"] = (
    "Editorial closure, not native/device or unrestricted-pool acceptance. Optional "
    "expansion is not a defect quota. Raw lint and the conservativeサイ diagnostic retain "
    "their separate evidence-based dispositions; no failed read is counted as a review."
)
post = corrections["postReviewConfirmation"]
post["promptEvidence"]["observation"] = (
    "The initial Japanese-to-English question renders the written word via wordKanjiText, "
    "not an inline reading. A separate reading-help control can be available when help "
    "and a callback are supplied; its population for this word was not established here. "
    "Optional access does not disambiguate the initial bare spelling."
)
post["status"] = "Resolved at c825 by the direct guard and the in-place App replacement correctness/quiz confirmations; comprehension also confirmed the unchanged prose."
corrections["confirmation"] = {
    "snapshot": REVIEW, "reports": "../n1-reviews/batch-190-closure/reports",
    "status": "No actionable defect remains in the assigned facets. Original reviews, full serial replay, e8 confirmations and fresh App replacements are distinguished in provenance; failed and superseded attempts remain preserved.",
}
ledger["limits"] = acceptance["limits"]
save(LEDGER, ledger)
print(json.dumps({
    "reviewedSnapshot": REVIEW, "preClosureHead": HEAD, "reports": len(reports),
    "capturedFiles": len(captured), "capturedBytes": sum(r["bytes"] for r in captured.values()),
    "runtimePublished": False, "publishedAdditions": 918,
    "reviewClosedWithCards": 928, "undelivered": 310, "notStarted": 300,
}, ensure_ascii=True))
