"""Archive B199 after all three confirmations and explicit evidence reconciliation."""
import hashlib
import json
import subprocess
from datetime import datetime
from pathlib import Path

F, root = Path(__file__).parent, Path.cwd()
initial = "a889f372d60b56792c7d8e768c6448e7d799aaf5"
final = "f5fc27a3df6fbe6d2e01dc3f61560ee24e47c8b7"
base = "8be6fc0e22dc1a0eea45ad2467f9b73316adb79b"
version = "863bba5d5ea68add"
sha = lambda data: hashlib.sha256(data).hexdigest()
encode = lambda obj: (json.dumps(obj, ensure_ascii=False, indent=2) + "\n").encode()
load = lambda path: json.loads(path.read_bytes())
git = lambda *a: subprocess.check_output(
    ["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false", *a]).decode().strip()
assert git("rev-parse", "HEAD") == final and not git("status", "--porcelain")
assert git("rev-parse", "HEAD^") == initial and git("rev-parse", "HEAD^^") == base
assert git("rev-parse", "origin/main") == base
acceptance = load(F / "b199-acceptance.json")
assert acceptance["snapshot"] == final and acceptance["initialSnapshot"] == initial
assert acceptance["reviewsAccepted"] == ["correctness", "consistency", "comprehensibility"]
assert acceptance["actionableOpenFindings"] == acceptance["pendingReportClarifications"] == []
ledger_path = root / "docs/n1-sources/batch-199-progress.json"
ledger = load(ledger_path)
assert ledger["baseCommit"] == ledger["selectionBase"] == base
assert ledger["status"] == "unreviewed draft" and not ledger["runtimePublished"]
manifest = load(root / "manifest.json")
assert manifest["contentVersion"] == version
destination = root / "docs/n1-reviews/batch-199-closure"
assert not destination.exists()
artifacts = {
    ".gitattributes": b"reports/** -text\nevidence/** -text\nauthor/** -text\n",
    "acceptance.json": encode(acceptance),
    "reconciliation.md": (F / "b199_reconciliation.md").read_bytes().replace(b"\r\n", b"\n"),
}


def add(name, path):
    data = path.read_bytes()
    assert name not in artifacts or artifacts[name] == data, name
    artifacts[name] = data


def add_tree(source, target, inventory=False):
    directory = F / source
    if inventory:
        rows = load(directory / "inventory.json")
        for name, row in rows.items():
            assert sha((directory / name).read_bytes()) == row["sha256"], (source, name)
        paths = [directory / name for name in rows] + [directory / "inventory.json"]
    else:
        paths = sorted(path for path in directory.rglob("*") if path.is_file())
        assert paths, source
        allowed = {".json", ".txt", ".log", ".py", ".kt", ".md", ".png", ".diff", ".xml"}
        assert all(path.suffix in allowed for path in paths), source
    for path in paths:
        add(target + "/" + path.relative_to(directory).as_posix(), path)


recheck = load(F / "b199-correctness-execution-recheck.json")
assert recheck["snapshot"] == initial
assert recheck["maxCallsPerRecheckResponse"] == 1 and not recheck["recheckOverlappingCalls"]
assert not recheck["sharedSampleMissingAfterExcludingOverlappedCalls"]
assert {row["file"] for row in recheck["serialRecheckedFiles"]} == {
    "quiz-readingDispositions-01.txt", "common-04.txt"}
