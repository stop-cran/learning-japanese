"""Archive B191 only after the remaining independent semantic review is closed."""
from pathlib import Path, PurePosixPath
import hashlib
import json
import re
import subprocess

ROOT = Path.cwd()
FILES = Path(__file__).parent
OUT = ROOT / "docs/n1-reviews/batch-191-closure"
LEDGER = ROOT / "docs/n1-sources/batch-191-progress.json"
INITIAL = "fca8ad2e48d4a892fa5272d3510eb670d62a1e45"
FIRST_CORRECTION = "6addb7535f4eed4299e389316620d6cf31bc8fec"
REVIEW = "51515e9e48ed152f025eb3b07f7d7057a01b2db1"
MODELS = {"claude": "claude-sonnet-5.5", "gpt": "gpt-6.2-sol", "grok": "grok-4.7"}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def read(path):
    return json.loads(path.read_bytes())


def save(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")


def git(*args):
    return subprocess.check_output(
        ["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false", *args], cwd=ROOT)


acceptance = read(FILES / "b191-acceptance.json")
state = read(FILES / "b191-app-review-state.json")
panel = read(FILES / "b191-panel-state.json")
ledger = read(LEDGER)
assert acceptance["snapshot"] == acceptance["preClosureHead"] == REVIEW
assert acceptance["actionableUnresolved"] == acceptance["consequentialUnverified"] == []
assert acceptance["normalArchivalAuthorized"] and acceptance["acceptedReviewers"] == list(MODELS)
assert not OUT.exists() and not git("status", "--porcelain").strip()
assert git("rev-parse", "HEAD").decode().strip() == REVIEW
assert git("rev-parse", "origin/main").decode().strip() == ledger["baseCommit"]
assert git("rev-parse", REVIEW + "^").decode().strip() == FIRST_CORRECTION
assert git("rev-parse", FIRST_CORRECTION + "^").decode().strip() == INITIAL
assert not ledger["runtimePublished"]
assert set(git("diff", "--name-only", INITIAL, REVIEW).decode().splitlines()) == {
    "kanji/朗.md", "words/託す.md", "manifest.json", "docs/n1-sources/batch-191-progress.json",
    "words/襲う.md", "words/胸襟.md", "docs/n1-sources/batch-191-jmdict-selection.json",
    "docs/n1-sources/batch-191-jmdict.xml",
}

gate_sets = {
    "b191-gates-semantic-correction": {
        "audit": 0, "quiz_safety": 0, "reading_exposure": 0, "reading_options": 0,
        "lint": 1, "meta_scan": 0, "word_quiz": 0, "budget": 0, "grammar": 0,
    },
}
for directory, expected in gate_sets.items():
    assert read(FILES / directory / "results.json") == expected
audit = read(FILES / "b191-gates-semantic-correction/audit.txt")
assert audit["manifestFresh"] and audit["exactBaseRuntimePreservedOutsideRecordedChanges"]
assert [audit[key] for key in (
    "draftKanji", "newWords", "changedReusedArticles", "requiredReciprocalPairs",
    "readingDispositions", "curatedOfferedKeys", "sourceOnlyOfferedKeys", "dictionaryFamilies",
)] == [10, 17, 18, 35, 24, 15, 0, 175]
manifest = read(FILES / ("b191-manifest-" + REVIEW[:12] + ".json"))
assert manifest["snapshot"] == REVIEW and manifest["verifiedRuntimeHashes"] == 10917
assert not manifest["missingOrMismatchedRuntimePaths"]
assert manifest["contentVersion"] == audit["contentVersion"] == "a02c8e8048d0ca6c"
assert sha(git("show", REVIEW + ":manifest.json")) == manifest["manifestSha256"]
proof = read(FILES / "b191-local-proofs.json")
assert len(proof["newArticleLintErrors"]) == 17
assert len(proof["newArticleLintWarnings"]) == len(proof["verifiedLegacyAliasWarnings"]) == 1
assert {stage: [len(proof["preExistingLint"][stage][kind]) for kind in ("errors", "warnings")]
        for stage in ("base", "draft")} == {"base": [14, 57], "draft": [14, 52]}
assert "0 error(s)" in (FILES / "b191-semantic-correction-validation.txt").read_text("utf-8-sig")
tests = (FILES / "b191-semantic-correction-tests.txt").read_text("utf-8-sig")
assert re.search(r"Ran 488 tests in ", tests) and "\nOK" in tests
packages = (FILES / "b191-semantic-correction-packages.txt").read_text("utf-8-sig")
assert f"commit {REVIEW} contentVersion {manifest['contentVersion']}" in packages
assert "total 10918 files, 38577668 compressed" in packages
assert (FILES / "b191-gates-semantic-correction/lint.txt").read_bytes() == (
    FILES / "b191-gates-review-correction-remaining/lint.txt").read_bytes()

captures = {}


def plan(source, relative):
    dest = PurePosixPath(relative)
    assert not dest.is_absolute() and ".." not in dest.parts and ":" not in relative
    assert "\\" not in relative and relative not in captures
    assert source.resolve().is_relative_to(FILES.resolve()) and source.is_file()
    assert source.suffix in {".json", ".txt", ".md", ".py", ".kt", ".xml", ".svg", ".diff"}, source
    data = source.read_bytes()
    assert not re.search(rb"(?:ghp_[A-Za-z0-9]{36}|github_pat_[A-Za-z0-9_]{30,})", data)
    assert not any(b"<" + name + b">" in data for name in (
        b"environment_context", b"system_reminder", b"developer",
    )), relative
    captures[relative] = (source, data)


reports, log_prefixes = {}, []
runs = FILES / "b191-review-runs"
for receipt_path in sorted(runs.glob("*-receipt.json")):
    receipt = read(receipt_path)
    family = receipt_path.name.split("-")[0]
    assert set(receipt["responseModelCounts"]) == {MODELS[family]}
    assert receipt["maxToolCallsPerResponse"] == 1 and not receipt["overlappingToolCalls"]
    if receipt_path.name == "gpt-semantic-initial-receipt.json":
        assert receipt["partialArchiveExplicitlyAllowed"]
        assert not receipt["requiredPayloadDeliveryComplete"]
    else:
        assert not receipt["missingCommonPayloadLines"]
    raw = (FILES.parent.parent / receipt["sessionId"] / "events.jsonl").read_bytes()
    assert sha(raw[:receipt["sourceEventLogBytes"]]) == receipt["sourceEventLogSha256"]
    log_prefixes.append({
        "receipt": receipt_path.name, "sessionId": receipt["sessionId"],
        "captureBytes": receipt["sourceEventLogBytes"],
        "captureSha256": receipt["sourceEventLogSha256"], "capturedPrefixPreserved": True,
    })
    for report in receipt["reports"]:
        data = (runs / report["file"]).read_bytes()
        assert sha(data) == report["sha256"]
        record = {
            "report": "reports/" + report["file"], "sha256": report["sha256"],
            "snapshot": receipt["snapshot"], "responseModel": MODELS[family],
            "facet": receipt["facet"],
            "acceptedScope": acceptance["reportDispositions"][report["file"]],
        }
        if report["file"] in reports:
            assert reports[report["file"]]["sha256"] == record["sha256"]
        else:
            reports[report["file"]] = record
    plan(receipt_path, "reports/" + receipt_path.name)
assert set(reports) == set(acceptance["reportDispositions"])
for name in reports:
    plan(runs / name, "reports/" + name)
final = read(runs / "gpt-semantic-confirmation-receipt.json")
assert final["snapshot"] == REVIEW and final["requiredPayloadDeliveryComplete"]
assert final["extendsReceipt"] == "gpt-semantic-addendum-receipt.json"
assert set(final["requiredPacketPayloads"]) == set(read(
    FILES / ("b191-semantic-confirmation-" + REVIEW[:12]) / "inventory.json"))
assert final["deliveryScope"] == state["reviewers"]["gpt-semantic"]["confirmation"]["deliveryScope"]

packets = {
    "b191-packet-fca8ad2e48d4": "packet",
    "b191-semantic-fca8ad2e48d4": "semantic",
    "b191-semantic-delta-6addb7535f4e": "semantic-correction",
    "b191-confirmation-6addb7535f4e": "comprehension-confirmation",
    "b191-seven-6addb7535f4e": "semantic-seven",
    "b191-semantic-confirmation-51515e9e48ed": "semantic-final-confirmation",
}
for directory, destination in packets.items():
    inventory = read(FILES / directory / "inventory.json")
    for name, metadata in inventory.get("payloads", inventory).items():
        data = (FILES / directory / name).read_bytes()
        assert len(data) == metadata["bytes"] and sha(data) == metadata["sha256"], name
        plan(FILES / directory / name, destination + "/" + name)
    plan(FILES / directory / "inventory.json", destination + "/inventory.json")
for directory in (
    "b191-evidence", "b191-author-draft-initial", "b191-author-draft-first-correction",
    "b191-gates-initial", "b191-gates-corrected", *gate_sets,
    "b191-gates-review-correction", "b191-gates-review-correction-remaining",
    "b191-document-checks-initial", "b191-document-checks-corrected",
    "b191-document-checks-review-correction", "b191-readability-baseline",
):
    for source in sorted((FILES / directory).rglob("*")):
        if source.is_file():
            plan(source, "author/" + directory + "/" + source.relative_to(FILES / directory).as_posix())
for directory in ("b191-render-final", "b191-render-review-correction", "b191-scroll-review-correction"):
    plan(FILES / directory / "results.json", "author/" + directory + "/results.json")
excluded = {"b191-reconciliation.md", "b191-semantic-partial-audit-summary.json"}
for source in sorted(FILES.glob("b191*")):
    if source.is_file() and source.name not in excluded:
        plan(source, "author/" + source.name)
for name in ("b171_manifest_evidence.py", "b188_ci_run.py", "b171_legacy_check.py"):
    plan(FILES / name, "author/" + name)

runtime = ["kanji", "words", "articles", "strokes", "manifest.json"]
reviewed_paths = git("diff", "--name-only", ledger["baseCommit"], REVIEW, "--",
                     *runtime, "docs/n1-sources").decode().splitlines()
reviewed_paths.remove("docs/n1-sources/batch-191-progress.json")
integration = {
    "reviewedSnapshot": REVIEW, "integratedSnapshot": REVIEW, "merged": False,
    "upstream": ledger["baseCommit"], "selectionBase": ledger["selectionBase"],
    "reviewedPaths": reviewed_paths, "reviewedPathsUnchanged": True,
    "limits": "No integration merge was necessary; publication must recheck the live base.",
}
reconciliation = (FILES / "b191-reconciliation.md").read_bytes()
assert len(reconciliation) > 1000
assert ledger["accounting"]["publishedPendingRecordsWithCards"] == 928
assert ledger["accounting"]["undelivered"] == 300

OUT.mkdir(parents=True)
captured = {}
for relative, (source, data) in captures.items():
    target = OUT / relative
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(data)
    assert source.read_bytes() == data
    captured[relative] = {"bytes": len(data), "sha256": sha(data)}
save(OUT / "author/b191-integration-evidence.json", integration)
(OUT / "reconciliation.md").write_bytes(reconciliation)
ledger["integration"] = {key: value for key, value in integration.items()
                         if key not in {"reviewedPaths", "limits"}}
save(OUT / "provenance.json", {
    "batch": 191, "base": ledger["baseCommit"], "selectionBase": ledger["selectionBase"],
    "initialSnapshot": INITIAL, "reviewedSnapshot": REVIEW, "integratedSnapshot": REVIEW,
    "reports": list(reports.values()), "reviewIdentity": acceptance["reviewIdentity"],
    "integration": ledger["integration"], "reconciliation": "reconciliation.md",
    "reconciliationSha256": sha(reconciliation),
    "teachingDiffSha256": sha(git("diff", INITIAL, REVIEW, "--", "words", "kanji")),
    "appLogCapturePrefixes": log_prefixes, "limits": acceptance["limits"],
})
save(OUT / "capture-inventory.json", {
    "snapshot": REVIEW, "files": captured,
    "purpose": "Normal post-review closure archive. Original report and payload bytes are preserved; raw private App event logs, HTML and screenshots are not copied.",
})
ledger.update(status="review closed; publication pending", initialSnapshot=INITIAL,
              reviewedSnapshot=REVIEW, integratedSnapshot=REVIEW,
              reviewClosure="../n1-reviews/batch-191-closure/provenance.json")
ledger["accounting"].update(reviewClosedPendingRecordsWithCards=938, localUnreviewedDrafts=0)
ledger["finalCandidateChecks"] = {
    "snapshot": REVIEW, "contentVersion": manifest["contentVersion"],
    "contentValidatorErrors": 0, "contentToolTestsPassed": 488,
    "batchAudit": "passed", "indexedPackageCheckPassed": True,
    "exactCommittedRuntimeHashesVerified": 10917,
    "cardScopedOfferedReadings": 15, "readingDispositions": 24, "dictionaryFamilies": 175,
    "legacyLint": "Raw 31 errors/53 warnings, not green. Exact base 14/57; reused candidate 14/52. The 17 new errors concern the obsolete structure/phonetic schema; the one new warning is the verified 褒める alternate mapping on the kana-primary ほめる card.",
    "manifestDelta": {"additions": 37, "modifications": 18, "removals": 0},
    "evidence": "docs/n1-reviews/batch-191-closure/author",
}
ledger["sources"]["reviewClosure"] = {
    "snapshot": REVIEW, "reviewIdentity": acceptance["reviewIdentity"],
    "reports": "../n1-reviews/batch-191-closure/reports",
    "status": "All four established learner-content findings resolved; bounded assigned facets closed.",
    "corrections": [
        "Added only the direct 託す/送る exclusion; body, identity and reading unchanged.",
        "Clarified 朗's selected ほが.らか versus linked but unselected ロウ; metadata unchanged.",
        "Added direct 襲う/叩く and 襲う/突く exclusions; teaching body, identity and reading unchanged.",
        "Added the direct 胸襟/気 exclusion; teaching body, identity and reading unchanged.",
    ],
    "partialReportsPreserved": True,
}
ledger["limits"] = acceptance["limits"]
ledger["sources"]["semanticReviewCorrection"]["status"] = (
    "Resolved by the original semantic reviewer on the exact signed correction; original reports and red/green evidence preserved."
)
save(LEDGER, ledger)
print(json.dumps({
    "snapshot": REVIEW, "reports": len(reports), "capturedFiles": len(captured),
    "capturedBytes": sum(row["bytes"] for row in captured.values()),
    "runtimePublished": False, "publishedAdditions": 928,
    "reviewClosedWithCards": 938, "undelivered": 300, "notStarted": 290,
}, ensure_ascii=True))
