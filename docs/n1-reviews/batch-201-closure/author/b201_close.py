"""Archive B201's accepted evidence while preserving every reviewed runtime byte."""
import hashlib
import json
import subprocess
from collections import Counter
from pathlib import Path

F, root = Path(__file__).parent, Path.cwd()
initial = "39c357fdff8467546d66eb18c2460b8c25e2408a"
final = "8097368be793bcc5cae0c26b7385e04311cdb265"
base = "20a0dc460f0ec0c8fcc42fc3c99fa2508023edc3"
version = "53b2f55f4b9cc825"
sha = lambda raw: hashlib.sha256(raw).hexdigest()
encode = lambda data: (json.dumps(data, ensure_ascii=False, indent=2) + "\n").encode()
load = lambda path: json.loads(path.read_bytes())
git = lambda *args: subprocess.check_output(
    ["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false", *args]
).decode("utf-8").strip()
assert git("rev-parse", "HEAD") == final and not git("status", "--porcelain")
assert git("rev-parse", "HEAD^") == initial and git("rev-parse", "HEAD^^") == base
assert git("rev-parse", "origin/main") == base
acceptance = load(F / "b201-acceptance.json")
assert acceptance["snapshot"] == final and acceptance["initialSnapshot"] == initial
assert acceptance["reviewsAccepted"] == ["correctness", "consistency", "comprehensibility"]
assert acceptance["actionableOpenFindings"] == acceptance["pendingReportClarifications"] == []
ledger_path = root / "docs" / "n1-sources" / "batch-201-progress.json"
ledger = load(ledger_path)
assert ledger["baseCommit"] == ledger["selectionBase"] == base
assert ledger["status"] == "unreviewed draft" and not ledger["runtimePublished"]
manifest_raw = (root / "manifest.json").read_bytes()
assert json.loads(manifest_raw)["contentVersion"] == version
destination = root / "docs" / "n1-reviews" / "batch-201-closure"
assert not destination.exists()
author_record = F / "b201-review-author-evidence.json"
assert sha(author_record.read_bytes()) == (
    "e1087351ed07f4cead1193dc0bade84c7fb2c51dba4748d75baff0cc363b5547"
)
for name, digest in load(author_record)["artifacts"].items():
    assert sha((F / name).read_bytes()) == digest, name
artifacts = {
    ".gitattributes": b"reports/** -text\nevidence/** -text\nauthor/** -text\n",
    "acceptance.json": encode(acceptance),
    "reconciliation.md": (F / "b201_reconciliation.md").read_bytes().replace(b"\r\n", b"\n"),
    "review-author-evidence.json": author_record.read_bytes(),
}


def add(name, path):
    payload = path.read_bytes()
    assert name not in artifacts or artifacts[name] == payload, name
    artifacts[name] = payload


def tree(source, target, inventory=False):
    directory = F / source
    if inventory:
        rows = load(directory / "inventory.json")
        for name, row in rows.items():
            assert sha((directory / name).read_bytes()) == row["sha256"], (source, name)
        paths = [directory / name for name in rows] + [directory / "inventory.json"]
    else:
        paths = sorted(path for path in directory.rglob("*") if path.is_file())
        assert paths, source
        allowed = {".json", ".txt", ".log", ".py", ".kt", ".md", ".png", ".diff", ".xml", ".tsv"}
        assert all(path.suffix in allowed for path in paths), source
    for path in paths:
        add(target + "/" + path.relative_to(directory).as_posix(), path)


reports = []
for facet, stages in acceptance["receipts"].items():
    for stage, chosen in stages.items():
        path, supplement = F / chosen["path"], F / chosen["supplement"]
        assert sha(path.read_bytes()) == chosen["sha256"]
        assert sha(supplement.read_bytes()) == chosen["supplementSha256"]
        receipt = load(path)
        actual_models = list(receipt["observedResponseModels"])
        assert actual_models == [receipt["requestedModel"]]
        report_receipt = f"reports/{facet}-{stage}-receipt.json"
        add(report_receipt, path)
        add(f"reports/{facet}-{stage}-supplement.json", supplement)
        for number, item in enumerate(receipt["reports"], 1):
            report_path = path.parent / f"{facet}-report-{number}.md"
            assert sha(report_path.read_bytes()) == item["sha256"]
            report_name = f"reports/{facet}-{stage}-report-{number}.md"
            add(report_name, report_path)
            reports.append({
                "facet": facet, "stage": stage, "snapshot": receipt["snapshot"],
                "responseModel": actual_models[0], "report": report_name,
                "sha256": item["sha256"], "receipt": report_receipt,
                "receiptSha256": chosen["sha256"],
            })