reports, intervals, counts = [], [], {}
for facet, model in (("correctness", "claude-opus-5.5"),
                     ("consistency", "gpt-6.2-sol"),
                     ("comprehensibility", "gemini-4-neon")):
    counts[facet] = {}
    for stage, snapshot, folder in (
        ("initial", initial, "b199-review-runs"),
        ("confirmation", final, "b199-confirmation-runs"),
    ):
        chosen = acceptance["receipts"][facet][stage]
        path = F / chosen["path"]
        assert path.parent == F / folder and sha(path.read_bytes()) == chosen["sha256"]
        receipt = load(path)
        assert receipt["snapshot"] == snapshot and receipt["facet"] == facet
        assert receipt["requestedModel"] == receipt["selectedModel"] == model
        assert set(receipt["observedResponseModels"]) == {model}
        assert not receipt["commonMissing"] and receipt["reports"]
        if facet == "correctness" and stage == "initial":
            assert receipt["eventSha256"] == recheck["eventEndSha256"]
            assert receipt["maxCallsPerResponse"] == 2
            assert receipt["overlappingCalls"] == ["toolu_015YhN8RQS3ZXYkmsVaP38a5"]
        else:
            assert receipt["maxCallsPerResponse"] == 1 and not receipt["overlappingCalls"]
        counts[facet][stage] = receipt["observedResponseModels"][model]
        if facet == "comprehensibility" and stage == "confirmation":
            binding = load(F / "b199-confirm-f5fc27a3df6f/render-binding.json")
            expected_images = {
                ("render/" if "render" in Path(image["path"]).parent.name else "scroll/")
                + Path(image["path"]).name: image["sha256"]
                for article in binding["changedBodies"] for image in article["images"]
            }
            returned_images = {
                view["source"]: view["sha256"] for view in receipt["views"] if view.get("image")
            }
            assert len(expected_images) == 19 and returned_images == expected_images
        name = f"reports/{facet}-{stage}-receipt.json"
        add(name, path)
        for number, item in enumerate(receipt["reports"], 1):
            report_path = F / folder / f"{facet}-report-{number}.md"
            assert sha(report_path.read_bytes()) == item["sha256"]
            report_name = f"reports/{facet}-{stage}-report-{number}.md"
            add(report_name, report_path)
            reports.append({
                "facet": facet, "snapshot": snapshot, "responseModel": model,
                "stage": "execution erratum and bounded recheck" if stage == "initial" and number > 1 else stage,
                "report": report_name, "sha256": item["sha256"],
                "receipt": name, "receiptSha256": chosen["sha256"],
            })
        for timing in receipt["timings"]:
            start, end = [datetime.fromisoformat(timing[key]) for key in ("start", "end")]
            assert end >= start
            intervals.append((start, end, receipt["sessionId"], facet, stage, timing["id"]))
    for path in (F / "b199-review-runs").glob(facet + "-*-receipt.json"):
        add("reports/raw-" + path.name, path)
active = []
for start, end, session, facet, stage, call in sorted(intervals):
    active = [row for row in active if row[1] > start]
    assert all(row[2] == session for row in active), ("Cross-reviewer overlap", facet, stage, call)
    active.append((start, end, session))

for source, target in (
    ("b199-packet-a889f372d60b", "initial-packet"),
    ("b199-mechanical-a889f372d60b", "initial-mechanical"),
    ("b199-confirm-f5fc27a3df6f", "confirmation"),
):
    add_tree(source, "evidence/" + target, inventory=True)
expected = {"audit": 0, "quiz_safety": 0, "reading_exposure": 0, "reading_options": 1,
            "lint": 1, "meta_scan": 0, "word_quiz": 0, "budget": 0, "grammar": 0}
assert load(F / "b199-gates-candidate/results.json") == expected
assert load(F / "b199-gates-review/results.json") == expected | {"audit": 1}
assert load(F / "b199-review-checks/audit-after-ledger-sync.json")["manifestFresh"]
for source in (
    "b199-gates-initial", "b199-initial-proofs", "b199-gates-author-final",
    "b199-gates-candidate", "b199-gates-review", "b199-review-checks",
    "b199-readability-reconciliation-d8e321350e32b0bd",
    "b199-review-readability-reconciliation-863bba5d5ea68add",
):
    add_tree(source, "evidence/" + source)
for folder, content_version, count in (
    ("b199-render-author-final", "d8e321350e32b0bd", 76),
    ("b199-scroll-author-final", "d8e321350e32b0bd", 23),
    ("b199-render-corrected", version, 14),
    ("b199-review-scroll", version, 5),
):
    result = load(F / folder / "results.json")
    assert result["contentVersion"] == content_version
    records = result.get("captures", result.get("records"))
    assert len(records) == count
    for row in records:
        assert sha((F / folder / row["screenshot"]).read_bytes()) == row["screenshotSha256"]
        if "scroll" in folder:
            assert row["returnedToStart"] and all(cell["fits"] for cell in row["after"]["lastColumn"])
    add_tree(folder, "evidence/" + folder)
for folder in ("b199-preview", "b199-review-preview"):
    add("evidence/" + folder + "-inventory.json", F / folder / "inventory.json")
