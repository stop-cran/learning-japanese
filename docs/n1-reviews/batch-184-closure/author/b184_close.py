"""Archive B184 only after serial replay, reconciliation and integration."""
import hashlib
import json
import subprocess
from pathlib import Path

from b171_panel import PROFILES

root = Path.cwd()
files = Path(__file__).parent
state = json.loads((files / "b184-panel-state.json").read_bytes())
runs = files / "b184-review-runs"
packet = Path(state["packet"])
out = root / "docs/n1-reviews/batch-184-closure"
ledger_path = root / "docs/n1-sources/batch-184-progress.json"
ledger = json.loads(ledger_path.read_bytes())
acceptance = json.loads((files / "b184-acceptance.json").read_bytes())
integration = json.loads((files / "b184-integration-evidence.json").read_bytes())
review = (runs / "followup-snapshot").read_text("ascii").strip()
assert acceptance["snapshot"] == review and acceptance["actionableUnresolved"] == []
assert acceptance["acceptedReviewers"] == list(PROFILES)
assert acceptance["serialCorrectnessReplayAccepted"]
assert integration["reviewedSnapshot"] == review and not integration["merged"]
assert integration["upstream"] == ledger["baseCommit"]
assert not out.exists()
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == review
assert not subprocess.check_output(
    ["git", "-c", "core.longpaths=true", "status", "--porcelain"]).strip()
captured = {}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def preserve(source, destination):
    data = source.read_bytes()
    assert not destination.exists(), destination
    destination.parent.mkdir(exist_ok=True, parents=True)
    destination.write_bytes(data)
    captured[destination.relative_to(out).as_posix()] = {
        "bytes": len(data), "sha256": sha(data)}


