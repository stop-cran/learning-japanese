"""Archive B182 only after all original reviewers and integration are accepted."""
import hashlib
import json
import subprocess
from pathlib import Path

from b182_panel import PROFILES

root = Path.cwd()
files = Path(__file__).parent
state = json.loads((files / "b182-panel-state.json").read_bytes())
runs = files / "b182-review-runs"
packet = Path(state["packet"])
out = root / "docs/n1-reviews/batch-182-closure"
ledger_path = root / "docs/n1-sources/batch-182-progress.json"
ledger = json.loads(ledger_path.read_bytes())
acceptance = json.loads((files / "b182-acceptance.json").read_bytes())
integration = json.loads((files / "b182-integration-evidence.json").read_bytes())
review = (runs / "followup-snapshot").read_text("ascii").strip()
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
for stage, snapshot in (("initial", state["snapshot"]), ("followup", review)):
    for name, (model, facet) in PROFILES.items():
        trace = json.loads((runs / f"{name}-{stage}-trace.json").read_bytes())
        assert trace["snapshot"] == snapshot and trace["requestedModel"] == model
        assert trace["dispatchModels"] == trace["responseModels"] == [model]
        assert last < trace["firstCall"] <= trace["lastEvent"]
        last = trace["lastEvent"]
        assert trace["maxConcurrentToolCalls"] == trace["maxToolRequestsPerResponse"] == 1
        if stage == "initial":
            assert len(trace["completeSharedArticlesVerified"]) == 25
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
            "maxConcurrentToolCalls": 1, "maxToolRequestsPerResponse": 1,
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
for directory in ("b182-preflight-original", "b182-initial-runtime-draft",
                  "b182-before-review-corrections", "b182-pre-link-completion",
                  "b182-gates-corrected", "b182-gates-review-corrected",
                  "b182-gates-confirmation"):
    source = files / directory
    assert source.is_dir(), source
    for path in sorted(source.rglob("*")):
        if path.is_file():
            assert path.suffix not in (".jsonl", ".html")
            preserve(path, out / "author" / directory / path.relative_to(source))
names = [
    "b182-acceptance.json", "b182-integration-evidence.json",
    "b182-local-proofs.json", "b182-reverse-kanji.json", "b182-word-reading-proof.json",
    "b182-meaning-regressions.json", "b182-kanji-meaning-proof.json",
    "b182-review-meaning-initial.json", "b182-review-meaning-corrected.json",
    "b182-day-regression.json", "b182-native-source.json",
    f"b182-manifest-{review[:12]}.json", f"b182-package-check-{review[:12]}.txt",
    "b182_proofs.py", "b182_review_meaning.py", "b182_sync_review.py",
    "b182_freeze_review.py", "b182_natural_source.py", "b182_confirmation.py",
    "b182_panel.py", "b182_trace.py", "b182_integration.py", "b182_publish.py",
    "b182_close.py", "b182_day_regression.py", "b182_native.py",
    "b182-native-Words.kt", "b182-native-QuizBuilder.kt", "b182-native-KanjiReadings.kt",
    "b182-native-KanjiReadings.kt.raw-response",
    "b173_local_proofs.py", "b180_reverse_kanji.py", "b171_reverse_kanji.py",
    "b181_word_reading_proof.py", "b173_word_reading_proof.py",
    "b181_meaning_regressions.py", "b176_meaning_regressions.py", "b173_meaning_regressions.py",
    "b181_kanji_meaning_proof.py", "b181_manifest_evidence.py", "b171_manifest_evidence.py",
]
for name in names:
    preserve(files / name, out / "author" / name)
(out / "reconciliation.md").write_bytes((files / "b182-reconciliation.md").read_bytes())
identity = (
    "Verified request/dispatch/response families: claude-sonnet-5.5 correctness, "
    "gpt-6.2-sol consistency and quiz safety, grok-4.7 comprehensibility; all include scoped coverage. "
    "Three blind initial reviews and three original-reviewer confirmations. All reviewer processes "
    "and tool requests were serial; all 25 new articles fully returned in each initial review. "
    "Initial failed calls and supplied-source limitations remain in the original reports and traces."
)
ledger["integration"] = {key: value for key, value in integration.items()
                         if key not in {"reviewedPaths", "incomingPaths", "limits"}}