for folder in ("b201-review-runs", "b201-confirmation-runs"):
    for path in (F / folder).glob("*.json"):
        add("reports/raw-" + folder + "/" + path.name, path)

for source, target in (
    ("b201-packet-39c357fdff84", "initial-packet"),
    ("b201-mechanical-39c357fdff84", "initial-mechanical"),
    ("b201-confirm-8097368be793", "confirmation"),
):
    tree(source, "evidence/" + target, inventory=True)
expected = {"audit": 0, "quiz_safety": 0, "reading_exposure": 0, "reading_options": 0,
            "lint": 1, "meta_scan": 0, "word_quiz": 0, "budget": 0, "grammar": 0}
assert load(F / "b201-gates-review-final/results.json") == expected
assert Counter((F / "b201-gates-review-final/lint.txt").read_text("utf-8").splitlines()) == Counter(
    (F / "b201-gates-labels/lint.txt").read_text("utf-8").splitlines())
for folder in (
    "b201-gates-initial", "b201-gates-curation", "b201-gates-labels", "b201-gates-review-final",
    "b201-baseline-meta-20a0dc460f0e", "b201-labels-curation", "b201-labels-final",
    "b201-labels-review-final", "b201-label-followup", "b201-review-grounding",
    "b201-review-label-readable", "b201-proofs-curation", "b201-correctness-evidence-39c357fdff84",
):
    tree(folder, "evidence/" + folder)

for folder, content_version, count in (
    ("b201-render-curation", "7d79a87f7ed74b58", 46),
    ("b201-render-labels", "41929426ecf19223", 46),
    ("b201-render-review-fix", "be0fd66628d1ec5f", 2),
    ("b201-render-review-final", version, 10),
    ("b201-scroll-curation", "7d79a87f7ed74b58", 12),
    ("b201-scroll-labels", "41929426ecf19223", 12),
    ("b201-scroll-review-fix", "be0fd66628d1ec5f", 1),
    ("b201-scroll-review-final", version, 5),
):
    result = load(F / folder / "results.json")
    assert result["contentVersion"] == content_version
    records = result.get("captures", result.get("records"))
    assert len(records) == count
    for row in records:
        assert sha((F / folder / row["screenshot"]).read_bytes()) == row["screenshotSha256"]
        if "scroll" in folder:
            assert row["returnedToStart"] and all(cell["fits"] for cell in row["after"]["lastColumn"])
    tree(folder, "evidence/" + folder)
for folder in ("b201-render-dossier", "b201-render-dossier-labels", "b201-render-dossier-review-final"):
    for row in load(F / folder / "inventory.json")["records"]:
        assert sha((F / folder / row["file"]).read_bytes()) == row["sha256"]
        for item in row["inputs"]:
            assert sha((F / item["file"]).read_bytes()) == item["sha256"]
    tree(folder, "evidence/" + folder)
for folder in ("b201-preview", "b201-preview-labels", "b201-preview-review-fix", "b201-preview-review-final"):
    add("evidence/" + folder + "-inventory.json", F / folder / "inventory.json")

for path in sorted(F.glob("b201*")):
    if not path.is_file():
        continue
    if path.suffix == ".py":
        add("author/" + path.name, path)
    elif path.suffix in {".json", ".txt", ".log"} and path.name != "b201-acceptance.json":
        add("evidence/" + path.name, path)

binding = load(F / "b201-native-source-binding.json")
native = Path(binding["sourceDirectory"])
for row in binding["sourceFiles"]:
    path = native / row["file"]
    assert sha(path.read_bytes()) == row["sha256"]
    add("evidence/native-callers/" + path.name, path)
