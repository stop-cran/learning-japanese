"""Archive B181 only after explicit reconciliation and verified confirmations."""
import hashlib
import json
import subprocess
from pathlib import Path

from b181_panel import PROFILES

root = Path.cwd()
files = Path(__file__).parent
state = json.loads((files / "b181-panel-state.json").read_bytes())
runs = files / "b181-review-runs"
packet = Path(state["packet"])
final_state = json.loads((files / "b181-final-state.json").read_bytes())
final_packet = Path(final_state["packet"])
out = root / "docs/n1-reviews/batch-181-closure"
ledger_path = root / "docs/n1-sources/batch-181-progress.json"
ledger = json.loads(ledger_path.read_bytes())
acceptance = json.loads((files / "b181-acceptance.json").read_bytes())
integration = json.loads((files / "b181-integration-evidence.json").read_bytes())
first_correction = (runs / "followup-snapshot").read_text("ascii").strip()
review = (runs / "final2-snapshot").read_text("ascii").strip()
assert acceptance["snapshot"] == review and acceptance["actionableUnresolved"] == []
assert acceptance["acceptedReviewers"] == list(PROFILES)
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
for stage, snapshot in (("initial", state["snapshot"]), ("followup", first_correction), ("final2", review)):
    for name, (model, facet) in PROFILES.items():
        trace = json.loads((runs / f"{name}-{stage}-trace.json").read_bytes())
        assert trace["snapshot"] == snapshot
        assert trace["requestedModel"] == model
        assert trace["dispatchModels"] == trace["responseModels"] == [model]
        assert last < trace["firstCall"] <= trace["lastEvent"]
        last = trace["lastEvent"]
        maximum = 2 if (name, stage) == ("claude", "initial") else 1
        assert trace["maxConcurrentToolCalls"] == trace["maxToolRequestsPerResponse"] == maximum
        if stage == "initial":
            assert len(trace["completeSharedArticlesVerified"]) == 25
        else:
            assert not trace["confirmationFilesWithoutExactFullReturn"]
            if name == "claude" and stage == "followup":
                assert {p.name for p in packet.glob("serial-shared-*.txt")} <= set(
                    trace["confirmationFilesVerified"])
            if stage == "final2":
                assert len(trace["confirmationFilesVerified"]) == 8
        log = runs / f"{name}-{stage}.jsonl"
        assert sha(log.read_bytes()) == trace["logSha256"]
        assert sha((runs / f"{name}-{stage}.md").read_bytes()) == trace["reportSha256"]
        if (name, stage) == ("claude", "initial"):
            events = [json.loads(line) for line in log.read_bytes().splitlines() if line.strip()]
            assert sum(len(e["data"].get("toolRequests", [])) > 1 for e in events
                       if e["type"] == "assistant.message") == 3
        for suffix in (".md", "-trace.json", "-receipt.json"):
            preserve(runs / f"{name}-{stage}{suffix}", out / "reports" / f"{name}-{stage}{suffix}")
        rows.append({
            "stage": stage, "snapshot": snapshot, "facet": facet, "responseModel": model,
            "dispatchModels": trace["dispatchModels"], "firstCall": trace["firstCall"],
            "finished": last, "assistantResponses": trace["responses"],
            "maxConcurrentToolCalls": maximum, "maxToolRequestsPerResponse": maximum,
            "unsuccessfulToolCalls": trace["unsuccessfulToolCalls"],
            "report": f"reports/{name}-{stage}.md", "sha256": trace["reportSha256"],
            "trace": f"reports/{name}-{stage}-trace.json", "rawLogSha256": trace["logSha256"],
        })

failed = json.loads((runs / "claude-final-trace.json").read_bytes())
assert failed["unsuccessfulToolCalls"] == 8 and not failed["confirmationFilesVerified"]
assert failed["snapshot"] == review
assert failed["dispatchModels"] == failed["responseModels"] == [PROFILES["claude"][0]]
for suffix in (".md", "-trace.json", "-receipt.json"):
    preserve(runs / f"claude-final{suffix}", out / "reports" / f"claude-final{suffix}")
for directory, inventory_name, folder in (
    (packet, "inventory.json", "packet"),
    (packet, "confirmation-inventory.json", "confirmation-packet"),
    (final_packet, "confirmation-inventory.json", "final-confirmation-packet")):
    inventory = json.loads((directory / inventory_name).read_bytes())
    inventory = inventory["files"] if "files" in inventory else inventory
    for name, record in inventory.items():
        source = directory / name
        assert sha(source.read_bytes()) == record["sha256"]
        assert source.stat().st_size == record["bytes"]
        preserve(source, out / folder / name)
    preserve(directory / inventory_name, out / folder / inventory_name)