save(out / "provenance.json", {
    "batch": 182, "base": ledger["baseCommit"], "selectionBase": ledger["selectionBase"],
    "initialSnapshot": state["snapshot"], "reviewedSnapshot": review,
    "intermediateCorrectionSnapshot": "fbbf6bcabad7c05ac8839a430fa2cf00ac64a7a6",
    "integratedSnapshot": review, "reports": rows, "reviewIdentity": identity,
    "reconciliation": "reconciliation.md",
    "reconciliationSha256": sha((out / "reconciliation.md").read_bytes()),
    "teachingDiffSha256": sha(subprocess.check_output(
        ["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false",
         "diff", state["snapshot"], review, "--", "words", "kanji"])),
    "integration": ledger["integration"],
    "limits": "Original reports, exact traces and packet hashes do not prove comprehension. Supplied dictionary observations and bounded ports are not native-speaker, device, arbitrary-pool or whole-set acceptance. Publication receipts are separate.",
})
save(out / "capture-inventory.json", {
    "snapshot": review, "files": captured,
    "purpose": "Preserve reports, source packets and author evidence byte-for-byte, including original line endings and whitespace. Newly authored records retain the normal whitespace check.",
})
proof = json.loads((files / "b182-local-proofs.json").read_bytes())
assert not proof["newArticleLintErrors"] and not proof["newArticleLintWarnings"]
assert len(proof["preExistingLint"]["draft"]["errors"]) == 19
assert len(proof["preExistingLint"]["draft"]["warnings"]) == 95
manifest = json.loads((files / f"b182-manifest-{review[:12]}.json").read_bytes())
assert manifest["snapshot"] == review and manifest["verifiedRuntimeHashes"] == 10575
ledger.update(status="review closed; publication pending", initialSnapshot=state["snapshot"],
              reviewedSnapshot=review, integratedSnapshot=review,
              reviewClosure="../n1-reviews/batch-182-closure/provenance.json")
ledger["accounting"].update(reviewClosedPendingRecordsWithCards=848, localUnreviewedDrafts=0)
ledger["finalCandidateChecks"] = {
    "snapshot": review, "contentVersion": manifest["contentVersion"], "contentValidatorErrors": 0,
    "newArticleLintErrors": 0, "newArticleLintWarnings": 0, "batchAudit": "passed",
    "legacyLint": "19 inherited errors and 95 warnings. Only the inherited 然/ネン missing-row error was removed by the new source-backed example.",
    "readingExposure": "Zero production, Starter or one-holder hits; four latent nondrawable inventory cases.",
    "cardScopedOfferedReadings": 12, "globalNormalizedReadingStrings": 11,
    "readingDispositions": 21, "dictionaryFamilies": 160,
    "reverse": "Ten meaning prompts and 44 reading cases; no newly exposed non-name collision. 塁/る is explicitly nanori-only.",
    "indexedPackageCheckPassed": True, "exactCommittedRuntimeHashesVerified": 10575,
    "selectorInputsEqualIntermediateCorrection": True,
    "evidence": "docs/n1-reviews/batch-182-closure/author",
}
ledger["wordQuizAudit"]["evidence"] = (
    "24 direct word pairs, 9600 full-pool and 4800 four-word partial-pool draws; "
    "15 word-reading targets/1500 draws on the final candidate, bound to its manifest and all 5488 word files. "
    "Separate actual-initial six-direction proof: 1200 full-pool plus 800 partial-pool draws. "
    "瑠璃/紺 and 疫病/天然痘 are suppressed symmetrically; 音痴/稚拙 remains reachable with distinct musical/general-skill labels. "
    "All 1624 current modeled-tier labels were supplied without semantic filtering; ports and conservative tiers do not certify arbitrary future pools.")
ledger["sources"]["reviewCorrections"]["state"] = (
    "Confirmed by all three original reviewers; bounded findings reconciled, publication pending.")
ledger["sources"]["reviewCorrections"]["confirmation"] = {
    "snapshot": review, "reports": "../n1-reviews/batch-182-closure/reports",
    "status": "All three original reviewers confirmed corrected passages and scoped coverage. Source-access limits and optional suggestions are retained.",
}
ledger["limits"] = [
    "Three independent families and bounded confirmations; no native-speaker, phone, native-selector or whole-set acceptance.",
    "19 inherited lint errors and 95 warnings remain; new-article lint is clean.",
    "Frozen 璃 metadata and animation have 15 strokes; the inspected Kanjipedia entry has 14. The difference is disclosed without claiming its cause is resolved.",
    "The initial word-reading proof header incorrectly named the base; it is preserved. The corrected final proof separates base/candidate and binds the entire word corpus to the committed manifest.",
    "Initial failed calls and supplied author source observations remain distinct from reviewers' fresh access. Raw model logs remain in the session; public traces omit private instructions and proprietary page bodies.",
    "Earlier all-pair/kanji/reverse samples carry forward by unchanged selector metadata after the final two link/citation-only edits, not as fresh execution. Final reading/quiz gates were rerun and matched.",
    "Android #147 is separate; no checked RareHan codepoints occur in the 25 new articles. Package limits, not legacy aggregate ZIP thresholds, are hard gates.",
]
save(ledger_path, ledger)
print(json.dumps({"reports": len(rows), "reviewedSnapshot": review,
                  "capturedFiles": len(captured), "runtimePublished": False,
                  "publishedAdditions": 838, "remaining": 390}))