for name, digest in binding["retrievalReceipts"].items():
    assert sha((native / name).read_bytes()) == digest
    add("evidence/native-callers/" + name, native / name)
native_root = F / "b201-native-guards"
run_names = ("red-counterfactual", "green-curation", "green-labels",
             "review-red", "review-green", "review-final")
for name in run_names:
    folder = native_root / name
    result = load(folder / "report.json")
    for key, leaf in (("wordInputSha256", "words.bin"), ("pairsSha256", "pairs.tsv"),
                      ("stdoutSha256", "stdout.tsv"), ("stderrSha256", "stderr.txt")):
        assert sha((folder / leaf).read_bytes()) == result[key], (name, leaf)
    for leaf in ("report.json", "pairs.tsv", "stdout.tsv", "stderr.txt"):
        add("evidence/native-guards/" + name + "/" + leaf, folder / leaf)
delta = native_root / "red-incremental-labels"
result = load(delta / "report.json")
assert result["beforeContentVersion"] == "7d79a87f7ed74b58"
assert result["afterContentVersion"] == "41929426ecf19223"
assert sha((F / result["beforeWordsFile"]).read_bytes()) == result["beforeWordsSha256"]
assert sha((native_root / "green-curation/report.json").read_bytes()) == result["beforeReportSha256"]
assert sha((native_root / "green-labels/report.json").read_bytes()) == result["afterReportSha256"]
for key, leaf in (("pairsSha256", "pairs.tsv"), ("stdoutSha256", "stdout.tsv"),
                  ("stderrSha256", "stderr.txt")):
    assert sha((delta / leaf).read_bytes()) == result[key]
for leaf in ("report.json", "pairs.tsv", "stdout.tsv", "stderr.txt"):
    add("evidence/native-guards/red-incremental-labels/" + leaf, delta / leaf)
replay = F / "b200-native-guards" / "compiler" / "Replay.kt"
current_native = load(native_root / "review-final" / "report.json")
assert sha(replay.read_bytes()) == current_native["compiledSourceSha256"]
assert current_native["exitCode"] == 0 and current_native["contentVersion"] == version
assert current_native["manifestSha256"] == sha(manifest_raw)
assert len(current_native["allWordHashes"]) == 5786
for name, digest in current_native["allWordHashes"].items():
    assert sha(root.joinpath(*name.split("/")).read_bytes().replace(b"\r\n", b"\n")) == digest, name
add("evidence/native-guards/Replay.kt", replay)

proof = load(F / "b201-manifest-8097368be793.json")
assert proof["snapshot"] == final and proof["contentVersion"] == version
assert proof["verifiedRuntimeHashes"] == 11243 and not proof["missingOrMismatchedRuntimePaths"]
paths = git("diff", "--name-only", base, final).splitlines()
runtime = [name for name in paths if name.startswith(("kanji/", "words/", "strokes/", "articles/"))
           or name == "manifest.json"]