def save(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")


rows, last = [], ""
for stage, snapshot in (("initial", state["snapshot"]), ("followup", review)):
    for name, (model, facet) in PROFILES.items():
        trace = json.loads((runs / f"{name}-{stage}-trace.json").read_bytes())
        assert trace["snapshot"] == snapshot and trace["requestedModel"] == model
        assert trace["dispatchModels"] == trace["responseModels"] == [model]
        assert last < trace["firstCall"] <= trace["lastEvent"]
        last = trace["lastEvent"]
        deviated = stage == "initial" and name == "claude"
        expected = 3 if deviated else 1
        assert trace["maxConcurrentToolCalls"] == trace["maxToolRequestsPerResponse"] == expected
        if stage == "initial":
            assert len(trace["completeSharedArticlesVerified"]) == 27
        else:
            assert not trace["confirmationFilesWithoutExactFullReturn"]
        assert sha((runs / f"{name}-{stage}.jsonl").read_bytes()) == trace["logSha256"]
        assert sha((runs / f"{name}-{stage}.md").read_bytes()) == trace["reportSha256"]
        for suffix in (".md", "-trace.json", "-receipt.json"):
            preserve(runs / f"{name}-{stage}{suffix}", out / "reports" / f"{name}-{stage}{suffix}")
        rows.append({
            "stage": stage, "snapshot": snapshot, "facet": facet, "responseModel": model,
            "dispatchModels": trace["dispatchModels"], "firstCall": trace["firstCall"],
            "finished": last, "assistantResponses": trace["responses"],
            "maxConcurrentToolCalls": trace["maxConcurrentToolCalls"],
            "maxToolRequestsPerResponse": trace["maxToolRequestsPerResponse"],
            "serialityCompliant": not deviated,
            "serialityDisposition": (
                "Initial violation retained; a complete serial correctness replay was required and accepted."
                if deviated else "Trace verified one tool call per response and at most one active call."),
            "unsuccessfulToolCalls": trace["unsuccessfulToolCalls"],
            "report": f"reports/{name}-{stage}.md", "sha256": trace["reportSha256"],
            "trace": f"reports/{name}-{stage}-trace.json", "rawLogSha256": trace["logSha256"],
        })
for inventory_name, folder in (("inventory.json", "packet"),
                               ("confirmation-inventory.json", "confirmation-packet")):
    inventory = json.loads((packet / inventory_name).read_bytes())
    inventory = inventory["files"] if "files" in inventory else inventory
    for name, record in inventory.items():
        source = packet / name
        assert sha(source.read_bytes()) == record["sha256"]
        assert source.stat().st_size == record["bytes"]
        preserve(source, out / folder / name)
    preserve(packet / inventory_name, out / folder / inventory_name)
for name in PROFILES:
    preserve(packet / f"{name}-followup-task.txt",
             out / "confirmation-packet" / f"{name}-followup-task.txt")
for directory in (
    "b184-before-author-corrections", "b184-before-review-corrections",
    "b184-review-evidence", "b184-confirmation-build-incomplete",
    "b184-gates-confirmation-core", "b184-gates-confirmation-supplement",
):
    source = files / directory
    assert source.is_dir(), source
    for path in sorted(source.rglob("*")):
        if path.is_file():
            assert path.suffix not in (".jsonl", ".html")
            preserve(path, out / "author" / directory / path.relative_to(source))
names = [
    "b184-acceptance.json", "b184-integration-evidence.json",
    "b184-local-proofs.json", "b184-reverse-kanji.json", "b184-word-reading-proof.json",
    "b184-meaning-regressions.json", "b184-kanji-meaning-proof.json",
    "b184-meaning-label-dossier.json", "b184-meaning-delta.json",
    "b184-sulfur-regression.json", "b184-native-source.json",
    f"b184-manifest-{review[:12]}.json", f"b184-package-check-{review[:12]}.txt",
    "b184_proofs.py", "b184_option_dossier.py", "b184_sync_review.py",
    "b184_review_sources.py", "b184_source_clauses.py", "b184_meaning_delta.py",
    "b184_confirmation.py", "b184_serial_followup.py", "b184_panel.py", "b184_trace.py",
    "b184_integration.py", "b184_publish.py", "b184_close.py",
    "b184_sulfur_regression.py", "b184_native.py", "b184_gates.py",
    "b184_author_checkpoint.py", "b184_content.py", "b184_render.py", "b184_prepare.py",
    "b184-native-Words.kt", "b184-native-QuizBuilder.kt", "b184-native-KanjiReadings.kt",
    "b183_proofs.py", "b183_option_dossier.py", "b183_native.py", "b182_native.py",
    "b173_local_proofs.py", "b180_reverse_kanji.py", "b171_reverse_kanji.py",
    "b181_word_reading_proof.py", "b173_word_reading_proof.py",
    "b181_meaning_regressions.py", "b176_meaning_regressions.py", "b173_meaning_regressions.py",
    "b181_kanji_meaning_proof.py", "b181_manifest_evidence.py", "b171_manifest_evidence.py",
    "b180_freeze.py", "b181_panel.py", "b171_panel.py",
    "b183_trace.py", "b182_trace.py", "b179_trace.py", "b177_trace.py", "b171_trace.py",
    "b175_integration.py", "b181_publish.py", "b171_publish.py",
]
for name in names:
    preserve(files / name, out / "author" / name)
(out / "reconciliation.md").write_bytes((files / "b184-reconciliation.md").read_bytes())
identity = (
    "Verified request/dispatch/response families: claude-sonnet-5.5 correctness, "
    "gpt-6.2-sol consistency and quiz safety, grok-4.7 comprehensibility; all include scoped coverage. "
    "Three blind initial reviews and three original-reviewer confirmations. Reviewer processes were serial; "
    "the initial Claude run violated tool seriality with three denied fetches and is retained as noncompliant. "
    "A complete serial correctness re-check and both other serial confirmations were accepted. "
    "All 27 new articles returned fully in each initial review; every required revised payload returned fully. "
    "Original failures, source attribution and evidence limitations remain explicit."
)
ledger["integration"] = {key: value for key, value in integration.items()
                         if key not in {"reviewedPaths", "incomingPaths", "limits"}}
save(out / "provenance.json", {
    "batch": 184, "base": ledger["baseCommit"], "selectionBase": ledger["selectionBase"],
    "initialSnapshot": state["snapshot"], "reviewedSnapshot": review,
    "integratedSnapshot": review, "reports": rows, "reviewIdentity": identity,
    "serialCorrectnessReplayAccepted": True,
    "reconciliation": "reconciliation.md",
    "reconciliationSha256": sha((out / "reconciliation.md").read_bytes()),
    "teachingDiffSha256": sha(subprocess.check_output(
        ["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false",
         "diff", state["snapshot"], review, "--", "words", "kanji"])),
    "integration": ledger["integration"],
    "limits": "Original reports, exact traces and packet hashes do not prove comprehension. Supplied dictionary clauses and bounded ports are not native-speaker, device, arbitrary-pool or whole-set acceptance. Publication receipts are separate.",
})
save(out / "capture-inventory.json", {
    "snapshot": review, "files": captured,
    "purpose": "Preserve reports, source packets and author evidence byte-for-byte, including original line endings and whitespace. Newly authored records retain the normal whitespace check.",
})
proof = json.loads((files / "b184-local-proofs.json").read_bytes())
assert not proof["newArticleLintErrors"] and not proof["newArticleLintWarnings"]
assert len(proof["preExistingLint"]["draft"]["errors"]) == 9
assert len(proof["preExistingLint"]["draft"]["warnings"]) == 72
manifest = json.loads((files / f"b184-manifest-{review[:12]}.json").read_bytes())
assert manifest["snapshot"] == review and manifest["verifiedRuntimeHashes"] == 10650
ledger.update(status="review closed; publication pending", initialSnapshot=state["snapshot"],
              reviewedSnapshot=review, integratedSnapshot=review,
              reviewClosure="../n1-reviews/batch-184-closure/provenance.json")
ledger["accounting"].update(reviewClosedPendingRecordsWithCards=868, localUnreviewedDrafts=0)
ledger["finalCandidateChecks"] = {
    "snapshot": review, "contentVersion": manifest["contentVersion"], "contentValidatorErrors": 0,
    "newArticleLintErrors": 0, "newArticleLintWarnings": 0, "batchAudit": "passed",
    "legacyLint": "Nine unchanged inherited errors and 72 warnings; new-article lint is clean.",
    "readingExposure": "Zero production, Starter or one-holder hits; two latent nondrawable inventory cases.",
    "readingOptions": "Zero problems in the corrected named pools.",
    "cardScopedOfferedReadings": 11, "readingDispositions": 26, "dictionaryFamilies": 225,
    "reverse": "Ten meaning prompts and 40 reading cases; no newly exposed non-name or name-only collision.",
    "indexedPackageCheckPassed": True, "exactCommittedRuntimeHashesVerified": 10650,
    "selectorInputsEqualInitialReview": False,
    "selectorChanges": ledger["sources"]["reviewCorrections"]["selectorHeaderChanges"],
    "evidence": "docs/n1-reviews/batch-184-closure/author",
}
ledger["wordQuizAudit"]["evidence"] = (
    "32 direct word pairs, 12800 full-pool and 6400 partial-pool draws; "
    "17 word-reading targets/1700 draws on the corrected candidate, bound to its manifest and all 5523 word files. "
    "Complete unfiltered label dossier: 47 targets, 4700 additional samples and 2601 distinct labels, "
    "including outside-tier samples. The six-pair actual-initial/corrected regression has 2400 full-pool "
    "and 2400 partial-pool draws with zero corrected forbidden hits. Meaning, reverse and kanji checks "
    "were rerun after the three header changes. The original consistency reviewer inspected every "
    "confirmation payload; bounded ports do not certify arbitrary future pools.")
ledger["sources"]["reviewCorrections"]["state"] = (
    "Confirmed by all three original reviewers, including a complete serial correctness replay; publication pending.")
ledger["sources"]["reviewCorrections"]["confirmation"] = {
    "snapshot": review, "reports": "../n1-reviews/batch-184-closure/reports",
    "status": "Bounded findings and consequential claims reconciled. Initial tool-seriality deviation remains documented; the complete correctness replay was compliant.",
}
ledger["limits"] = [
    "Three independent families and bounded confirmations; no native-speaker, phone, native-selector or whole-set acceptance.",
    "Nine inherited lint errors and 72 warnings remain; new-article lint is clean.",
    "Initial Claude tool seriality failed: three concurrent denied fetches. Its original trace remains noncompliant; a full serial correctness re-check is separately retained and accepted.",
    "Grok made 17 unsuccessful confirmation range requests beyond EOF. All required content nevertheless returned fully or through verified joined ranges; these failures remain in its original trace.",
    "Required confirmation payloads returned completely. Return hashes and ranges prove delivery, not comprehension. Raw logs remain in the session; public traces omit private instructions and proprietary page bodies.",
    "Twenty-one short source records and the university PDF attestation are supplied author evidence, not fresh reviewer retrieval. Attestation is not a frequency ranking; lexical entries do not prove universal historical absence.",
    "The earlier two-state sulfur probe is not a fresh run. Fresh corrected meaning/reverse/kanji checks preceded the exact signed freeze; word-reading, full labels, manifest and packages ran on that commit.",
    "Android #147 is separate; no checked RareHan codepoints occur in the 27 new articles. The user directed adding needed glyphs after all N1 content is complete, not rewriting cards; that work has not started.",
    "Package limits, not legacy aggregate ZIP thresholds, remain the hard delivery gates. Publication receipts are separate.",
]
save(ledger_path, ledger)
print(json.dumps({"reports": len(rows), "reviewedSnapshot": review,
                  "capturedFiles": len(captured), "runtimePublished": False,
                  "publishedAdditions": 858, "remaining": 370}))