for name in PROFILES:
    preserve(packet / f"{name}-followup-task.txt",
             out / "confirmation-packet" / f"{name}-followup-task.txt")
    preserve(final_packet / f"{name}-final2-task.txt",
             out / "final-confirmation-packet" / f"{name}-final2-task.txt")

for directory in ("b181-before-confirmation", "b181-original-author-draft",
                  "b181-gates-corrected", "b181-gates-review-corrected"):
    source = files / directory
    assert source.is_dir(), source
    for path in sorted(source.rglob("*")):
        if path.is_file():
            preserve(path, out / "author" / directory / path.relative_to(source))
names = [
    "b181-acceptance.json", "b181-reconciliation-preparation.json", "b181-execution-notes.json",
    "b181-integration-evidence.json", "b181-review-reproductions.json",
    "b181-confirmation-proofs.json", "b181-kaku-reading-before.txt",
    "b181-local-proofs.json", "b181-reverse-kanji.json", "b181-word-reading-proof.json",
    "b181-meaning-regressions.json", "b181-kanji-meaning-proof.json",
    f"b181-manifest-{review[:12]}.json", f"b181-package-check-{review[:12]}.txt",
    "b181-validation-final.txt", "b181-validation-final-wording.txt", "b181-gates-equality.json",
    "b181_review_reproductions.py", "b181_confirmation_proofs.py",
    "b181_sync_corrections.py", "b181_freeze_correction.py", "b181_confirmation.py",
    "b181_panel.py", "b181_trace.py", "b181_gates.py", "b181_local_proofs.py",
    "b181_reverse_kanji.py", "b181_word_reading_proof.py", "b181_meaning_regressions.py",
    "b181_kanji_meaning_proof.py", "b181_manifest_evidence.py",
    "b181_integration.py", "b181_publish.py", "b181_close.py",
    "b181_final_packet.py", "b181_final_panel.py", "b181_final_trace.py", "b181_final_recovery.py",
    "b181-final-state.json", "b181-final-first-attempt-state.json",
    "b181-native-word-source.json", "b181-native-QuizBuilder.kt",
]
for name in names:
    preserve(files / name, out / "author" / name)
(out / "reconciliation.md").write_bytes((files / "b181-reconciliation.md").read_bytes())
identity = (
    "Verified request/dispatch/response families: claude-sonnet-5.5 correctness, "
    "gpt-6.2-sol consistency and quiz safety, grok-4.7 comprehensibility; all include scoped coverage. "
    "Three blind initial reviews, three original-reviewer confirmations and three narrow final confirmations, with serial reviewer processes. "
    "Initial Claude made three paired responses (max two calls); preserved exception, not serial-tool compliance. "
    "Every confirmation used one call/request per response; Claude additionally re-read the complete 25-article sample serially. "
    "One separate final attempt had eight permission-denied reads and is preserved as unreviewed, not counted as confirmation."
)
ledger["integration"] = {key: value for key, value in integration.items()
                         if key not in {"reviewedPaths", "incomingPaths", "limits"}}
save(out / "provenance.json", {
    "batch": 181, "base": ledger["baseCommit"], "selectionBase": ledger["selectionBase"],
    "initialSnapshot": state["snapshot"], "firstCorrectionSnapshot": first_correction,
    "reviewedSnapshot": review,
    "integratedSnapshot": review, "reports": rows, "reviewIdentity": identity,
    "reconciliation": "reconciliation.md",
    "reconciliationSha256": sha((out / "reconciliation.md").read_bytes()),
    "teachingDiffSha256": sha(subprocess.check_output(
        ["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false",
         "diff", state["snapshot"], review, "--", "words", "kanji"])),
    "integration": ledger["integration"],
    "unsuccessfulAttempts": [{
        "report": "reports/claude-final.md", "snapshot": review,
        "status": "UNVERIFIED; all eight sibling-directory reads required unavailable interactive approval",
        "resolution": "Byte-identical copies supplied inside the original approved packet root; final2 read all eight serially. Denied paths were not retried and no permission was bypassed.",
        "rawLogSha256": failed["logSha256"],
    }],
    "limits": "Original reports, exact traces and packet hashes; initial failures and optional/report qualifications remain. Supplied dictionary observations and bounded ports are not native-speaker, device, arbitrary-pool or whole-set acceptance. Publication receipts are separate.",
})
save(out / "capture-inventory.json", {
    "snapshot": review, "files": captured,
    "purpose": "Preserve captured reports, source packets and author evidence byte-for-byte, including original line endings and whitespace. Newly authored ledger/provenance/inventory files retain the normal whitespace check.",
})
proof = json.loads((files / "b181-local-proofs.json").read_bytes())
assert not proof["newArticleLintErrors"] and len(proof["newArticleLintWarnings"]) == 1
assert len(proof["preExistingLint"]["draft"]["errors"]) == 6
assert len(proof["preExistingLint"]["draft"]["warnings"]) == 62
equality = json.loads((files / "b181-gates-equality.json").read_bytes())
assert equality["snapshot"] == review and equality["allSelectorInputsUnchanged"]
assert equality["batchAuditEqualExceptContentVersion"]
ledger.update(status="review closed; publication pending", initialSnapshot=state["snapshot"],
              reviewedSnapshot=review, integratedSnapshot=review,
              reviewClosure="../n1-reviews/batch-181-closure/provenance.json")
