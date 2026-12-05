"""Archive B198 only after explicit, source-backed acceptance of all three facets."""
import hashlib
import json
import subprocess
from datetime import datetime
from pathlib import Path

files, root = Path(__file__).parent, Path.cwd()
initial = "181eda62b441b4be3b8df5c191a7a81acfed2cc5"
load = lambda path: json.loads(path.read_bytes())
sha = lambda data: hashlib.sha256(data).hexdigest()
encode = lambda value: (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode()


def git(*args):
    return subprocess.check_output(
        ["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false", *args],
        cwd=root).decode("utf-8").strip()


acceptance = load(files / "b198-acceptance.json")
final = acceptance["snapshot"]
assert final == initial, "Adapt explicitly for any reviewed content correction; never silently carry evidence"
assert acceptance["actionableOpenFindings"] == []
assert acceptance["reviewsAccepted"] == ["correctness", "consistency", "comprehensibility"]
assert acceptance["pendingReportClarifications"] == []
assert git("rev-parse", "HEAD") == final and not git("status", "--porcelain")
ledger_path = root / "docs/n1-sources/batch-198-progress.json"
ledger = load(ledger_path)
base = ledger["baseCommit"]
assert git("rev-parse", "origin/main") == base == ledger["selectionBase"]
assert git("rev-parse", final + "^") == base
assert ledger["status"] == "unreviewed draft" and not ledger["runtimePublished"]
manifest = load(root / "manifest.json")
assert manifest["contentVersion"] == "73bb8acb2faaeaa9"
destination = root / "docs/n1-reviews/batch-198-closure"
assert not destination.exists()

artifacts = {
    ".gitattributes": b"reports/** -text\nevidence/** -text\nauthor/** -text\n",
    "acceptance.json": encode(acceptance),
    "reconciliation.md": (files / "b198_reconciliation.md").read_bytes().replace(b"\r\n", b"\n"),
}
reports, intervals = [], []


def add(name, path):
    data = path.read_bytes()
    assert name not in artifacts or artifacts[name] == data, name
    artifacts[name] = data


for facet, model in (
    ("correctness", "claude-opus-5.5"),
    ("consistency", "gpt-6.2-sol"),
    ("comprehensibility", "gemini-4-neon"),
):
    directory = files / "b198-review-runs"
    candidates = list(directory.glob(facet + "-*-receipt.json"))
    assert candidates, facet
    chosen = max(candidates, key=lambda path: load(path)["eventBytes"])
    receipt = load(chosen)
    assert receipt["snapshot"] == final and receipt["facet"] == facet
    assert receipt["selectedModel"] == model
    assert set(receipt["observedResponseModels"]) == {model}
    assert receipt["maxCallsPerResponse"] == 1
    assert not receipt["overlappingCalls"] and not receipt["commonMissing"]
    assert receipt["reports"]
    accepted_receipt = acceptance["receiptSha256"][facet]
    assert sha(chosen.read_bytes()) == accepted_receipt, facet
    prefix = "reports/" + facet
    add(prefix + "-receipt.json", chosen)
    for candidate in candidates:
        add("reports/raw-" + candidate.name, candidate)
    for number, item in enumerate(receipt["reports"], 1):
        source = directory / f"{facet}-report-{number}.md"
        assert sha(source.read_bytes()) == item["sha256"]
        name = f"{prefix}-report-{number}.md"
        add(name, source)
        reports.append({
            "facet": facet, "snapshot": final, "responseModel": model,
            "report": name, "sha256": item["sha256"],
            "receipt": prefix + "-receipt.json", "receiptSha256": accepted_receipt,
            "stage": "initial" if number == 1 else "report clarification",
        })
    for timing in receipt["timings"]:
        start, end = (datetime.fromisoformat(timing[key]) for key in ("start", "end"))
        assert end >= start
        intervals.append((start, end, receipt["sessionId"], facet, timing["id"]))

active = []
for start, end, session, facet, call in sorted(intervals):
    active = [row for row in active if row[1] > start]
    assert all(row[2] == session for row in active), ("Cross-reviewer overlap", facet, call)
    active.append((start, end, session))

for source_name, target_name in (
    ("b198-packet-181eda62b441", "initial-packet"),
    ("b198-mechanical-181eda62b441", "initial-mechanical"),
):
    directory = files / source_name
    inventory = load(directory / "inventory.json")
    for name, row in inventory.items():
        assert sha((directory / name).read_bytes()) == row["sha256"], name
        add("evidence/" + target_name + "/" + name, directory / name)
    add("evidence/" + target_name + "/inventory.json", directory / "inventory.json")

for folder in ("b198-gates-author-round-1",):
    results = load(files / folder / "results.json")
    assert {name: result for name, result in results.items() if result} == {"lint": 1}
    for path in (files / folder).iterdir():
        assert path.is_file()
        add("evidence/" + folder + "/" + path.name, path)

for folder in ("b198-render-author-round-1", "b198-scroll-author-round-1"):
    directory = files / folder
    result = load(directory / "results.json")
    assert result["contentVersion"] == manifest["contentVersion"]
    records = result.get("captures", result.get("records"))
    assert len(records) == (74 if "render" in folder else 21)
    for row in records:
        image = directory / row["screenshot"]
        assert sha(image.read_bytes()) == row["screenshotSha256"]
        if "scroll" in folder:
            assert row["returnedToStart"] and all(cell["fits"] for cell in row["after"]["lastColumn"])
    for path in directory.iterdir():
        assert path.is_file()
        add("evidence/" + folder + "/" + path.name, path)
add("evidence/preview-inventory.json", files / "b198-preview/inventory.json")

for name in (
    "b198-author-draft-initial.json", "b198-author-draft-gates-fixed.json",
    "b198-author-draft-author-round-1.json", "b198-author-round-1.diff",
    "b198-document-round-0.json", "b198-document-round-1.json",
    "b198-local-draft-181eda62b441.json", "b198-freeze-181eda62b441.json",
    "b198-correctness-initial-dispositions.json", "b198-panel-state.json",
    "b198-evidence/author-final-binding.json", "b198-native-source-binding.json",
    "b198-local-proofs.json", "b198-word-reading-proof.json",
    "b198-kanji-meaning-proof.json", "b198-reverse-kanji.json",
    "b198-mon-pair-before.json", "b198-mon-pair-after.json",
    "b198-quiet-pair-before.json", "b198-quiet-pair-after.json",
    "b198-unguarded-meaning.json", "b198-sickle-modeled-labels.txt",
    "b198-new-word-modeled-labels.txt", "b198-meta-delta-73bb8acb2faaeaa9.json",
    "b198-readability-73bb8acb2faaeaa9.json",
    "b198-manifest-181eda62b441.json", "b198-package-check-181eda62b441.txt",
):
    add("evidence/" + Path(name).name, files / name)
binding = load(files / "b198-native-source-binding.json")
native = Path(binding["sourceDirectory"])
for row in binding["sourceFiles"]:
    path = native / Path(row["path"]).name
    assert sha(path.read_bytes()) == row["sha256"]
    add("evidence/native-callers/" + path.name, path)
for name, expected in binding["retrievalReceipts"].items():
    assert sha((native / name).read_bytes()) == expected
    add("evidence/native-callers/" + name, native / name)

for name in (
    "b198_close.py", "b198_publish.py", "b198_review_receipt.py", "b193_review_receipt.py",
    "b198_freeze.py", "b198_bind_native.py", "b198_packet.py", "b198_mechanical_packet.py",
    "b198_author_binding.py", "b198_unguarded_meaning.py", "b198_commit_draft.py",
):
    add("author/" + name, files / name)
proof = load(files / "b198-manifest-181eda62b441.json")
assert proof["snapshot"] == final and proof["contentVersion"] == manifest["contentVersion"]
assert proof["verifiedRuntimeHashes"] == 11154 and not proof["missingOrMismatchedRuntimePaths"]
paths = git("diff", "--name-only", base, final).splitlines()
runtime = [p for p in paths if p.startswith(("kanji/", "words/", "strokes/", "articles/"))
           or p == "manifest.json"]
artifacts["author/b198-integration-evidence.json"] = encode({
    "reviewedSnapshot": final, "integratedSnapshot": final,
    "baseCommit": base, "merged": False, "reviewedPaths": runtime,
    "limits": "No integration merge: upstream equals the selection base.",
})
provenance = {
    "schemaVersion": 1, "batch": 198, "governingIssue": 60,
    "baseCommit": base, "selectionBase": ledger["selectionBase"],
    "initialSnapshot": initial, "reviewedSnapshot": final,
    "contentVersion": manifest["contentVersion"], "runtimePublished": False,
    "reviewIdentity": "B198 blind Opus correctness, GPT consistency/quiz safety and Gemini comprehensibility; scoped coverage separate",
    "reports": reports, "reconciliation": "reconciliation.md",
    "reconciliationSha256": sha(artifacts["reconciliation.md"]),
    "serialReview": {"maxCallsPerResponse": 1, "crossReviewerToolOverlap": False},
    "evidence": {name: sha(data) for name, data in artifacts.items() if name.startswith("evidence/")},
    "limits": "Actual response models and matched returned ranges, not comprehension. Original reports, report-only clarifications and raw red lint retained. No native/device or native-speaker certification.",
}
artifacts["provenance.json"] = encode(provenance)
artifacts["capture-inventory.json"] = encode({
    "snapshot": final,
    "files": {name: {"sha256": sha(data), "bytes": len(data)} for name, data in artifacts.items()},
    "limits": "Exact retained bytes, excluding this self-describing inventory; not a linguistic review.",
})
ledger.update(
    status="review closed; publication pending",
    initialSnapshot=initial, reviewedSnapshot=final, integratedSnapshot=final,
    integration={"merged": False, "upstream": base},
    review={
        "closure": "../n1-reviews/batch-198-closure/provenance.json",
        "acceptance": "Three independent response-model family facets with separate scoped coverage; see acceptance and reconciliation.",
    },
)
ledger["accounting"].pop("localUnreviewedDrafts")
ledger["accounting"]["reviewedAwaitingPublicationAtClosure"] = 10
ledger["limits"] = [
    "Twenty frozen reading rows retained: fifteen selected and five recognition-only. Absence of a selected example is not invalidity.",
    "Raw legacy lint remains red: 42 errors and 40 warnings; exact baseline/schema/alias reconciliation is not a raw pass.",
    "The 123-word-pair proof retains its earlier draft execution and counterfactual, carried by exact equality of all 5747 word headers. 鎌 has a separate committed proof. Printed tiers and finite samples do not certify every possible pool.",
    "Reading observations distinguish offered complete stacks, Starter padding, latent/custom inventories and name-only controls. Source and Python ports are not native/device runs.",
    "No native-speaker, Android/phone or font acceptance; private #73 and Android#147 remain separate. Publication still requires exact signatures, CI, immutable ZIP and anonymous indexed-package verification.",
]
for name, data in artifacts.items():
    path = destination / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)
    assert path.read_bytes() == data
ledger_path.write_bytes(encode(ledger))
print(json.dumps({"artifacts": len(artifacts), "reports": len(reports),
                  "runtimePublished": False, "reviewedSnapshot": final}))