assert len(runtime) == 29
artifacts["author/b201-integration-evidence.json"] = encode({
    "reviewedSnapshot": final, "integratedSnapshot": final, "baseCommit": base,
    "merged": False, "reviewedPaths": runtime,
    "limits": "No integration merge: live upstream equals the selection base.",
})
artifacts["provenance.json"] = encode({
    "schemaVersion": 1, "batch": 201, "governingIssue": 60,
    "baseCommit": base, "selectionBase": base,
    "initialSnapshot": initial, "reviewedSnapshot": final,
    "contentVersion": version, "runtimePublished": False,
    "reviewIdentity": "Blind Opus correctness, GPT consistency/quiz safety and Gemini comprehensibility; same-reviewer confirmations and separate scoped coverage. Initial correctness tool concurrency is a retained deviation, not retroactively called serial.",
    "reports": reports, "responseCounts": acceptance["responseCounts"],
    "reconciliation": "reconciliation.md",
    "reconciliationSha256": sha(artifacts["reconciliation.md"]),
    "serialReview": acceptance["execution"],
    "authorEvidence": "review-author-evidence.json",
    "authorEvidenceSha256": sha(artifacts["review-author-evidence.json"]),
    "evidence": {name: sha(raw) for name, raw in artifacts.items() if name.startswith("evidence/")},
    "limits": "Original reports, actual delivered extents, proof recovery and the initial four correctness-tool overlaps are preserved. Source observations, finite native/port evidence and browser visuals are not comprehension, native-speaker or device guarantees. Compiler/JRE/JAR/serialized binary inputs and full proprietary pages/images are excluded.",
})
artifacts["capture-inventory.json"] = encode({
    "snapshot": final, "files": {
        name: {"sha256": sha(raw), "bytes": len(raw)} for name, raw in artifacts.items()
    },
    "limits": "Retained bytes, excluding this self-describing inventory; not a linguistic review.",
})
ledger.update(
    status="review closed; publication pending", initialSnapshot=initial,
    reviewedSnapshot=final, integratedSnapshot=final,
    integration={"merged": False, "upstream": base},
    review={
        "closure": "../n1-reviews/batch-201-closure/provenance.json",
        "acceptance": "Three independent verified response/usage-model family facets with same-reviewer confirmations and separate scoped coverage. Accepted dispositions and remaining limits are in acceptance.json and reconciliation.md; the initial correctness concurrency deviation is explicitly retained.",
    },
)
assert ledger["accounting"].pop("localUnreviewedDrafts") == 5
ledger["accounting"]["reviewedAwaitingPublicationAtClosure"] = 5
ledger["wordQuizAudit"]["evidence"] = (
    "Complete applicable counterpart articles, dictionary families and actual labels support 43 direct word "
    "guards and 20 kanji guards, not transitive cliques. Current 43-pair Python, 43-case extracted JVM, 27-target "
    "actual-base comparison and 35-role label vectors are separately bound in batch-201-closure. "
    "The final 1854-label new-role projection preserves all labels and vectors without claiming 1854 article "
    "or dictionary reviews. Historical 27/40-case runs, actual-draft RED witnesses and corrected 43-case runs "
    "remain distinct; no arbitrary-pool, exhaustive old-corpus or native-device guarantee is asserted."
)
ledger["limits"] = [
    "Independent review is closed on 8097368; public signatures, exact CI, immutable ZIP and anonymous indexed-package receipts remain required before delivery is counted.",
    "Thirteen frozen reading rows retained: eight selected, five source-only and eight effective keys. Unselected does not mean invalid or rare.",
    "Raw legacy lint remains 13 errors/33 warnings. Eight new obsolete-schema errors and two verified aliases are reconciled; five baseline errors and 31 baseline warnings remain. Initial/final diagnostics match as a multiset, but their output ordering differs. Raw lint is not a pass.",
    "Seven latent reading-exposure cases remain; supported production, Starter-padded and one-holder counts are zero in the bounded models. Older APKs ignore guards and curation.",
    "Initial correctness used up to three calls per response with four overlaps; later serial confirmation does not erase that process deviation. Actual response/usage records, incomplete observations and separate dispatch-model limits are retained.",
    "The initial raw meaning proof was overwritten by a nested wrapper and reconstructed byte-exact to its frozen SHA. Original packets/reports were untouched; no claim of continuous raw-file preservation. The five-kanji caption correction changed no other decoded model field.",
    "Counterfactual cutoff deltas are not newly introduced choices against the actual public base. Existing broad spirit labels and the old fermentation/brewing relationship are not newly certified. Label inspection is not complete dictionary/article review for each label.",
    "No native-speaker, Android/phone/native-font/touch/accessibility, Room/Compose or production-import acceptance. Android#147 follows final N1 coverage.",
]
for name, raw in artifacts.items():
    path = destination.joinpath(*name.split("/"))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(raw)
    assert path.read_bytes() == raw
ledger_path.write_bytes(encode(ledger))
assert (root / "manifest.json").read_bytes() == manifest_raw
print(json.dumps({
    "artifacts": len(artifacts), "reports": len(reports), "reviewedSnapshot": final,
    "runtimePublished": False, "archivedBytes": sum(map(len, artifacts.values())),
    "responseCounts": acceptance["responseCounts"],
}))
