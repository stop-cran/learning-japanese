"""Archive B186 after all original-reviewer confirmations are accepted."""
import hashlib
import json
import subprocess
from pathlib import Path

from b171_panel import PROFILES

root = Path.cwd()
files = Path(__file__).parent
state = json.loads((files / "b186-panel-state.json").read_bytes())
runs = files / "b186-review-runs"
packet = Path(state["packet"])
out = root / "docs/n1-reviews/batch-186-closure"
ledger_path = root / "docs/n1-sources/batch-186-progress.json"
ledger = json.loads(ledger_path.read_bytes())
acceptance = json.loads((files / "b186-acceptance.json").read_bytes())
integration = json.loads((files / "b186-integration-evidence.json").read_bytes())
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
captures = []
captured = {}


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
        deviated = stage == "initial" and name == "claude"
        expected = 2 if deviated else 1
        assert trace["maxConcurrentToolCalls"] == expected
        assert trace["maxToolRequestsPerResponse"] == expected
        if stage == "initial":
            assert len(trace["completeSharedArticlesVerified"]) == 29
        else:
            assert not trace["confirmationFilesWithoutExactFullReturn"]
            assert len(trace["confirmationFilesVerified"]) == (80 if name == "gpt" else 25)
        assert sha((runs / f"{name}-{stage}.jsonl").read_bytes()) == trace["logSha256"]
        assert sha((runs / f"{name}-{stage}.md").read_bytes()) == trace["reportSha256"]
        for suffix in (".md", "-trace.json", "-receipt.json"):
            plan(runs / f"{name}-{stage}{suffix}", f"reports/{name}-{stage}{suffix}")
        rows.append({
            "stage": stage, "snapshot": snapshot, "facet": facet, "responseModel": model,
            "dispatchModels": trace["dispatchModels"], "firstCall": trace["firstCall"],
            "finished": last, "assistantResponses": trace["responses"],
            "maxConcurrentToolCalls": trace["maxConcurrentToolCalls"],
            "maxToolRequestsPerResponse": trace["maxToolRequestsPerResponse"],
            "serialityCompliant": not deviated,
            "serialityDisposition": (
                "Initial two-call batch retained as noncompliant; complete serial correctness replay accepted."
                if deviated else "One tool call per response and at most one active call verified."),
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
    "b186-review-evidence", "b186-gates-author-initial", "b186-gates-author-corrected",
    "b186-gates-author-final", "b186-gates-confirmation",
):
    source = files / directory
    assert source.is_dir(), source
    for path in sorted(source.rglob("*")):
        if path.is_file():
            assert path.suffix not in (".jsonl", ".html")
            plan(path, f"author/{directory}/{path.relative_to(source).as_posix()}")
manifest = json.loads((files / f"b186-manifest-{review[:12]}.json").read_bytes())
assert manifest["snapshot"] == review and manifest["verifiedRuntimeHashes"] == 10726
regression_name = f"b186-reading-regressions-{review[:12]}-{manifest['contentVersion']}.json"
names = [
    "b186-acceptance.json", "b186-integration-evidence.json", "b186-correction-freeze.json",
    "b186-local-proofs.json", "b186-reverse-kanji.json", "b186-word-reading-proof.json",
    "b186-meaning-regressions.json", "b186-kanji-meaning-proof.json",
    "b186-meaning-label-dossier.json", "b186-meaning-delta.json",
    "b186-native-source.json", regression_name,
    f"b186-manifest-{review[:12]}.json", f"b186-package-check-{review[:12]}.txt",
    "b186_proofs.py", "b186_option_dossier.py", "b186_sync_corrections.py",
    "b186_review_sources.py", "b186_capture_initial_proofs.py",
    "b186_meaning_delta.py", "b186_freeze_corrections.py",
    "b186_confirmation.py", "b186_serial_followup.py", "b186_followup_trace.py",
    "b186_panel.py", "b186_trace.py", "b186_integration.py", "b186_publish.py", "b186_close.py",
    "b186_reading_regressions.py", "b186_native.py", "b186_gates.py",
    "b186_content.py", "b186_render.py", "b186_capture_draft.py",
    "b186-author-draft-before-corrections.zip", "b186-author-draft-before-corrections.json",
    "b186-author-draft-six-options.zip", "b186-author-draft-six-options.json",
    "b186-native-Words.kt", "b186-native-QuizBuilder.kt", "b186-native-KanjiReadings.kt",
    "b185_followup_trace.py", "b184_serial_followup.py", "b183_proofs.py",
    "b183_option_dossier.py", "b183_native.py", "b182_native.py", "b183_gates.py",
    "b172_gates.py", "b173_local_proofs.py", "b180_reverse_kanji.py", "b171_reverse_kanji.py",
    "b181_word_reading_proof.py", "b173_word_reading_proof.py",
    "b181_meaning_regressions.py", "b176_meaning_regressions.py", "b173_meaning_regressions.py",
    "b181_kanji_meaning_proof.py", "b181_manifest_evidence.py", "b171_manifest_evidence.py",
    "b180_freeze.py", "b181_panel.py", "b171_panel.py",
    "b183_trace.py", "b182_trace.py", "b179_trace.py", "b177_trace.py", "b171_trace.py",
    "b175_integration.py", "b181_publish.py", "b171_publish.py",
]
for name in names:
    plan(files / name, f"author/{name}")
proof = json.loads((files / "b186-local-proofs.json").read_bytes())
assert not proof["newArticleLintErrors"] and not proof["newArticleLintWarnings"]
assert len(proof["preExistingLint"]["base"]["errors"]) == 14
assert len(proof["preExistingLint"]["base"]["warnings"]) == 76
assert len(proof["preExistingLint"]["draft"]["errors"]) == 14
assert len(proof["preExistingLint"]["draft"]["warnings"]) == 71
reconciliation = (files / "b186-reconciliation.md").read_bytes()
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
    "gpt-6.2-sol consistency and quiz safety, grok-4.7 comprehensibility; all include scoped coverage. "
    "Three blind initial reviews and three original-reviewer confirmations. Reviewer processes were serial; "
    "the initial Claude run violated tool seriality in one two-call response with at most two concurrent reads. "
    "The original remains noncompliant. A complete serial correctness replay and both other serial confirmations "
    "were accepted. All 29 initial new articles returned fully. Each confirmation returned all 25 common "
    "payloads, and consistency returned all 80 confirmation payloads. The correctness report says 27 files, "
    "but the trace proves 25; the original report is preserved. All 29 new and 22 reused articles remain. "
    "Exact returns prove evidence delivery, not comprehension."
)
ledger["integration"] = {key: value for key, value in integration.items()
                         if key not in {"reviewedPaths", "incomingPaths", "limits"}}
