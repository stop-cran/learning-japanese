"""Archive B189 only after accepted original-reviewer confirmations."""
import hashlib
import json
import subprocess
from pathlib import Path

from b171_panel import PROFILES

root = Path.cwd()
files = Path(__file__).parent
state = json.loads((files / "b189-panel-state.json").read_bytes())
runs = files / "b189-review-runs"
packet = Path(state["packet"])
out = root / "docs/n1-reviews/batch-189-closure"
ledger_path = root / "docs/n1-sources/batch-189-progress.json"
ledger = json.loads(ledger_path.read_bytes())
acceptance = json.loads((files / "b189-acceptance.json").read_bytes())
integration = json.loads((files / "b189-integration-evidence.json").read_bytes())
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
for stage, names in (("initial", list(PROFILES)), ("followup", list(PROFILES)),
                     ("coverage", ["grok"])):
    snapshot = state["snapshot"] if stage == "initial" else review
    for name in names:
        model, facet = PROFILES[name]
        trace = json.loads((runs / f"{name}-{stage}-trace.json").read_bytes())
        assert trace["snapshot"] == snapshot and trace["requestedModel"] == model
        assert trace["dispatchModels"] == trace["responseModels"] == [model]
        assert last < trace["firstCall"] <= trace["lastEvent"]
        last = trace["lastEvent"]
        expected_calls = 2 if name == "claude" and stage == "initial" else 1
        assert trace["maxConcurrentToolCalls"] == trace["maxToolRequestsPerResponse"] == expected_calls
        if stage == "initial":
            assert len(trace["completeSharedArticlesVerified"]) == 26
            assert not trace["sharedArticlesWithoutExactFullReturn"]
        elif stage == "coverage":
            assert not trace["confirmationFilesWithoutExactFullReturn"]
            assert trace["confirmationFilesVerified"] == ["confirm-families-8.txt"]
        elif name == "grok":
            assert trace["confirmationFilesWithoutExactFullReturn"] == ["confirm-families-8.txt"]
            assert len(trace["confirmationFilesVerified"]) == 20
        else:
            assert not trace["confirmationFilesWithoutExactFullReturn"]
            assert len(trace["confirmationFilesVerified"]) == (69 if name == "gpt" else 21)
        assert sha((runs / f"{name}-{stage}.jsonl").read_bytes()) == trace["logSha256"]
        assert sha((runs / f"{name}-{stage}.md").read_bytes()) == trace["reportSha256"]
        for suffix in (".md", "-trace.json", "-receipt.json"):
            plan(runs / f"{name}-{stage}{suffix}", f"reports/{name}-{stage}{suffix}")
        rows.append({
            "stage": stage, "snapshot": snapshot, "facet": facet, "responseModel": model,
            "dispatchModels": trace["dispatchModels"], "firstCall": trace["firstCall"],
            "finished": last, "assistantResponses": trace["responses"],
            "maxConcurrentToolCalls": expected_calls, "maxToolRequestsPerResponse": expected_calls,
            "serialityCompliant": expected_calls == 1,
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
coverage = json.loads((runs / "grok-confirmation-coverage.json").read_bytes())
assert coverage["snapshot"] == review and not coverage["confirmationFilesWithoutExactFullReturn"]
assert coverage["stageCounts"] == {"followup": 20, "coverage": 1}
assert len(coverage["confirmationFilesVerified"]) == 21
for stage, digest in coverage["traces"].items():
    assert sha((runs / f"grok-{stage}-trace.json").read_bytes()) == digest
plan(runs / "grok-confirmation-coverage.json", "author/grok-confirmation-coverage.json")
plan(packet / "grok-coverage-task.txt", "confirmation-packet/grok-coverage-task.txt")
access = json.loads((files / "b189-review-access-audit.json").read_bytes())
assert len(access["reports"]) == 7 and not access["successfulCallsAfterSameTargetDenial"]
assert len(access["repeatedDeniedTargets"]) == 1
assert access["repeatedDeniedTargets"][0]["reviewer"] == "gpt"
assert access["repeatedDeniedTargets"][0]["stage"] == "initial"
for directory in (
    "b189-review-evidence", "b189-gates---help", "b189-gates-author-corrected",
    "b189-gates-author-final", "b189-gates-confirmation", "b189-evidence",
    "b189-author-initial", "b189-author-six-choice", "b189-confirmation-build-incomplete",
):
    source = files / directory
    assert source.is_dir(), source
    for path in sorted(source.rglob("*")):
        if path.is_file():
            assert path.suffix not in (".jsonl", ".html")
            plan(path, f"author/{directory}/{path.relative_to(source).as_posix()}")
manifest = json.loads((files / f"b189-manifest-{review[:12]}.json").read_bytes())
assert manifest["snapshot"] == review and manifest["verifiedRuntimeHashes"] == 10842

names = [
    "b187_close.py", "b187_proofs.py", "b188_publish.py", "b188_ci_run.py",
    "b188_ci_run_test.py", "b188_integration.py", "b182_checkpoint.py",
    "b185_followup_trace.py", "b184_serial_followup.py", "b183_proofs.py",
    "b183_option_dossier.py", "b183_gates.py", "b172_gates.py", "b173_local_proofs.py",
    "b180_reverse_kanji.py", "b171_reverse_kanji.py", "b181_word_reading_proof.py",
    "b173_word_reading_proof.py", "b181_meaning_regressions.py",
    "b176_meaning_regressions.py", "b173_meaning_regressions.py",
    "b181_kanji_meaning_proof.py", "b181_manifest_evidence.py",
    "b171_manifest_evidence.py", "b180_freeze.py", "b171_panel.py",
    "b184-panel-effective.py", "b186_confirmation.py", "b186_capture_initial_proofs.py",
    "b185_freeze_corrections.py", "b183_trace.py", "b182_trace.py", "b179_trace.py",
    "b177_trace.py", "b171_trace.py", "b175_integration.py", "b181_publish.py",
    "b171_publish.py", "b188-panel-effective.py",
]
names += sorted(path.name for path in files.glob("b189*")
                if path.is_file() and path.suffix in (".py", ".json", ".txt", ".kt", ".log")
                and path.name != "b189-issue-body.txt")
assert len(set(names)) == len(names)

for name in names:
    plan(files / name, f"author/{name}")
proof = json.loads((files / "b189-local-proofs.json").read_bytes())
assert len(proof["newArticleLintErrors"]) == 18
assert len(proof["verifiedLegacyStructureErrors"]) == 10
assert len(proof["newArticleLintWarnings"]) == len(proof["verifiedLegacyAliasWarnings"]) == 1
assert len(proof["preExistingLint"]["base"]["errors"]) == 2
assert len(proof["preExistingLint"]["base"]["warnings"]) == 43
assert len(proof["preExistingLint"]["draft"]["errors"]) == 2
assert len(proof["preExistingLint"]["draft"]["warnings"]) == 39
reconciliation = (files / "b189-reconciliation.md").read_bytes()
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
    "coverage. Three blind initial reviews, three original-reviewer confirmations and one "
    "bounded same-reviewer source-coverage addendum. Initial "
    "Claude's concurrent two-read response remains noncompliant and preserved; its confirmation "
    "is a complete serial correctness replay, not a diff-only check. All other tool traces "
    "and all reviewer process intervals are serial. Each initial review returned all26 new "
    "articles. Correctness returned all21 common payloads; consistency returned all69 "
    "confirmation payloads. Comprehensibility returned20 of21, then one complete previously "
    "partial family file in its addendum. Their verified union supplies all21 common payloads "
    "and all211 full families, not a fresh21-file replay. Initial "
    "GPT's label classification was sampled, not exhaustive. Its13 incorrect out-of-packet "
    "file requests and one web fetch were denied. Other unsuccessful calls and original "
    "reports remain preserved. No denied URL was retried and no permission was expanded. "
    "The access audit shows one initial GPT mistaken parent path was requested twice after "
    "denial, with no resource content returned. Broad no-denied-path-retried wording in "
    "earlier source/reviewer summaries is therefore superseded, not silently endorsed. "
    "Initial Grok did not locate some already-supplied primary entries and2464550; exact "
    "confirmation locations and full returns address that discovery limit. Delivery hashes "
    "and ranges prove evidence delivery, not comprehension, native-speaker or device acceptance."
)
ledger["integration"] = {key: value for key, value in integration.items()
                         if key not in {"reviewedPaths", "incomingPaths", "limits"}}
save(out / "provenance.json", {
    "batch": 189, "base": ledger["baseCommit"], "selectionBase": ledger["selectionBase"],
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
              reviewClosure="../n1-reviews/batch-189-closure/provenance.json")
ledger["accounting"].update(reviewClosedPendingRecordsWithCards=918, localUnreviewedDrafts=0)
ledger["finalCandidateChecks"] = {
    "snapshot": review, "contentVersion": manifest["contentVersion"], "contentValidatorErrors": 0,
    "newArticleLintErrors": 18, "verifiedLegacyStructureDiagnostics": 18,
    "newArticleLintWarnings": 1, "verifiedLegacyAliasWarnings": 1,
    "batchAudit": "passed",
    "legacyLint": "Exact base2 errors/43 warnings; reused candidate retains2 errors/39 warnings. Added metadata resolves four reference warnings on来,船,風,類. New cards produce18 obsolete fixed-schema diagnostics and one source-verified alternate-primary-array warning. Raw combined lint remains20 errors/40 warnings, not green; current validator and batch auditor pass.",
    "readingOptions": "Zero raw problems; exposure has zero production/Starter/non-name one-holder hits,16 latent collisions and one additional name-only one-holder case. Bounded ports, not arbitrary-pool or native certification.",
    "cardScopedOfferedReadings": 13, "selectedReadingRows": 13,
    "readingDispositions": 19, "dictionaryFamilies": 211,
    "reverse": "Ten meaning prompts and8 reading checks; no new meaning options or non-name reading collision. Newly reachable蒔/まき through薪 and鮎/あい through藍 are explicitly name-only.",
    "indexedPackageCheckPassed": True, "exactCommittedRuntimeHashesVerified": 10842,
    "selectorInputsEqualInitialReview": True,
    "selectorChanges": "Exact signed initial/current invariants verify13 changed bodies and zero changed headers, membership, reciprocal mappings or reused passages. Before initial review,態 changed its curated trio to月/北/小 to prevent validてい from becoming wrong through new艇; original prose, readings, curation and six meaning exclusions remain.",
    "evidence": "docs/n1-reviews/batch-189-closure/author",
}
ledger["wordQuizAudit"]["evidence"] = (
    "33 direct pairs,13200 full-pool and6600 partial-pool draws;16 word-reading targets/1600 "
    "draws and one reverse check bound to the committed manifest and all5615 word files. "
    "The complete unfiltered label dossier has39 targets/3900 draws and3668 distinct labels. "
    "No review-correction selector header changed; exact signed invariants retain all direct "
    "pairs and existing families. Sparse fixtures retain fewer choices. These are bounded "
    "ports and supplied evidence, not native or exhaustive semantic certification."
)
ledger["sources"]["reviewCorrections"]["status"] = (
    "Confirmed by all three original reviewers. Actionable findings and consequential claims "
    "reconciled; publication pending."
)
ledger["sources"]["reviewCorrections"]["confirmation"] = {
    "snapshot": review, "reports": "../n1-reviews/batch-189-closure/reports",
    "status": "All confirmation processes/tools serial, including the complete correctness replay and one-file comprehensibility completion. Noncompliant initial Claude and the repeated denied GPT parent path remain preserved. No denied resource was obtained or permission expanded.",
}
ledger["sources"]["reviewCorrections"]["reviewProcess"] += (
    " Final access audit correction: one mistaken GPT parent path was denied twice in "
    "the initial run. The earlier no-denied-path-retried wording is inaccurate; both "
    "attempts returned no resource content. No permissions expanded or denied URL retried. "
    "Grok confirmation skipped lines251-499 of one source file; a bounded same-reviewer "
    "full-file addendum completed it, preserving the original failed coverage gate."
)
ledger["limits"] = acceptance["limits"]
save(ledger_path, ledger)
print(json.dumps({"reports": len(rows), "reviewedSnapshot": review,
                  "capturedFiles": len(captured), "runtimePublished": False,
                  "publishedAdditions": 908, "remaining": 320}))
