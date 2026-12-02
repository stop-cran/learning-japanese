"""Archive B185 only after actual serial confirmations and reconciliation."""
import hashlib
import json
import subprocess
from pathlib import Path

from b171_panel import PROFILES

root = Path.cwd()
files = Path(__file__).parent
state = json.loads((files / "b185-panel-state.json").read_bytes())
runs = files / "b185-review-runs"
packet = Path(state["packet"])
out = root / "docs/n1-reviews/batch-185-closure"
ledger_path = root / "docs/n1-sources/batch-185-progress.json"
ledger = json.loads(ledger_path.read_bytes())
acceptance = json.loads((files / "b185-acceptance.json").read_bytes())
integration = json.loads((files / "b185-integration-evidence.json").read_bytes())
learner = (runs / "followup-snapshot").read_text("ascii").strip()
review = (runs / "binding-snapshot").read_text("ascii").strip()
assert acceptance["snapshot"] == review and acceptance["actionableUnresolved"] == []
assert acceptance["acceptedReviewers"] == list(PROFILES)
assert acceptance["serialCorrectnessReplayAccepted"]
assert acceptance["consistencyBindingConfirmationAccepted"]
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
stages = (("initial", state["snapshot"], list(PROFILES)),
          ("followup", learner, list(PROFILES)), ("binding", review, ["gpt"]))
for stage, snapshot, names in stages:
    for name in names:
        model, facet = PROFILES[name]
        trace = json.loads((runs / f"{name}-{stage}-trace.json").read_bytes())
        assert trace["snapshot"] == snapshot and trace["requestedModel"] == model
        assert trace["dispatchModels"] == trace["responseModels"] == [model]
        assert last < trace["firstCall"] <= trace["lastEvent"]
        last = trace["lastEvent"]
        deviated = stage == "initial" and name == "claude"
        expected = 4 if deviated else 1
        assert trace["maxConcurrentToolCalls"] == trace["maxToolRequestsPerResponse"] == expected
        if stage == "initial":
            assert len(trace["completeSharedArticlesVerified"]) == 28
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
                               ("confirmation-inventory.json", "confirmation-packet"),
                               ("binding-inventory.json", "binding-packet")):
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
preserve(packet / "gpt-binding-task.txt", out / "binding-packet/gpt-binding-task.txt")
for directory in (
    "b185-review-evidence", "b185-gates-author-final",
    "b185-gates-confirmation-core", "b185-gates-confirmation-supplement",
):
    source = files / directory
    assert source.is_dir(), source
    for path in sorted(source.rglob("*")):
        if path.is_file():
            assert path.suffix not in (".jsonl", ".html")
            preserve(path, out / "author" / directory / path.relative_to(source))
