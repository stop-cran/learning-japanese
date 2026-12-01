"""Archive B174's exact review provenance and integrated candidate."""
import hashlib
import json
import subprocess
from pathlib import Path
from b174_panel import PROFILES

root = Path.cwd()
files = Path(__file__).parent
state = json.loads((files / "b174-panel-state.json").read_bytes())
runs = files / "b174-review-runs"
packet = Path(state["packet"])
out = root / "docs/n1-reviews/batch-174-closure"
ledger_path = root / "docs/n1-sources/batch-174-progress.json"
ledger = json.loads(ledger_path.read_bytes())
review = (runs / "followup-snapshot").read_text("ascii").strip()
git = lambda *args: subprocess.check_output(["git", "-c", "core.longpaths=true", *args]).decode().strip()
head = git("rev-parse", "HEAD")
integration = json.loads((files / "b174-integration-evidence.json").read_bytes())
assert integration["reviewedSnapshot"] == review and integration["upstream"] == ledger["baseCommit"]
assert integration["merged"] and git("rev-parse", "HEAD^1") == review
assert git("rev-parse", "HEAD^2") == ledger["baseCommit"]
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
for stage, snapshot in (("initial", state["snapshot"]), ("followup", review)):
    for name, (model, facet) in PROFILES.items():
        trace = json.loads((runs / f"{name}-{stage}-trace.json").read_bytes())
        assert trace["snapshot"] == snapshot
        assert trace["requestedModel"] == model and trace["dispatchModels"] == trace["responseModels"] == [model]
        assert trace["maxConcurrentToolCalls"] == trace["maxToolRequestsPerResponse"] == 1
        assert last < trace["firstCall"] <= trace["lastEvent"]
        last = trace["lastEvent"]
        if stage == "initial":
            assert len(trace["completeSharedArticlesVerified"]) == 21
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
for name in ("b174-integration-evidence.json", "b174-integrated-quiz-equality.json",
             "b174_confirmation.py", "b174_integration.py", "b174_integrated_equality.py",
             "b174_close.py", "b174_publish.py", "b174_trace.py", "b174_manifest_evidence.py"):
    preserve(files / name, author / ("confirmation-" + name if name.endswith(".py") else name))
preserve(files / f"b174-manifest-{head[:12]}.json", author / "integrated-manifest.json")
preserve(files / "b174-local-proofs.json", author / "integrated-local-proofs.json")
preserve(files / "b174-word-reading-proof.json", author / "integrated-word-reading-proof.json")
preserve(files / "b174-packages-integrated.txt", author / "integrated-packages.txt")
for path in (files / "b174-gates-integrated-committed").iterdir():
    preserve(path, author / "integrated-committed" / path.name)
equality = json.loads((files / "b174-integrated-quiz-equality.json").read_bytes())
assert equality["allComparedOutputsEqual"] and equality["integratedSnapshot"] == head
identity = "Verified request/dispatch/response families: claude-sonnet-5.5 correctness; gpt-6.2-sol consistency and quiz safety; grok-4.7 comprehensibility. All include scoped coverage. Three serial blind initial reviews and three serial same-reviewer bounded confirmations; one tool request per response."
save(out / "provenance.json", {
    "batch": 174, "base": ledger["baseCommit"], "draftBase": state["base"],
    "initialSnapshot": state["snapshot"], "reviewedSnapshot": review, "integratedSnapshot": head,
    "reports": rows, "reviewIdentity": identity, "reconciliation": "reconciliation.md",
    "reconciliationSha256": sha((out / "reconciliation.md").read_bytes().replace(b"\r\n", b"\n")),
    "teachingDiffSha256": sha(subprocess.check_output(
        ["git", "-c", "core.quotepath=false", "diff", state["snapshot"], review, "--", "words", "kanji"])),
    "integration": ledger["integration"],
    "limits": "Original reports, exact execution provenance and packet hashes. Supplied dictionary/table evidence; bounded ports and exact native-source inspection, not native-speaker, Android or arbitrary-pool acceptance. Public-source fetch restrictions are retained. Publication receipts are separate."
})
ledger.update(status="review closed; publication pending", initialSnapshot=state["snapshot"],
              reviewedSnapshot=review, integratedSnapshot=head,
              reviewClosure="../n1-reviews/batch-174-closure/provenance.json")
ledger["accounting"].update(reviewClosedPendingRecordsWithCards=768, localUnreviewedDrafts=0)
ledger["finalCandidateChecks"] = {
    "snapshot": head, "contentVersion": json.loads((root / "manifest.json").read_bytes())["contentVersion"],
    "contentValidatorErrors": 0, "newArticleLintErrors": 0, "newArticleLintWarnings": 0,
    "batchAudit": "passed",
    "legacyLint": "Three pre-existing reading-row omissions on 打 and 19 surviving pre-existing warnings; exact-base comparison and committed integrated rerun.",
    "staticReadingOptions": "zero problems",
    "readingExposure": "zero production, Starter-only or ordinary/non-name one-holder hits; two latent nondrawable inventory collisions and one name-only one-holder hit retained",
    "integratedQuizOutputsEqualReviewedOutputs": True,
    "indexedPackageCheckPassed": True, "localLegacyZipWarnings": [],
    "exactCommittedRuntimeHashesVerified": 10309,
    "evidence": "docs/n1-reviews/batch-174-closure/author"
}
ledger["limits"] = [
    "Blind facet reviews and bounded confirmations with supplied source evidence; no native-speaker, phone, Android or whole-set acceptance.",
    "Three pre-existing scoped legacy-lint errors, 19 surviving baseline warnings and lexical-boundary scanner flags remain explicit.",
    "Reading reachability is bounded to retained ports and supplied inventory/pools. Exact-string proofs and sampled partial-pool word regressions are not native execution.",
    "Reviewer public fetches were denied; the author's precise public-source rechecks are not relabeled as reviewers' independent fresh inspections.",
    "Android #147's existing rare-glyph compatibility gap remains separate; no checked RareHan codepoints occur in the 21 new articles."
]
save(ledger_path, ledger)
print(json.dumps({"reports": len(rows), "reviewedSnapshot": review, "integratedSnapshot": head,
                  "runtimePublished": False, "publishedAdditions": 758, "remaining": 470}))
