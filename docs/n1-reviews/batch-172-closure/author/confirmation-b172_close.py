"""Archive B172 confirmations and exact integration evidence before publication."""
import hashlib
import json
import shutil
import subprocess
from pathlib import Path

from b172_panel import PROFILES

root = Path.cwd()
files = Path(__file__).parent
state = json.loads((files / "b172-panel-state.json").read_bytes())
runs = files / "b172-review-runs"
packet = Path(state["packet"])
out = root / "docs/n1-reviews/batch-172-closure"
ledger_path = root / "docs/n1-sources/batch-172-progress.json"
ledger = json.loads(ledger_path.read_bytes())
review = (runs / "followup-snapshot").read_text("ascii").strip()
git = lambda *args: subprocess.check_output(["git", "-c", "core.longpaths=true", *args]).decode().strip()
head = git("rev-parse", "HEAD")
assert git("rev-parse", "HEAD^1") == review and git("rev-parse", "HEAD^2") == ledger["baseCommit"]
assert (out / "reconciliation.md").is_file() and not (out / "provenance.json").exists()


def sha(data):
    return hashlib.sha256(data).hexdigest()


def save(path, data):
    path.write_bytes((json.dumps(data, ensure_ascii=False, indent=2) + "\n").encode())


def preserve(source, destination):
    data = source.read_bytes()
    if destination.exists():
        assert destination.read_bytes() == data, destination
    else:
        destination.parent.mkdir(exist_ok=True, parents=True)
        destination.write_bytes(data)


range_proof = json.loads((files / "b172-confirmation-range-proof.json").read_bytes())
assert range_proof["completeExactPaginatedReturn"] and not range_proof["unreturnedLines"]
assert range_proof["snapshot"] == review
assert range_proof["fileSha256"] == sha((packet / range_proof["file"]).read_bytes())
rows, last = [], ""
for stage, snapshot in (("initial", state["snapshot"]), ("followup", review)):
    for name, (model, facet) in PROFILES.items():
        trace = json.loads((runs / f"{name}-{stage}-trace.json").read_bytes())
        assert trace["snapshot"] == snapshot
        assert trace["requestedModel"] == model and trace["dispatchModels"] == trace["responseModels"] == [model]
        assert trace["maxConcurrentToolCalls"] == trace["maxToolRequestsPerResponse"] == 1
        assert last < trace["firstCall"] <= trace["lastEvent"]
        last = trace["lastEvent"]
        if stage == "initial":
            assert len(trace["completeSharedArticlesVerified"]) == 25
        elif name == "gpt":
            assert trace["confirmationFilesWithoutExactFullReturn"] == [range_proof["file"]]
            assert range_proof["reviewLogSha256"] == trace["logSha256"]
        else:
            assert not trace["confirmationFilesWithoutExactFullReturn"]
        assert sha((runs / f"{name}-{stage}.md").read_bytes()) == trace["reportSha256"]
        for suffix in (".md", "-trace.json"):
            preserve(runs / f"{name}-{stage}{suffix}", out / "reports" / f"{name}-{stage}{suffix}")
        rows.append({"stage": stage, "snapshot": snapshot, "facet": facet, "responseModel": model,
                     "dispatchModels": trace["dispatchModels"], "firstCall": trace["firstCall"],
                     "finished": last, "assistantResponses": trace["responses"],
                     "unsuccessfulToolCalls": trace["unsuccessfulToolCalls"],
                     "report": f"reports/{name}-{stage}.md", "sha256": trace["reportSha256"],
                     "trace": f"reports/{name}-{stage}-trace.json", "rawLogSha256": trace["logSha256"],
                     **({"additionalExactRangeProof": "author/b172-confirmation-range-proof.json"}
                        if stage == "followup" and name == "gpt" else {})})
for inventory_name, folder in (("inventory.json", "packet"), ("confirmation-inventory.json", "confirmation-packet")):
    inventory = json.loads((packet / inventory_name).read_bytes())
    inventory = inventory["files"] if "files" in inventory else inventory
    for name, record in inventory.items():
        source = packet / name
        assert sha(source.read_bytes()) == record["sha256"] and source.stat().st_size == record["bytes"]
        preserve(source, out / folder / name)
    preserve(packet / inventory_name, out / folder / inventory_name)
