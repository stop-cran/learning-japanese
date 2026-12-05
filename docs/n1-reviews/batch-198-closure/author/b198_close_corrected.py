"""Archive B198's original reviews and bounded confirmations before publication."""
import hashlib
import json
import subprocess
from datetime import datetime
from pathlib import Path

F, root = Path(__file__).parent, Path.cwd()
initial = "181eda62b441b4be3b8df5c191a7a81acfed2cc5"
final = "1130763336f5cbbfbf25dd0e549e160672cb5e23"
base = "3011533ca283f8ee0205272ed98da8b37610b61b"
sha = lambda data: hashlib.sha256(data).hexdigest()
encode = lambda obj: (json.dumps(obj, ensure_ascii=False, indent=2) + "\n").encode()
load = lambda path: json.loads(path.read_bytes())
git = lambda *a: subprocess.check_output(
    ["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false", *a]).decode().strip()
assert git("rev-parse", "HEAD") == final and not git("status", "--porcelain")
assert git("rev-parse", "HEAD^") == initial and git("rev-parse", "HEAD^^") == base
assert git("rev-parse", "origin/main") == base
acceptance = load(F / "b198-acceptance.json")
assert acceptance["snapshot"] == final and acceptance["initialSnapshot"] == initial
assert acceptance["reviewsAccepted"] == ["correctness", "consistency", "comprehensibility"]
assert acceptance["actionableOpenFindings"] == acceptance["pendingReportClarifications"] == []
ledger_path = root / "docs/n1-sources/batch-198-progress.json"
ledger = load(ledger_path)
assert ledger["baseCommit"] == ledger["selectionBase"] == base
assert ledger["status"] == "unreviewed draft" and not ledger["runtimePublished"]
manifest = load(root / "manifest.json")
assert manifest["contentVersion"] == "3bcb3157f425efb6"
destination = root / "docs/n1-reviews/batch-198-closure"
assert not destination.exists()
artifacts = {
    ".gitattributes": b"reports/** -text\nevidence/** -text\nauthor/** -text\n",
    "acceptance.json": encode(acceptance),
    "reconciliation.md": (F / "b198_reconciliation.md").read_bytes().replace(b"\r\n", b"\n"),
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
        assert all(path.suffix in {".json", ".txt", ".py", ".kt", ".md", ".png", ".diff"} for path in paths)
    for path in paths:
        add(target + "/" + path.relative_to(directory).as_posix(), path)


reports, intervals = [], []
for facet, model in (("correctness", "claude-opus-5.5"),
                     ("consistency", "gpt-6.2-sol"),
                     ("comprehensibility", "gemini-4-neon")):
    for stage, snapshot, folder in (
        ("initial", initial, "b198-review-runs"),
        ("confirmation", final, "b198-confirmation-runs"),
    ):
        chosen = acceptance["receipts"][facet][stage]
        path = F / chosen["path"]
        assert path.parent == F / folder and sha(path.read_bytes()) == chosen["sha256"]
        receipt = load(path)
        assert receipt["snapshot"] == snapshot and receipt["facet"] == facet
        assert receipt["requestedModel"] == receipt["selectedModel"] == model
        assert set(receipt["observedResponseModels"]) == {model}
        assert receipt["maxCallsPerResponse"] == 1
        assert not receipt["overlappingCalls"] and not receipt["commonMissing"]
        assert receipt["reports"]
        if facet == "comprehensibility" and stage == "confirmation":
            binding = load(F / "b198-confirm-1130763336f5/render-binding.json")
            expected_images = {
                ("render/" if "render" in Path(image["path"]).parent.name else "scroll/")
                + Path(image["path"]).name: image["sha256"]
                for article in binding["changedBodies"] for image in article["images"]
            }
            returned_images = {
                view["source"]: view["sha256"] for view in receipt["views"] if view.get("image")
            }
            assert len(expected_images) == 9 and returned_images == expected_images
        name = f"reports/{facet}-{stage}-receipt.json"
        add(name, path)
        for number, item in enumerate(receipt["reports"], 1):
            report_path = F / folder / f"{facet}-report-{number}.md"
            assert sha(report_path.read_bytes()) == item["sha256"]
            report_name = f"reports/{facet}-{stage}-report-{number}.md"
            add(report_name, report_path)
            reports.append({
                "facet": facet, "snapshot": snapshot, "responseModel": model,
                "stage": "report-only erratum" if stage == "initial" and number > 1 else stage,
                "report": report_name, "sha256": item["sha256"],
                "receipt": name, "receiptSha256": chosen["sha256"],
            })
        for timing in receipt["timings"]:
            start, end = [datetime.fromisoformat(timing[key]) for key in ("start", "end")]
            assert end >= start
            intervals.append((start, end, receipt["sessionId"], facet, stage, timing["id"]))
    for path in (F / "b198-review-runs").glob(facet + "-*-receipt.json"):
        add("reports/raw-" + path.name, path)

active = []
for start, end, session, facet, stage, call in sorted(intervals):
    active = [row for row in active if row[1] > start]
    assert all(row[2] == session for row in active), ("Cross-reviewer overlap", facet, stage, call)
    active.append((start, end, session))
for source, target in (
    ("b198-packet-181eda62b441", "initial-packet"),
    ("b198-mechanical-181eda62b441", "initial-mechanical"),
    ("b198-confirm-1130763336f5", "confirmation"),
    ("b198-confirm-supplement-1130763336f5", "confirmation-supplement"),
):
    add_tree(source, "evidence/" + target, inventory=True)
add_tree("b198-confirm-aborted-crlf-1130763336f5", "evidence/aborted-confirmation-archive-crlf")
assert load(F / "b198-gates-author-round-1/results.json") == {
    "audit": 0, "quiz_safety": 0, "reading_exposure": 0, "reading_options": 0,
    "lint": 1, "meta_scan": 0, "word_quiz": 0, "budget": 0, "grammar": 0}
assert load(F / "b198-gates-review-fixes/results.json") == {
    "audit": 1, "quiz_safety": 0, "reading_exposure": 0, "reading_options": 0,
    "lint": 1, "meta_scan": 0, "word_quiz": 0, "budget": 0, "grammar": 0}
assert load(F / "b198-review-checks/audit-after-ledger-sync.json")["manifestFresh"]
for source in ("b198-gates-author-round-1", "b198-gates-review-fixes", "b198-review-checks"):
    add_tree(source, "evidence/" + source)
for folder, version, count in (
    ("b198-render-author-round-1", "73bb8acb2faaeaa9", 74),
    ("b198-scroll-author-round-1", "73bb8acb2faaeaa9", 21),
    ("b198-render-review-fixes", "3bcb3157f425efb6", 6),
    ("b198-scroll-review-fixes", "3bcb3157f425efb6", 3),
):
    result = load(F / folder / "results.json")
    assert result["contentVersion"] == version
    records = result.get("captures", result.get("records"))
    assert len(records) == count
    for row in records:
        assert sha((F / folder / row["screenshot"]).read_bytes()) == row["screenshotSha256"]
        if "scroll" in folder:
            assert row["returnedToStart"] and all(cell["fits"] for cell in row["after"]["lastColumn"])
    add_tree(folder, "evidence/" + folder)
for folder in ("b198-preview", "b198-review-preview"):
    add("evidence/" + folder + "-inventory.json", F / folder / "inventory.json")
for name in (
    "b198-author-draft-initial.json", "b198-author-draft-gates-fixed.json",
    "b198-author-draft-author-round-1.json", "b198-author-round-1.diff",
    "b198-document-round-0.json", "b198-document-round-1.json", "b198-document-round-2.json",
    "b198-local-draft-181eda62b441.json", "b198-local-corrections-1130763336f5.json",
    "b198-freeze-181eda62b441.json", "b198-correctness-initial-dispositions.json",
    "b198-panel-state.json", "b198-evidence/author-final-binding.json",
    "b198-native-source-binding.json", "b198-local-proofs.json", "b198-word-reading-proof.json",
    "b198-kanji-meaning-proof.json", "b198-meaning-regressions.json", "b198-reverse-kanji.json",
    "b198-mon-pair-before.json", "b198-mon-pair-after.json",
    "b198-quiet-pair-before.json", "b198-quiet-pair-after.json", "b198-unguarded-meaning.json",
    "b198-sickle-modeled-labels.txt", "b198-new-word-modeled-labels.txt",
    "b198-meta-delta-73bb8acb2faaeaa9.json", "b198-readability-73bb8acb2faaeaa9.json",
    "b198-manifest-181eda62b441.json", "b198-package-check-181eda62b441.txt",
    "b198-manifest-1130763336f5.json", "b198-package-check-1130763336f5.txt",
    "b198-supplemental-render-inspection.json", "b198-review-readability-3bcb3157f425efb6.json",
    "b198-review-pairs-before.json", "b198-review-pairs-before.log",
    "b198-review-pairs-f1.json", "b198-review-pairs-f2.json", "b198-review-pairs-fixes.json",
    "b198-review-pairs-committed.json", "b198-review-fix-selection.json",
    "b198-review-fix-families.xml",
):
    add("evidence/" + Path(name).name, F / name)
native_binding = load(F / "b198-native-source-binding.json")
native = Path(native_binding["sourceDirectory"])
for row in native_binding["sourceFiles"]:
    path = native / Path(row["path"]).name
    assert sha(path.read_bytes()) == row["sha256"]
    add("evidence/native-callers/" + path.name, path)
for name, digest in native_binding["retrievalReceipts"].items():
    assert sha((native / name).read_bytes()) == digest
    add("evidence/native-callers/" + name, native / name)
for name in (
    "b198_close.py", "b198_close_corrected.py", "b198_publish.py", "b198_review_receipt.py",
    "b193_review_receipt.py", "b198_confirmation_receipt.py", "b198_confirm_packet.py",
    "b198_confirm_supplement.py", "b198_prepare_corrections.py", "b198_review_pair_regression.py",
    "b198_review_word_delta.py", "b198_review_unguarded.py", "b198_review_manifest.py",
    "b198_review_readability.py", "b198_review_preview.py", "b198_review_capture.py",
    "b198_review_scroll.py", "b198_commit_corrections.py", "b198_freeze.py", "b198_bind_native.py",
    "b198_packet.py", "b198_mechanical_packet.py", "b198_author_binding.py",
    "b198_unguarded_meaning.py", "b198_commit_draft.py",
):
    add("author/" + name, F / name)
proof = load(F / "b198-manifest-1130763336f5.json")
assert proof["snapshot"] == final and proof["contentVersion"] == manifest["contentVersion"]
assert proof["verifiedRuntimeHashes"] == 11154 and not proof["missingOrMismatchedRuntimePaths"]
paths = git("diff", "--name-only", base, final).splitlines()
runtime = [name for name in paths if name.startswith(("kanji/", "words/", "strokes/", "articles/"))
           or name == "manifest.json"]
artifacts["author/b198-integration-evidence.json"] = encode({
    "reviewedSnapshot": final, "integratedSnapshot": final, "baseCommit": base,
    "merged": False, "reviewedPaths": runtime,
    "limits": "No integration merge: upstream equals the original selection base.",
})
artifacts["provenance.json"] = encode({
    "schemaVersion": 1, "batch": 198, "governingIssue": 60, "baseCommit": base,
    "selectionBase": base, "initialSnapshot": initial, "reviewedSnapshot": final,
    "contentVersion": manifest["contentVersion"], "runtimePublished": False,
    "reviewIdentity": "B198 blind Opus correctness, GPT consistency/quiz safety and Gemini comprehensibility; original-reviewer confirmations; scoped coverage separate",
    "reports": reports, "reconciliation": "reconciliation.md",
    "reconciliationSha256": sha(artifacts["reconciliation.md"]),
    "serialReview": {"maxCallsPerResponse": 1, "crossReviewerToolOverlap": False},
    "evidence": {name: sha(data) for name, data in artifacts.items() if name.startswith("evidence/")},
    "limits": "Response models and matched returned ranges, not comprehension. Initial verdicts, the precision erratum, raw failed audit/lint, bounded confirmations and source/corpus limits are retained. No native/device or native-speaker certification.",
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
    review={"closure": "../n1-reviews/batch-198-closure/provenance.json",
            "acceptance": "Three independent response-model family facets and bounded original-reviewer confirmations; scoped coverage and original limits remain separate. See acceptance and reconciliation."},
)
ledger["accounting"].pop("localUnreviewedDrafts")
ledger["accounting"]["reviewedAwaitingPublicationAtClosure"] = 10
ledger["limits"] = [
    "Twenty frozen reading rows: fifteen selected, five recognition-only, fourteen offered keys. Unselected does not mean invalid.",
    "Raw legacy lint remains42 errors/40 warnings; exact baseline/schema/alias reconciliation is not a raw pass. The first corrected audit failure and separate synchronized rerun are retained.",
    "The corrected 125-word-pair and103-kanji-pair models are fresh runs. The real two-word delta and the unpaired sickle check are separately bound to the committed correction. Printed tiers and finite samples do not certify every possible pool.",
    "Initial consistency scoped coverage was UNVERIFIED. The later bounded confirmation and retained limits govern the inspected correction and source/label neighborhoods; unread older corpus or arbitrary custom pools are not certified.",
    "Reading observations distinguish offered complete stacks, Starter padding, latent/custom inventories and name-only controls. Source/Python ports are not native/device runs.",
    "No native-speaker, Android/phone or font acceptance; private#73 and Android#147 remain separate. Exact public signatures, CI, immutable ZIP and anonymous indexed-package receipts remain required.",
]
for name, data in artifacts.items():
    path = destination / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)
    assert path.read_bytes() == data
ledger_path.write_bytes(encode(ledger))
print(json.dumps({"artifacts": len(artifacts), "reports": len(reports),
                  "runtimePublished": False, "reviewedSnapshot": final}))
