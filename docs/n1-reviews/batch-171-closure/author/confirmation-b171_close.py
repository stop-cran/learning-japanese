"""Archive completed B171 confirmations and close the verified integrated candidate."""
import hashlib
import json
import shutil
import subprocess
from pathlib import Path

from b171_panel import PROFILES

root = Path.cwd()
files = Path(__file__).parent
state = json.loads((files / "b171-panel-state.json").read_bytes())
runs = files / "b171-review-runs"
packet = Path(state["packet"])
out = root / "docs/n1-reviews/batch-171-closure"
ledger_path = root / "docs/n1-sources/batch-171-progress.json"
ledger = json.loads(ledger_path.read_bytes())
review = (runs / "followup-snapshot").read_text("ascii").strip()
git = lambda *args: subprocess.check_output(["git", "-c", "core.longpaths=true", *args]).decode().strip()
head = git("rev-parse", "HEAD")
assert git("rev-parse", "HEAD^1") == review and git("rev-parse", "HEAD^2") == ledger["baseCommit"]
assert (out / "reconciliation.md").is_file()
assert not (out / "provenance.json").exists()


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
            assert len(trace["completeSharedArticlesVerified"]) == 20
        else:
            assert not trace["confirmationFilesWithoutExactFullReturn"]
        report = runs / f"{name}-{stage}.md"
        assert sha(report.read_bytes()) == trace["reportSha256"]
        for suffix in (".md", "-trace.json"):
            preserve(runs / f"{name}-{stage}{suffix}", out / "reports" / f"{name}-{stage}{suffix}")
        rows.append({"stage": stage, "snapshot": snapshot, "facet": facet, "responseModel": model,
                     "dispatchModels": trace["dispatchModels"], "firstCall": trace["firstCall"],
                     "finished": last, "assistantResponses": trace["responses"],
                     "unsuccessfulToolCalls": trace["unsuccessfulToolCalls"],
                     "report": f"reports/{name}-{stage}.md", "sha256": trace["reportSha256"],
                     "trace": f"reports/{name}-{stage}-trace.json", "rawLogSha256": trace["logSha256"]})
for inventory_name, folder in (("inventory.json", "packet"), ("confirmation-inventory.json", "confirmation-packet")):
    inventory = json.loads((packet / inventory_name).read_bytes())
    inventory = inventory["files"] if "files" in inventory else inventory
    for name, record in inventory.items():
        source = packet / name
        assert sha(source.read_bytes()) == record["sha256"] and source.stat().st_size == record["bytes"]
        preserve(source, out / folder / name)
    preserve(packet / inventory_name, out / folder / inventory_name)
author = out / "author"
for name in ("b171-integration-evidence.json", "b171-integrated-quiz-equality.json",
             "b171-integrated-tests.txt", "b171-integrated-packages.txt", "b171_panel.py",
             "b171_confirmation.py", "b171_merge_check.py", "b171_publish.py", "b171_close.py"):
    preserve(files / name, author / ("confirmation-" + name if name.endswith(".py") else name))
preserve(files / "b171_trace.py", author / "confirmation-trace.py")
preserve(files / ("b171-manifest-" + head[:12] + ".json"), author / "integrated-manifest.json")
shutil.copytree(files / "b171-gates-integrated", author / "integrated")
(out / ".gitattributes").write_bytes(b"reports/* -text\npacket/** -text\nconfirmation-packet/** -text\n")
identity = "Verified requested/dispatch/response families: claude-sonnet-5.5 correctness; gpt-6.2-sol consistency and quiz safety; grok-4.7 comprehensibility. All include scoped coverage. Three serial blind initial reviews and three serial same-reviewer bounded confirmations; one tool request per response."
save(out / "provenance.json", {
    "batch": 171, "base": ledger["baseCommit"], "draftBase": state["base"],
    "initialSnapshot": state["snapshot"], "reviewedSnapshot": review, "integratedSnapshot": head,
    "reports": rows, "reviewIdentity": identity, "reconciliation": "reconciliation.md",
    "reconciliationSha256": sha((out / "reconciliation.md").read_bytes()),
    "teachingDiffSha256": sha(subprocess.check_output(
        ["git", "-c", "core.quotepath=false", "diff", state["snapshot"], review, "--", "words", "kanji"])),
    "integration": ledger["integration"],
    "limits": "Complete original reports, verified execution provenance and packet hashes. Supplied dictionary/table evidence; bounded ports, not native-speaker, Android or arbitrary-pool acceptance. Publication receipts are separate."
})
ledger.update(status="review closed; publication pending", initialSnapshot=state["snapshot"],
              reviewedSnapshot=review, integratedSnapshot=head,
              reviewClosure="../n1-reviews/batch-171-closure/provenance.json")
ledger["accounting"].update(reviewClosedPendingRecordsWithCards=738, localUnreviewedDrafts=0)
ledger["draftValidation"]["independentReview"] = "Initial findings and bounded confirmations are closed in the linked reviewClosure; publication remains pending."
ledger["finalCandidateChecks"] = {
    "snapshot": head, "contentVersion": json.loads((root / "manifest.json").read_bytes())["contentVersion"],
    "contentValidatorErrors": 0, "toolingTests": 485, "newArticleLintErrors": 0,
    "newArticleLintWarnings": 0, "batchAudit": "passed",
    "metadataScan": "One intentional surname/common-noun homograph report and four substring-only reports.",
    "legacyLint": "Two unchanged baseline reading-row omissions, reproduced at integrated upstream and candidate.",
    "integratedQuizOutputsEqualReviewedOutputs": True, "localPackageReproducibilityAndVerification": "passed",
    "evidence": "docs/n1-reviews/batch-171-closure/author"
}
ledger["limits"] = [
    "Blind facet reviews and bounded confirmations with supplied dictionary/table evidence; no native-speaker, phone, Android or whole-set acceptance.",
    "Two pre-existing legacy-lint omissions, the names-source scanner exception and substring flags remain explicitly recorded.",
    "Reading reachability is bounded to the retained ports and supplied inventory/pools; name-only cases remain outside nanori scope.",
    "Android #147's existing rare-glyph compatibility gap remains separate; no rare-range code points were found in the twenty new articles.",
]
save(ledger_path, ledger)
print(json.dumps({"reports": len(rows), "reviewedSnapshot": review, "integratedSnapshot": head,
                  "runtimePublished": False, "publishedAdditions": 728, "remaining": 500}))