manifest = json.loads((files / f"b185-manifest-{review[:12]}.json").read_bytes())
assert manifest["snapshot"] == review and manifest["verifiedRuntimeHashes"] == 10687
regression_name = f"b185-reading-regressions-{learner[:12]}-{manifest['contentVersion']}.json"
names = [
    "b185-acceptance.json", "b185-integration-evidence.json", "b185-correction-freeze.json",
    "b185-binding-freeze.json", "b185-binding-evidence.json", "b185-binding-audit.txt",
    "b185-local-proofs.json", "b185-reverse-kanji.json", "b185-word-reading-proof.json",
    "b185-meaning-regressions.json", "b185-kanji-meaning-proof.json",
    "b185-meaning-label-dossier.json", "b185-meaning-delta.json",
    "b185-native-source.json", regression_name,
    f"b185-manifest-{review[:12]}.json", f"b185-package-check-{review[:12]}.txt",
    f"b185-manifest-{learner[:12]}.json", f"b185-package-check-{learner[:12]}.txt",
    "b185_proofs.py", "b185_corrected_proofs.py", "b185_option_dossier.py",
    "b185_sync_review.py", "b185_review_prepare.py", "b185_capture_initial_proofs.py",
    "b185_meaning_delta.py", "b185_freeze_corrections.py",
    "b185_binding.py", "b185_binding_trace.py", "b185_binding_review.py",
    "b185_confirmation.py", "b185_serial_followup.py", "b185_followup_trace.py",
    "b185_panel.py", "b185_trace.py", "b185_integration.py", "b185_publish.py", "b185_close.py",
    "b185_reading_regressions.py", "b185_native.py", "b185_gates.py",
    "b185_content.py", "b185_render.py",
    "b185-author-draft-before-reading-corrections.zip",
    "b185-native-Words.kt", "b185-native-QuizBuilder.kt", "b185-native-KanjiReadings.kt",
    "b184_serial_followup.py", "b183_proofs.py", "b183_option_dossier.py",
    "b183_native.py", "b182_native.py", "b183_gates.py", "b172_gates.py",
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
(out / "reconciliation.md").write_bytes((files / "b185-reconciliation.md").read_bytes())
identity = (
    "Verified request/dispatch/response families: claude-sonnet-5.5 correctness, "
    "gpt-6.2-sol consistency and quiz safety, grok-4.7 comprehensibility; all include scoped coverage. "
    "Three blind initial reviews, three original-reviewer confirmations and one narrow final consistency confirmation. Reviewer processes were serial; "
    "the initial Claude run violated tool seriality with seven batched responses and up to four concurrent reads. "
    "The original remains noncompliant. A complete serial correctness replay and both other serial confirmations "
    "were accepted. All 28 initial new articles returned fully; all required confirmation payloads returned fully. "
    "The corrected learner candidate retains 27 new articles and 23 reused articles. "
    "A later one-field source-record change leaves every learner and manifest byte identical; the original "
    "consistency reviewer separately confirms that repair and explicit raw-versus-canonical hash evidence. "
    "Exact returns demonstrate evidence delivery, not comprehension."
)
ledger["integration"] = {key: value for key, value in integration.items()
                         if key not in {"reviewedPaths", "incomingPaths", "limits"}}
save(out / "provenance.json", {
    "batch": 185, "base": ledger["baseCommit"], "selectionBase": ledger["selectionBase"],
    "initialSnapshot": state["snapshot"], "reviewedSnapshot": review,
    "learnerReviewedSnapshot": learner,
    "integratedSnapshot": review, "reports": rows, "reviewIdentity": identity,
    "serialCorrectnessReplayAccepted": True,
    "consistencyBindingConfirmationAccepted": True,
    "reconciliation": "reconciliation.md",
    "reconciliationSha256": sha((out / "reconciliation.md").read_bytes()),
    "teachingDiffSha256": sha(subprocess.check_output(
        ["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false",
         "diff", state["snapshot"], review, "--", "words", "kanji"])),
    "integration": ledger["integration"],
    "limits": "Original reports, exact traces and packet hashes do not prove comprehension. Supplied dictionary evidence and bounded ports are not native-speaker, device, arbitrary-pool or whole-set acceptance. Publication receipts are separate.",
})
save(out / "capture-inventory.json", {
    "snapshot": review, "files": captured,
    "purpose": "Preserve reports, source packets and author evidence byte-for-byte, including original line endings and whitespace. Newly authored records retain the normal whitespace check.",
})
proof = json.loads((files / "b185-local-proofs.json").read_bytes())
assert not proof["newArticleLintErrors"]
assert proof["newArticleLintWarnings"] == ["kanji/箇.md: カ example 個所 does not declare 箇 in kanji:"]
assert len(proof["preExistingLint"]["draft"]["errors"]) == 11
assert len(proof["preExistingLint"]["draft"]["warnings"]) == 82
ledger.update(status="review closed; publication pending", initialSnapshot=state["snapshot"],
              reviewedSnapshot=review, learnerReviewedSnapshot=learner, integratedSnapshot=review,
              reviewClosure="../n1-reviews/batch-185-closure/provenance.json")
ledger["accounting"].update(reviewClosedPendingRecordsWithCards=878, localUnreviewedDrafts=0)
ledger["finalCandidateChecks"] = {
    "snapshot": review, "contentVersion": manifest["contentVersion"], "contentValidatorErrors": 0,
    "selectorInputSnapshot": learner,
    "selectorEvidenceCarriedByExactRuntimeEquality": True,
    "newArticleLintErrors": 0, "newArticleLintWarnings": 1, "batchAudit": "passed",
    "legacyLint": "Eleven inherited errors and 82 inherited warnings; one new alternate-spelling warning is independently proved against the exact shared-sense 箇所 mapping without changing 個所's N2 identity or primary array.",
    "readingExposure": "Zero production, Starter or one-holder hits; six latent nondrawable inventory cases.",
    "readingOptions": "Three preserved raw over-approximations; exact curated-slot enumeration and 64 two-state cases/6400 draws establish no implicated key in the named corrected pools.",
    "cardScopedOfferedReadings": 13, "readingDispositions": 27, "dictionaryFamilies": 180,
    "reverse": "Ten meaning prompts and 12 reading cases; no new non-name collision. One new name-only 雄/ヨウ option is explicit.",
    "indexedPackageCheckPassed": True, "exactCommittedRuntimeHashesVerified": 10687,
    "selectorInputsEqualInitialReview": False,
    "selectorChanges": ledger["sources"]["reviewCorrections"]["selectorHeaderChanges"],
    "removedUnpublishedWord": "竜",
    "evidence": "docs/n1-reviews/batch-185-closure/author",
}
ledger["wordQuizAudit"]["evidence"] = (
    "26 direct word pairs, 10400 full-pool and 5200 partial-pool draws; "
    "17 word-reading targets/1700 draws on the corrected candidate, bound to its manifest and all 5540 word files. "
    "The unfiltered label dossier contains 38 targets, 3800 additional samples and 3432 distinct labels. "
    "The actual-initial/corrected corpus proof covers the two 厳重 pairs (800 full and 800 partial draws, "
    "zero corrected hits) and reproduces the initial 竜/辰 ambiguity in 100 partial draws. "
    "The optional standalone target is removed, not silently relabeled or declared lexically invalid. "
    "Fresh meaning, reverse and kanji checks preceded the exact learner freeze; exact word-reading, labels "
    "and reading regressions ran afterward. A later source-only record repair preserves all runtime and "
    "manifest bytes; those selector checks carry by equality, not as fresh executions. "
    "Bounded ports do not certify arbitrary future pools.")
ledger["sources"]["reviewCorrections"]["state"] = (
    "Learner content confirmed by all three original reviewers, including a complete serial correctness replay. A one-field source repair and clarified hash evidence were separately confirmed by the original consistency reviewer; publication pending.")
ledger["sources"]["reviewCorrections"]["confirmation"] = {
    "snapshot": review, "learnerSnapshot": learner, "reports": "../n1-reviews/batch-185-closure/reports",
    "status": "Bounded findings and consequential claims reconciled. The initial tool-seriality deviation remains documented; the complete correctness replay was compliant.",
}
ledger["limits"] = [
    "Three independent families and bounded confirmations; no native-speaker, phone, native-selector or whole-set acceptance.",
    "Eleven inherited lint errors and 82 warnings remain, plus one explicitly proved alternate-spelling warning. Raw reading-options reports retain three nondrawable over-approximations; no diagnostic was weakened.",
    "The initial Claude run violated tool seriality in seven batched responses with up to four concurrent reads. Its failed original trace is preserved; the complete serial correctness replay is separate.",
    "Initial failed calls remain recorded: Claude 2, GPT 37, Grok 8. Grok's three undiscovered reuse families were already in the original packet; complete bounded copies were supplied for confirmation.",
    "Required confirmation payloads returned completely. Return hashes and ranges prove delivery, not comprehension. Raw logs remain in the session; public traces omit private instructions and proprietary page bodies.",
    "Two fresh short lexical records are author-fetched evidence, not independent retrieval. 友情に篤い is explicitly attested; noun たつ is recognized without a default-frequency inference. The optional standalone word remains deferred; its compounds retain the selected kanji readings.",
    "The original 179-family and corrected 180-family packets, drafts and proof outputs remain distinct. The actual-initial meaning proof restores the deleted word when reconstructing the earlier corpus.",
    "The final source-only revision corrects one stale リョウ ledger reference; runtime and manifest bytes remain identical to the learner-reviewed snapshot. Four inherited CRLF articles have different raw Git and canonical manifest SHA-256 values by design. Both representations and tools/build_manifest.py:18-19 are now explicit; no learner bytes were normalized.",
    "No checked RareHan codepoint occurs in the 27 retained new articles. Existing U+353E in reused 危 is preserved. User-directed Android font additions follow all N1 authoring and final reconciliation; none have started.",
    "Package limits, not legacy aggregate ZIP thresholds, remain the hard delivery gates. Publication receipts are separate.",
]
save(ledger_path, ledger)
print(json.dumps({"reports": len(rows), "reviewedSnapshot": review,
                  "capturedFiles": len(captured), "runtimePublished": False,
                  "publishedAdditions": 868, "remaining": 360}))