author = out / "author"
for name in ("b172-integration-evidence.json", "b172-integrated-quiz-equality.json",
             "b172-confirmation-range-proof.json", "b172_range_proof.py", "b172_panel.py",
             "b172_confirmation.py", "b172_merge_check.py", "b172_publish.py", "b172_close.py",
             "b172_trace.py", "b172_manifest_evidence.py"):
    preserve(files / name, author / ("confirmation-" + name if name.endswith(".py") else name))
preserve(files / ("b172-manifest-" + head[:12] + ".json"), author / "integrated-manifest.json")
preserve(files / "b172-local-proofs.json", author / "integrated-local-proofs.json")
for phase in ("integrated", "integrated-committed"):
    shutil.copytree(files / ("b172-gates-" + phase), author / phase)
identity = "Verified request/dispatch/response families: claude-sonnet-5.5 correctness; gpt-6.2-sol consistency and quiz safety; grok-4.7 comprehensibility. All include scoped coverage. Three serial blind initial reviews and three serial same-reviewer bounded confirmations; one tool request per response."
save(out / "provenance.json", {
    "batch": 172, "base": ledger["baseCommit"], "draftBase": state["base"],
    "initialSnapshot": state["snapshot"], "reviewedSnapshot": review, "integratedSnapshot": head,
    "reports": rows, "reviewIdentity": identity, "reconciliation": "reconciliation.md",
    "reconciliationSha256": sha((out / "reconciliation.md").read_bytes().replace(b"\r\n", b"\n")),
    "teachingDiffSha256": sha(subprocess.check_output(
        ["git", "-c", "core.quotepath=false", "diff", state["snapshot"], review, "--", "words", "kanji"])),
    "integration": ledger["integration"],
    "limits": "Original reports, exact execution provenance and packet hashes. Supplied dictionary/table evidence; bounded ports and exact native-source inspection, not native-speaker, Android or arbitrary-pool acceptance. Publication receipts are separate."
})
ledger.update(status="review closed; publication pending", initialSnapshot=state["snapshot"],
              reviewedSnapshot=review, integratedSnapshot=head,
              reviewClosure="../n1-reviews/batch-172-closure/provenance.json")
ledger["accounting"].update(reviewClosedPendingRecordsWithCards=748, localUnreviewedDrafts=0)
ledger["finalCandidateChecks"] = {
    "snapshot": head, "contentVersion": json.loads((root / "manifest.json").read_bytes())["contentVersion"],
    "contentValidatorErrors": 0, "newArticleLintErrors": 0, "newArticleLintWarnings": 0,
    "batchAudit": "passed", "legacyLint": "Ten unchanged reading-row omissions on five reused cards; final scoped rerun after the integration commit.",
    "staticReadingOptions": "One conservative unreachable 挑/トウ flag; not hidden or relabeled as exit zero.",
    "integratedQuizOutputsEqualReviewedOutputs": True, "allLocalPackagingBudgetsPassed": True,
    "exactCommittedRuntimeHashesVerified": 10241,
    "evidence": "docs/n1-reviews/batch-172-closure/author"
}
ledger["limits"] = [
    "Blind facet reviews and bounded confirmations with supplied source evidence; no native-speaker, phone, Android or whole-set acceptance.",
    "Ten pre-existing scoped legacy-lint omissions, the conservative static reading flag and lexical-boundary scanner flags remain explicit.",
    "Reading reachability is bounded to the retained ports and supplied inventory/pools; native-source deduplication inspection is not an Android draw.",
    "Android #147's existing rare-glyph compatibility gap remains separate; no checked RareHan codepoints occur in the 25 new articles."
]
save(ledger_path, ledger)
print(json.dumps({"reports": len(rows), "reviewedSnapshot": review, "integratedSnapshot": head,
                  "runtimePublished": False, "publishedAdditions": 738, "remaining": 490}))