ledger["accounting"].update(reviewClosedPendingRecordsWithCards=838, localUnreviewedDrafts=0)
ledger["finalCandidateChecks"] = {
    "snapshot": review, "contentVersion": "9558d0b7381a35d3", "contentValidatorErrors": 0,
    "newArticleLintErrors": 0, "newArticleLintWarnings": 1, "batchAudit": "passed",
    "legacyLint": "Six inherited errors and 62 inherited warnings; one explicit 爽 alias warning on the unchanged kana-primary さわやか mapping. 獲's old alias warning disappeared because its kun row is now unselected, not through a metadata change.",
    "readingExposure": "Explicit 獲/と.る inventory; zero production, Starter or one-holder hits, including name-only checks. Three latent nondrawable inventory collisions remain.",
    "selectedRows": 14, "offeredKeys": 13, "readingDispositions": 24,
    "reverse": "Eleven meaning prompts and 26 reading cases; no new reading or meaning collisions in the bounded probes.",
    "indexedPackageCheckPassed": True, "exactCommittedRuntimeHashesVerified": 10540,
    "selectorInputsEqualFirstCorrection": True,
    "evidence": "docs/n1-reviews/batch-181-closure/author",
}
ledger["wordQuizAudit"]["evidence"] = (
    "44 direct word pairs, 17600 full-pool and 8800 four-word partial-pool draws; "
    "15 word-reading targets/1500 draws and no attested reverse collision. "
    "Final structured word-meaning results match the initial proof except three displayed 狩猟 title values; "
    "the entire word quiz output differs only by that exact label. Original reviewer confirmed the bounded results.")
ledger["sources"]["reviewCorrections"]["confirmation"] = {
    "snapshot": review, "reports": "../n1-reviews/batch-181-closure/reports",
    "status": "All three original reviewers completed first and narrow final confirmations; the actual repairs and source gaps are reconciled. Initial protocol/access failures and the unsuccessful sibling-directory attempt remain disclosed.",
}
ledger["sources"]["reviewCorrections"]["finalWordingCorrection"]["status"] = (
    "Confirmed by all three original reviewers; publication pending.")
ledger["limits"] = [
    "Three independent families and bounded confirmations; no native-speaker, phone, Android or whole-set acceptance.",
    "Initial Claude's three paired responses/max-two-call exception remains. Its confirmation fully re-read all 25 new articles serially; no initial protocol failure is erased.",
    "Six inherited lint errors/62 inherited warnings and one 爽 canonical-alias warning remain.",
    "Frozen source rows, selected rows and prompt keys differ: 狩's か.る/か.り share one stem; 獲's supported kun teaching is retained without a kun quiz.",
    "The 獲 reading defect was reproduced in full N1/All pools; 爽 meaning fixtures establish bounded partial-pool behavior, not a shipped depleted session. Meaning exclusions do not protect reading choices.",
    "Supplied author dictionary observations are not relabeled as reviewers' fresh fetches. Raw logs remain in the session; published traces omit private runtime instructions and full proprietary page bodies.",
    "Android #147 remains separate; no checked RareHan codepoints occur in the 25 new articles. Package limits, not legacy ZIP aggregate thresholds, are hard gates.",
]
save(ledger_path, ledger)
print(json.dumps({"reports": len(rows), "reviewedSnapshot": review,
                  "capturedFiles": len(captured), "runtimePublished": False,
                  "publishedAdditions": 828, "remaining": 400}))
