"""Archive B187 only after accepted original-reviewer confirmations."""
import hashlib
import json
import subprocess
from pathlib import Path

from b171_panel import PROFILES

root = Path.cwd()
files = Path(__file__).parent
state = json.loads((files / "b187-panel-state.json").read_bytes())
runs = files / "b187-review-runs"
packet = Path(state["packet"])
out = root / "docs/n1-reviews/batch-187-closure"
ledger_path = root / "docs/n1-sources/batch-187-progress.json"
ledger = json.loads(ledger_path.read_bytes())
acceptance = json.loads((files / "b187-acceptance.json").read_bytes())
integration = json.loads((files / "b187-integration-evidence.json").read_bytes())
review = (runs / "followup-snapshot").read_text("ascii").strip()
assert acceptance["snapshot"] == review and acceptance["actionableUnresolved"] == []
assert acceptance["acceptedReviewers"] == list(PROFILES)
assert integration["reviewedSnapshot"] == review and not integration["merged"]
assert integration["upstream"] == ledger["baseCommit"]
assert not out.exists()
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == review
assert not subprocess.check_output(
    ["git", "-c", "core.longpaths=true", "status", "--porcelain"]).strip()
captures, captured = [], {}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def plan(source, relative):
    assert source.is_file(), source
    captures.append((source, relative))


def save(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n",
                    "utf-8", newline="\n")