for name in (
    "b199-author-draft-initial.json", "b199-author-draft-reading-corrected.json",
    "b199-author-draft-overlap-corrected.json", "b199-author-draft-author-final.json",
    "b199-author-candidate.diff", "b199-document-round-0.json", "b199-document-round-1.json",
    "b199-document-round-2.json", "b199-document-round-3.json",
    "b199-local-draft-a889f372d60b.json", "b199-local-corrections-f5fc27a3df6f.json",
    "b199-freeze-a889f372d60b.json", "b199-panel-state.json",
    "b199-correctness-initial-dispositions.json", "b199-correctness-execution-recheck.json",
    "b199-correctness-source-confirmation.json", "b199-base-census.json",
    "b199-evidence/author-final-binding.json", "b199-native-source-binding.json",
    "b199-local-proofs.json", "b199-word-reading-proof.json", "b199-kanji-meaning-proof.json",
    "b199-meaning-regressions.json", "b199-reverse-kanji.json", "b199-unguarded-meaning.json",
    "b199-overlap-regression-before.json", "b199-overlap-regression-after.json",
    "b199-reading-regression-initial.json", "b199-reading-regression-proposal.json",
    "b199-reading-regression-applied.json", "b199-reading-regression-author-final.json",
    "b199-reading-reconciliation.json", "b199-meta-delta-d8e321350e32b0bd.json",
    "b199-meta-context-d8e321350e32b0bd.json", "b199-readability-d06edc83c7a1a3a0.json",
    "b199-readability-d8e321350e32b0bd.json", "b199-readability-976b93ede9c97c83.json",
    "b199-review-readability-863bba5d5ea68add.json",
    "b199-manifest-a889f372d60b.json", "b199-package-check-a889f372d60b.txt",
    "b199-manifest-f5fc27a3df6f.json", "b199-package-check-f5fc27a3df6f.txt",
    "b199-review-pairs-before.json", "b199-review-pairs-before.log",
    "b199-review-pairs-after.json", "b199-review-pairs-committed.json",
    "b199-review-family-selection.json", "b199-review-families.xml",
    "b199-review-validate.txt", "b199-review-build-manifest.txt",
):
    add("evidence/" + Path(name).name, F / name)
binding = load(F / "b199-native-source-binding.json")
native = Path(binding["sourceDirectory"])
for row in binding["sourceFiles"]:
    path = native / Path(row["path"]).name
    assert sha(path.read_bytes()) == row["sha256"]
    add("evidence/native-callers/" + path.name, path)
for name, digest in binding["retrievalReceipts"].items():
    assert sha((native / name).read_bytes()) == digest
    add("evidence/native-callers/" + name, native / name)
for name in (
    "b199_close.py", "b199_acceptance.py", "b199_publish.py",
    "b199-publication-effective.py", "b199_checkpoint.py",
    "b199_review_receipt.py", "b193_review_receipt.py", "b199_confirmation_receipt.py",
    "b199_confirm_packet.py", "b199_source_confirmation_receipt.py",
    "b199_prepare_review_corrections.py", "b199_sync_review_ledger.py",
    "b199_committed_review_checks.py", "b199_review_pair_regression.py",
    "b199_review_readability.py", "b199_review_preview.py", "b199_review_capture.py",
    "b199_review_scroll.py", "b199_freeze.py", "b199_bind_native.py", "b199_packet.py",
    "b199_mechanical_packet.py", "b199_author_binding.py", "b199_unguarded_meaning.py",
    "b199_commit_draft.py", "b199_base_census.py", "b199_execution_recheck.py",
    "b199_reading_reconciliation.py", "b199_meta_context.py",
):
    add("author/" + name, F / name)
proof = load(F / "b199-manifest-f5fc27a3df6f.json")
assert proof["snapshot"] == final and proof["contentVersion"] == version
assert proof["verifiedRuntimeHashes"] == 11189 and not proof["missingOrMismatchedRuntimePaths"]
paths = git("diff", "--name-only", base, final).splitlines()
runtime = [name for name in paths if name.startswith(("kanji/", "words/", "strokes/", "articles/"))
           or name == "manifest.json"]