save(out / "provenance.json", {
    "batch": 186, "base": ledger["baseCommit"], "selectionBase": ledger["selectionBase"],
    "initialSnapshot": state["snapshot"], "reviewedSnapshot": review,
    "integratedSnapshot": review, "reports": rows, "reviewIdentity": identity,
    "serialCorrectnessReplayAccepted": True,
    "reconciliation": "reconciliation.md", "reconciliationSha256": sha(reconciliation),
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
ledger.update(status="review closed; publication pending", initialSnapshot=state["snapshot"],
              reviewedSnapshot=review, integratedSnapshot=review,
              reviewClosure="../n1-reviews/batch-186-closure/provenance.json")
ledger["accounting"].update(reviewClosedPendingRecordsWithCards=888, localUnreviewedDrafts=0)
ledger["finalCandidateChecks"] = {
    "snapshot": review, "contentVersion": manifest["contentVersion"], "contentValidatorErrors": 0,
    "newArticleLintErrors": 0, "newArticleLintWarnings": 0, "batchAudit": "passed",
    "legacyLint": "Base has 14 errors and 76 warnings; candidate retains the same 14 errors and 71 warnings. Five inherited warnings are removed; no new-article error or warning.",
    "readingOptions": "Three raw over-approximations are preserved. Exact curated-slot enumeration and 74 captured/current cases with 7400 draws establish no implicated key in the named corrected pools.",
    "cardScopedOfferedReadings": 13, "selectedReadingRows": 15,
    "readingDispositions": 22, "dictionaryFamilies": 218,
    "reverse": "Ten meaning prompts and ten reading checks; no new meaning options or reading collision.",
    "indexedPackageCheckPassed": True, "exactCommittedRuntimeHashesVerified": 10726,
    "selectorInputsEqualInitialReview": False,
    "selectorChanges": "Only two word headers gain four direct quiz-exclusion pairs; no title, reading, curated key, primary identity or level changed.",
    "evidence": "docs/n1-reviews/batch-186-closure/author",
}
ledger["wordQuizAudit"]["evidence"] = (
    "54 direct word pairs, 21600 full-pool and 10800 partial-pool draws; "
    "19 word-reading targets/1900 draws bound to the committed manifest and all 5559 word files. "
    "The unfiltered label dossier contains 67 targets, 6700 samples and 3113 distinct labels. "
    "The actual-initial/corrected corpus proof covers the four new direct pairs in eight directions, "
    "with 1600 full and 1600 partial draws and zero corrected forbidden hits. Sparse fixtures retain "
    "fewer wrong answers rather than restore excluded labels. Complete pinned comparison families "
    "support overlap in the displayed English meanings, not unrestricted Japanese synonymy. "
    "Bounded ports do not certify arbitrary future pools.")
ledger["sources"]["reviewCorrections"]["state"] = (
    "Confirmed by all three original reviewers, including a complete serial correctness replay. "
    "Actionable findings and consequential claims reconciled; publication pending.")
ledger["sources"]["reviewCorrections"]["confirmation"] = {
    "snapshot": review, "reports": "../n1-reviews/batch-186-closure/reports",
    "status": "Initial tool-seriality deviation preserved; all confirmations comply. External lexical observations remain author-attributed evidence, not fresh independent retrieval.",
}
ledger["limits"] = [
    "Three independent families and bounded confirmations; no native-speaker, phone, native-selector or whole-set acceptance.",
    "Fourteen inherited lint errors and 71 warnings remain (base 14/76). Three raw reading-option over-approximations and the 紡/糸 operation-versus-material token warning are retained, not suppressed.",
    "The initial Claude run had one two-call response and at most two concurrent reads. Its original failed trace is preserved; the complete correctness replay was serial.",
    "Initial failed calls remain recorded: Claude 1, GPT 13, Grok 4. No denied fetch was retried or bypassed.",
    "Required confirmation payloads returned completely. Return hashes and ranges prove delivery, not comprehension. Raw logs remain local; public traces omit private instructions and proprietary page bodies.",
    "Claude's confirmation reports 27 files; trace verification establishes exactly 25 common payloads. The original GPT report misstates the baseline warning count; the preserved proof establishes 76 before and 71 after.",
    "Kanjipedia 紳士 and Daijisen 累積 evidence is author-attributed. The former review concern is an independent-retrieval limit, not a remaining consequential claim. The old score example was not proved ungrammatical; its replacement uses the attested compound 累積赤字.",
    "Original 214-family and corrected 218-family evidence, initial draft and failed six-option intermediate remain separate. Raw Git hashes and canonical LF manifest hashes are explicitly distinguished.",
    "No checked RareHan codepoint occurs in the 29 new articles. Existing U+2EAF in reused 績 and 細 is preserved. User-directed Android font additions follow all N1 authoring and final reconciliation; none have started.",
    "Package limits, not legacy aggregate ZIP thresholds, are hard delivery gates. Publication receipts are separate.",
]
save(ledger_path, ledger)
print(json.dumps({"reports": len(rows), "reviewedSnapshot": review,
                  "capturedFiles": len(captured), "runtimePublished": False,
                  "publishedAdditions": 878, "remaining": 350}))