rows, last = [], ""
for stage, snapshot in (("initial", state["snapshot"]), ("followup", review)):
    for name, (model, facet) in PROFILES.items():
        trace = json.loads((runs / f"{name}-{stage}-trace.json").read_bytes())
        assert trace["snapshot"] == snapshot and trace["requestedModel"] == model
        assert trace["dispatchModels"] == trace["responseModels"] == [model]
        assert last < trace["firstCall"] <= trace["lastEvent"]
        last = trace["lastEvent"]
        assert trace["maxConcurrentToolCalls"] == trace["maxToolRequestsPerResponse"] == 1
        if stage == "initial":
            assert len(trace["completeSharedArticlesVerified"]) == 30
            assert not trace["sharedArticlesWithoutExactFullReturn"]
        else:
            assert not trace["confirmationFilesWithoutExactFullReturn"]
            assert len(trace["confirmationFilesVerified"]) == (69 if name == "gpt" else 24)
        assert sha((runs / f"{name}-{stage}.jsonl").read_bytes()) == trace["logSha256"]
        assert sha((runs / f"{name}-{stage}.md").read_bytes()) == trace["reportSha256"]
        for suffix in (".md", "-trace.json", "-receipt.json"):
            plan(runs / f"{name}-{stage}{suffix}", f"reports/{name}-{stage}{suffix}")
        rows.append({
            "stage": stage, "snapshot": snapshot, "facet": facet, "responseModel": model,
            "dispatchModels": trace["dispatchModels"], "firstCall": trace["firstCall"],
            "finished": last, "assistantResponses": trace["responses"],
            "maxConcurrentToolCalls": 1, "maxToolRequestsPerResponse": 1,
            "serialityCompliant": True,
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
        plan(source, f"{folder}/{name}")
    plan(packet / inventory_name, f"{folder}/{inventory_name}")
for name in PROFILES:
    plan(packet / f"{name}-followup-task.txt", f"confirmation-packet/{name}-followup-task.txt")
for directory in (
    "b187-review-evidence", "b187-gates-initial", "b187-gates-author-final",
    "b187-gates-confirmation", "b187-gates-confirmation-final",
):
    source = files / directory
    assert source.is_dir(), source
    for path in sorted(source.rglob("*")):
        if path.is_file():
            assert path.suffix not in (".jsonl", ".html")
            plan(path, f"author/{directory}/{path.relative_to(source).as_posix()}")
manifest = json.loads((files / f"b187-manifest-{review[:12]}.json").read_bytes())
assert manifest["snapshot"] == review and manifest["verifiedRuntimeHashes"] == 10766
names = [
    "b187-acceptance.json", "b187-integration-evidence.json", "b187-correction-freeze.json",
    "b187-local-proofs.json", "b187-reverse-kanji.json", "b187-word-reading-proof.json",
    "b187-meaning-regressions.json", "b187-kanji-meaning-proof.json",
    "b187-meaning-label-dossier.json", "b187-meaning-delta.json", "b187-native-source.json",
    f"b187-manifest-{review[:12]}.json", f"b187-package-check-{review[:12]}.txt",
    "b187_proofs.py", "b187_option_dossier.py", "b187_sync_corrections.py",
    "b187_review_sources.py", "b187_capture_initial_proofs.py", "b187_meaning_delta.py",
    "b187_freeze_corrections.py", "b187_confirmation.py", "b187_serial_followup.py",
    "b187_followup_trace.py", "b187_panel.py", "b187_trace.py", "b187_integration.py",
    "b187_publish.py", "b187_close.py", "b187_checkpoint.py", "b182_checkpoint.py",
    "b187_native_sources.py", "b187_gates.py",
    "b187_content.py", "b187_render.py", "b187_capture.py", "b187_prepare.py",
    "b187-author-draft-before-corrections.zip", "b187-author-draft-before-corrections.json",
    "b187-native-Words.kt", "b187-native-QuizBuilder.kt", "b187-native-KanjiReadings.kt",
    "b187-local-effective.py", "b187-kanji-meaning-effective.py",
    "b187-word-meaning-effective.py", "b187-word-reading-effective.py",
    "b187-reverse-effective.py", "b187-meaning-delta-effective.py",
    "b187-confirmation-effective.py", "b187-panel-effective.py",
    "b185_followup_trace.py", "b184_serial_followup.py", "b183_proofs.py",
    "b183_option_dossier.py", "b183_gates.py", "b172_gates.py", "b173_local_proofs.py",
    "b180_reverse_kanji.py", "b171_reverse_kanji.py", "b181_word_reading_proof.py",
    "b173_word_reading_proof.py", "b181_meaning_regressions.py",
    "b176_meaning_regressions.py", "b173_meaning_regressions.py",
    "b181_kanji_meaning_proof.py", "b181_manifest_evidence.py",
    "b171_manifest_evidence.py", "b180_freeze.py", "b171_panel.py",
    "b184-panel-effective.py", "b186_confirmation.py", "b186_capture_initial_proofs.py",
    "b186_meaning_delta.py", "b185_freeze_corrections.py", "b183_trace.py",
    "b182_trace.py", "b179_trace.py", "b177_trace.py", "b171_trace.py",
    "b175_integration.py", "b181_publish.py", "b171_publish.py",
]
for name in names:
    plan(files / name, f"author/{name}")
proof = json.loads((files / "b187-local-proofs.json").read_bytes())
assert not proof["newArticleLintErrors"]
assert len(proof["newArticleLintWarnings"]) == len(proof["verifiedLegacyAliasWarnings"]) == 2
assert len(proof["preExistingLint"]["base"]["errors"]) == 11
assert len(proof["preExistingLint"]["base"]["warnings"]) == 69
assert len(proof["preExistingLint"]["draft"]["errors"]) == 11
assert len(proof["preExistingLint"]["draft"]["warnings"]) == 62
reconciliation = (files / "b187-reconciliation.md").read_bytes()
assert len({relative for _, relative in captures}) == len(captures)
for source, relative in captures:
    data = source.read_bytes()
    destination = out / relative
    destination.parent.mkdir(exist_ok=True, parents=True)
    destination.write_bytes(data)
    captured[relative] = {"bytes": len(data), "sha256": sha(data)}
(out / "reconciliation.md").write_bytes(reconciliation)
identity = (
    "Verified request/dispatch/response families: claude-sonnet-5.5 correctness, "
    "gpt-6.2-sol consistency and quiz safety, grok-4.7 comprehensibility; each includes scoped "
    "coverage. Three blind initial reviews and three original-reviewer confirmations. All "
    "reviewer processes and tool calls were serial. All30 initial new articles returned fully. "
    "Every confirmation returned all24 common payloads; consistency returned all69 confirmation "
    "payloads. Complete sources comprise244 pinned families. Delivery hashes/ranges establish "
    "evidence delivery, not comprehension, native-speaker or device acceptance."
)
ledger["integration"] = {key: value for key, value in integration.items()
                         if key not in {"reviewedPaths", "incomingPaths", "limits"}}
save(out / "provenance.json", {
    "batch": 187, "base": ledger["baseCommit"], "selectionBase": ledger["selectionBase"],
    "initialSnapshot": state["snapshot"], "reviewedSnapshot": review,
    "integratedSnapshot": review, "reports": rows, "reviewIdentity": identity,
    "reconciliation": "reconciliation.md", "reconciliationSha256": sha(reconciliation),
    "teachingDiffSha256": sha(subprocess.check_output(
        ["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false",
         "diff", state["snapshot"], review, "--", "words", "kanji"])),
    "integration": ledger["integration"],
    "limits": "Original reports, exact traces and packet hashes do not prove comprehension. Supplied source observations and bounded ports are not native-speaker, device, arbitrary-pool or whole-set acceptance. Publication receipts are separate.",
})
save(out / "capture-inventory.json", {
    "snapshot": review, "files": captured,
    "purpose": "Preserve original reports, source packets and author evidence byte-for-byte, including original line endings and whitespace. Newly authored records retain the normal whitespace check.",
})
ledger.update(status="review closed; publication pending", initialSnapshot=state["snapshot"],
              reviewedSnapshot=review, integratedSnapshot=review,
              reviewClosure="../n1-reviews/batch-187-closure/provenance.json")
ledger["accounting"].update(reviewClosedPendingRecordsWithCards=898, localUnreviewedDrafts=0)
ledger["finalCandidateChecks"] = {
    "snapshot": review, "contentVersion": manifest["contentVersion"], "contentValidatorErrors": 0,
    "newArticleLintErrors": 0, "newArticleLintWarnings": 2, "verifiedLegacyAliasWarnings": 2,
    "batchAudit": "passed",
    "legacyLint": "Exact base11 errors/69 warnings; candidate retains11 errors/62 inherited warnings, plus2 explicitly verified alternate-array warnings on new cards. Raw combined lint is11/64.",
    "readingOptions": "Zero raw problems; exposure has zero production/Starter/non-name one-holder hits, six latent collisions and two additional name-only one-holder cases.",
    "cardScopedOfferedReadings": 14, "selectedReadingRows": 16,
    "readingDispositions": 25, "dictionaryFamilies": 244,
    "reverse": "Ten meaning prompts and22 reading checks; no new meaning options or reading collision.",
    "indexedPackageCheckPassed": True, "exactCommittedRuntimeHashesVerified": 10766,
    "selectorInputsEqualInitialReview": False,
    "selectorChanges": "Only肝 and肝心 gain two direct exclusion pairs. No title, reading, curated key, primary identity or level changes. 肥's deduplication stemこ is distinct from queued answerこえる.",
    "evidence": "docs/n1-reviews/batch-187-closure/author",
}
ledger["wordQuizAudit"]["evidence"] = (
    "29 direct pairs,11600 full-pool and5800 partial-pool draws;20 word-reading targets/2000 draws "
    "bound to the committed manifest and all5579 word files. The unfiltered label dossier has47 "
    "targets/4700 draws and1888 indexed word/title records. Actual-initial/current regression "
    "covers both new pairs in four directions,800 full and800 partial draws,zero corrected "
    "forbidden hits. Sparse fixtures retain fewer choices. Complete pinned comparison senses "
    "support displayed-English overlap, not unrestricted Japanese synonymy."
)
ledger["sources"]["reviewCorrections"]["status"] = (
    "Confirmed by all three original reviewers. Actionable findings and consequential claims "
    "reconciled; publication pending."
)
ledger["sources"]["reviewCorrections"]["confirmation"] = {
    "snapshot": review, "reports": "../n1-reviews/batch-187-closure/reports",
    "status": "All processes/tools serial. Prior external observations remain author-attributed; no denied fetch was retried.",
}
ledger["limits"] = acceptance["limits"]
save(ledger_path, ledger)
print(json.dumps({"reports": len(rows), "reviewedSnapshot": review,
                  "capturedFiles": len(captured), "runtimePublished": False,
                  "publishedAdditions": 888, "remaining": 340}))