artifacts["author/b199-integration-evidence.json"] = encode({
    "reviewedSnapshot": final, "integratedSnapshot": final, "baseCommit": base,
    "merged": False, "reviewedPaths": runtime,
    "limits": "No integration merge: upstream equals the original selection base.",
})
artifacts["provenance.json"] = encode({
    "schemaVersion": 1, "batch": 199, "governingIssue": 60, "baseCommit": base,
    "selectionBase": base, "initialSnapshot": initial, "reviewedSnapshot": final,
    "contentVersion": version, "runtimePublished": False,
    "reviewIdentity": "B199 blind Opus correctness, GPT consistency/quiz safety and Gemini comprehensibility; same-reviewer confirmations; separate scoped coverage and original limits",
    "reports": reports, "responseCounts": counts, "reconciliation": "reconciliation.md",
    "reconciliationSha256": sha(artifacts["reconciliation.md"]),
    "serialReview": {
        "crossReviewerToolOverlap": False,
        "initialCorrectnessMaxCallsPerResponse": 2,
        "initialCorrectnessOverlapPreserved": recheck["originalOverlapCallIds"],
        "serialRecheck": "evidence/b199-correctness-execution-recheck.json",
        "otherInitialAndAllConfirmationMaxCallsPerResponse": 1,
        "limits": "One initial two-view overlap remains a protocol deviation; the bounded serial reread does not erase it. No overlap occurred between reviewer tool intervals.",
    },
    "evidence": {name: sha(data) for name, data in artifacts.items() if name.startswith("evidence/")},
    "limits": "Response models and returned extents are not comprehension. Initial verdicts, the withdrawn spelling-order finding, actual source confirmation, failed raw gates and scoped confirmations are preserved. No native/device or native-speaker certification. Raw proprietary pages/entry text are deliberately not archived.",
})
artifacts["capture-inventory.json"] = encode({
    "snapshot": final, "files": {
        name: {"sha256": sha(data), "bytes": len(data)} for name, data in artifacts.items()},
    "limits": "Retained bytes, excluding this self-describing inventory; not a linguistic review.",
})
ledger.update(
    status="review closed; publication pending", initialSnapshot=initial,
    reviewedSnapshot=final, integratedSnapshot=final,
    integration={"merged": False, "upstream": base},
    review={"closure": "../n1-reviews/batch-199-closure/provenance.json",
            "acceptance": "Three independent response-model family facets with same-reviewer confirmations. Original limits and the initial seriality deviation remain; see acceptance and reconciliation."},
)
ledger["accounting"].pop("localUnreviewedDrafts")
ledger["accounting"]["reviewedAwaitingPublicationAtClosure"] = 10
ledger["wordQuizAudit"]["evidence"] = (
    "Complete applicable counterpart articles and dictionary families support the direct pairs, not transitive cliques. "
    "The corrected 42-pair word proof, committed one-edge regression/delta and unpaired-target proofs are retained "
    "in batch-199-closure. Consistency confirmation inspected all fifteen new-target modeled label sets and the "
    "separately enumerated outside-tier samples. The draft's pending-proof wording remains in its archived snapshot; "
    "these bounded source/Python-port observations are not native execution or exhaustive custom-pool acceptance."
)
ledger["limits"] = [
    "Twenty-one frozen reading rows: fifteen selected and six recognition-only. Fifteen card-qualified offered keys are not fifteen globally unique kana strings; unselected does not mean invalid.",
    "Raw legacy lint remains27 errors/29 warnings. The exact baseline/schema reconciliation is not a raw pass; only the inherited 御 missingみ- row error is resolved.",
    "The first corrected audit failure, metadata runner import error and strict bibliography assertion are preserved with separate corrected/reconciled evidence.",
    "Raw reading_options remains red on three candidate-superset cases. The full-stack, Starter and individually borrowed-holder slot-aware models have no drawable witnesses; arbitrary/multi-holder pools are not certified.",
    "The current42-word-pair and103-kanji-pair models, actual one-edge correction and unpaired target proofs are separate. Grouped label rows reconstruct every new-target modeled tier without claiming exhaustive old-corpus semantics or native execution.",
    "The original correctness review contained one overlapping two-view response. Original reports, exact execution evidence, serial reread and serial confirmations remain; the original deviation is not waived or rewritten.",
    "No native-speaker, Android/phone/native-font or touch acceptance. #73 remains a separate next clean-boundary repair; Android#147 remains deferred until final N1 coverage. Public signatures, CI, immutable ZIP and anonymous indexed-package receipts are still required.",
]
for name, data in artifacts.items():
    path = destination / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)
    assert path.read_bytes() == data
ledger_path.write_bytes(encode(ledger))
print(json.dumps({"artifacts": len(artifacts), "reports": len(reports),
                  "runtimePublished": False, "reviewedSnapshot": final,
                  "responseCounts": counts}, ensure_ascii=False))
