"""Archive B180 only after all original reviewers' bounded final confirmations."""
import ast
import hashlib
import json
import subprocess
from pathlib import Path

from b180_panel import PROFILES

root = Path.cwd()
files = Path(__file__).parent
state = json.loads((files / "b180-panel-state.json").read_bytes())
final_state = json.loads((files / "b180-final-state.json").read_bytes())
runs = files / "b180-review-runs"
packet = Path(state["packet"])
out = root / "docs" / "n1-reviews" / "batch-180-closure"
ledger_path = root / "docs" / "n1-sources" / "batch-180-progress.json"
ledger = json.loads(ledger_path.read_bytes())
review = final_state["snapshot"]
head = subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip()
integration = json.loads((files / "b180-final-integration-evidence.json").read_bytes())
assert integration["reviewedSnapshot"] == head == review
assert integration["upstream"] == ledger["baseCommit"] and not integration["merged"]
assert (out / "reconciliation.md").is_file() and not (out / "provenance.json").exists()


def sha(data):
    return hashlib.sha256(data).hexdigest()


def save(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")


def preserve(source, destination):
    data = source.read_bytes()
    if destination.exists():
        assert destination.read_bytes() == data, destination
    else:
        destination.parent.mkdir(exist_ok=True, parents=True)
        destination.write_bytes(data)


rows, last = [], ""
stages = (("initial", state["snapshot"]),
          ("followup", (runs / "followup-snapshot").read_text("ascii").strip()),
          ("final", review))
for stage, snapshot in stages:
    for name, (model, facet) in PROFILES.items():
        trace = json.loads((runs / f"{name}-{stage}-trace.json").read_bytes())
        assert trace["snapshot"] == snapshot
        assert trace["requestedModel"] == model and trace["dispatchModels"] == trace["responseModels"] == [model]
        assert trace["maxConcurrentToolCalls"] == trace["maxToolRequestsPerResponse"] == 1
        assert last < trace["firstCall"] <= trace["lastEvent"]
        last = trace["lastEvent"]
        if stage == "initial":
            assert len(trace["completeSharedArticlesVerified"]) == 30
        else:
            assert not trace["confirmationFilesWithoutExactFullReturn"]
            if stage == "final":
                assert len(trace["confirmationFilesVerified"]) == 8
        assert sha((runs / f"{name}-{stage}.md").read_bytes()) == trace["reportSha256"]
        for suffix in (".md", "-trace.json", "-receipt.json"):
            preserve(runs / f"{name}-{stage}{suffix}", out / "reports" / f"{name}-{stage}{suffix}")
        rows.append({
            "stage": stage, "snapshot": snapshot, "facet": facet, "responseModel": model,
            "dispatchModels": trace["dispatchModels"], "firstCall": trace["firstCall"],
            "finished": last, "assistantResponses": trace["responses"],
            "unsuccessfulToolCalls": trace["unsuccessfulToolCalls"],
            "report": f"reports/{name}-{stage}.md", "sha256": trace["reportSha256"],
            "trace": f"reports/{name}-{stage}-trace.json", "rawLogSha256": trace["logSha256"],
        })
for directory, inventory_name, folder in (
    (packet, "inventory.json", "packet"),
    (packet, "confirmation-inventory.json", "confirmation-packet"),
    (Path(final_state["packet"]), "confirmation-inventory.json", "final-confirmation-packet"),
):
    inventory = json.loads((directory / inventory_name).read_bytes())
    inventory = inventory["files"] if "files" in inventory else inventory
    for name, record in inventory.items():
        source = directory / name
        assert sha(source.read_bytes()) == record["sha256"] and source.stat().st_size == record["bytes"]
        preserve(source, out / folder / name)
    preserve(directory / inventory_name, out / folder / inventory_name)
author = out / "author"
for name in (
    "b180-final-integration-evidence.json", "b180-final-quiz-equality.json",
    "b180_final_integration.py", "b180_final_equality.py", "b180_close.py",
    "b180_publish.py", "b180_trace.py", "b180_final_trace.py", "b180_manifest_evidence.py",
    "b180_gate_equality.py", "b180_confirmation.py", "b180_final_packet.py",
    "b180_sync_review.py", "b180_final_source_update.py",
    "b180_review_meaning.py", "b180-review-meaning-regressions.json",
    "b180-meaning-regressions.json", "b180-reverse-kanji.json",
    "b180-bonno-proof-corrected.json", "b180_bonno_corrected.py",
    "b180-execution-notes.json", "b180-followup-source-recheck.json",
):
    preserve(files / name, author / ("confirmation-" + name if name.endswith(".py") else name))
preserve(files / "b180-final-integration-evidence.json", author / "b180-integration-evidence.json")
preserve(files / "b180-integration-evidence.json", author / "first-integration-evidence.json")
preserve(files / f"b180-manifest-{head[:12]}.json", author / "integrated-manifest.json")
preserve(files / "b180-local-proofs.json", author / "retained-local-proofs.json")
preserve(files / "b180-word-reading-proof.json", author / "integrated-word-reading-proof.json")
preserve(files / "b180-packages-final.txt", author / "integrated-packages.txt")
preserve(files / "b180-tests-author.txt", author / "author-tool-tests.txt")
preserve(files / "b180-validation-final.txt", author / "integrated-validation.txt")
for path in (files / "b180-gates-final-committed").iterdir():
    preserve(path, author / "integrated-committed" / path.name)
equality = json.loads((files / "b180-final-quiz-equality.json").read_bytes())
assert equality["allComparedOutputsEqual"] and equality["integratedSnapshot"] == head
proof = json.loads((files / "b180-local-proofs.json").read_bytes())
assert not proof["newArticleLintErrors"] and not proof["newArticleLintWarnings"]
assert len(proof["preExistingLint"]["draft"]["errors"]) == 11
assert len(proof["preExistingLint"]["draft"]["warnings"]) == 45
budget = ast.literal_eval((files / "b180-gates-final-committed" / "budget.txt").read_text("utf-8").splitlines()[-1])
identity = (
    "Verified request/dispatch/response families: claude-sonnet-5.5 correctness; "
    "gpt-6.2-sol consistency and quiz safety; grok-4.7 comprehensibility. "
    "All include scoped coverage. Three serial blind initial reviews, three original-reviewer "
    "confirmations and three narrow final confirmations; one tool request per response.")
ledger["integration"] = {key: value for key, value in integration.items()
                         if key not in {"reviewedPaths", "incomingPaths", "limits"}}
save(out / "provenance.json", {
    "batch": 180, "base": ledger["baseCommit"], "draftBase": state["base"],
    "initialSnapshot": state["snapshot"], "firstCorrectionSnapshot": stages[1][1],
    "reviewedSnapshot": review, "integratedSnapshot": head,
    "reports": rows, "reviewIdentity": identity, "reconciliation": "reconciliation.md",
    "reconciliationSha256": sha((out / "reconciliation.md").read_bytes().replace(b"\r\n", b"\n")),
    "teachingDiffSha256": sha(subprocess.check_output(
        ["git", "-c", "core.quotepath=false", "diff", state["snapshot"], review, "--", "words", "kanji"])),
    "integration": ledger["integration"],
    "limits": "Original reports, exact execution provenance and packet hashes. Supplied dictionary/table evidence; bounded ports and native-source inspection, not native-speaker, Android or arbitrary-pool acceptance. Public-source fetch restrictions and capture-time pending evidence labels are retained. The final reports resolve those evidence gaps; publication receipts are separate.",
})
ledger.update(status="review closed; publication pending", initialSnapshot=state["snapshot"],
              firstCorrectionSnapshot=stages[1][1], reviewedSnapshot=review, integratedSnapshot=head,
              reviewClosure="../n1-reviews/batch-180-closure/provenance.json")
ledger["accounting"].update(reviewClosedPendingRecordsWithCards=828, localUnreviewedDrafts=0)
ledger["finalCandidateChecks"] = {
    "snapshot": head, "contentVersion": json.loads((root / "manifest.json").read_bytes())["contentVersion"],
    "contentValidatorErrors": 0, "newArticleLintErrors": 0, "newArticleLintWarnings": 0,
    "batchAudit": "passed", "toolTestsPassed": 488,
    "toolTestsScope": "The original author suite on unchanged tooling. Content, exact-commit package checks and affected quiz/reading gates were rerun after corrections; no new tooling-suite execution is implied.",
    "legacyLint": "Eleven inherited reading-row errors and 45 surviving warnings; thirty new articles lint-clean. Five missing-Metadata warnings were removed from the base's fifty.",
    "staticReadingOptions": "The older superset retains 漸/ざん. Exact full, Starter and one-holder pools have no drawable collision; twenty-nine recorded padding regressions remain.",
    "readingExposure": "Zero production, Starter-only or one-holder hits, including name-only checks; five latent nondrawable inventory collisions. Eleven reverse meaning prompts and fourteen reverse reading checks found no newly reachable collisions.",
    "integratedQuizOutputsEqualReviewedOutputs": True,
    "indexedPackageCheckPassed": True, "localLegacyZipWarnings": budget["legacyZipWarnings"],
    "exactCommittedRuntimeHashesVerified": 10505,
    "evidence": "docs/n1-reviews/batch-180-closure/author",
}
ledger["wordQuizAudit"]["evidence"] = (
    "52 direct pairs, 20800 full-pool and 10400 four-word partial-pool draws. "
    "The two additions have separate actual-initial 800 full/400 partial draws and no new cutoff labels. "
    "漸次/着々 was full-pool reachable both ways; 煩う/憂慮 was only reproduced in the two bounded partial pools. "
    "GPT inspected the complete 1597-label 煩悩 full-pool tier and finite bound, establishing no actionable second answer "
    "within that exact default selector. All selector metadata is unchanged by the final prose-only correction. "
    "Exact-string reading proofs remain separate; no native or arbitrary-pool claim.")
ledger["reviewCorrections"]["confirmation"] = {
    "snapshot": review, "reports": "../n1-reviews/batch-180-closure/reports",
    "status": "All three original reviewers completed the first and narrow final confirmations. Literal mapping and exact quotation gaps resolved on supplied evidence; original denied accesses retained.",
}
ledger["finalCorrection"]["status"] = "Confirmed by the original three reviewers; publication pending."
ledger["sources"]["priorityDecision"] = ledger["sources"]["priorityDecision"].replace(
    "requires independent review", "was accepted in the retained independent reviews")
ledger["limits"] = [
    "Blind facet reviews and bounded confirmations with supplied source evidence; no native-speaker, phone, Android or whole-set acceptance.",
    "Eleven inherited scoped lint errors and 45 surviving warnings remain; all thirty new articles are lint-clean.",
    "The conservative 漸/ざん inventory remains; exact tested pools cannot draw it. Meaning exclusions do not protect reading choices, whose builder uses exact-string deduplication.",
    "The Bonno finite bound applies only to the exact full All-word pool/default four-option selector. Bounded ports and samples are not native or arbitrary-pool execution.",
    "Author source rechecks are not relabeled as reviewers' fresh inspections. Original reports, failed accesses, and earlier pending evidence records remain.",
    "Android #147's existing rare-glyph compatibility gap remains separate; no checked RareHan codepoints occur in the thirty new articles.",
]
save(ledger_path, ledger)
print(json.dumps({"reports": len(rows), "reviewedSnapshot": review, "integratedSnapshot": head,
                  "runtimePublished": False, "publishedAdditions": 818, "remaining": 410}))
