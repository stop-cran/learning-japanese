"""Archive B200 evidence without changing reviewed runtime bytes or erasing raw failures."""
import hashlib
import json
import subprocess
from pathlib import Path

F, root = Path(__file__).parent, Path.cwd()
initial = "98790369cb1f6a32d6b6d3f6b303dcd237744721"
final = "d303aac85af3c4d2481f60c7b2f8ac346e4b14e9"
base = "07b940e6fa74080a213b242ed3933f0698a1aae4"
version = "a3286ca81ba7537f"
sha = lambda raw: hashlib.sha256(raw).hexdigest()
encode = lambda data: (json.dumps(data, ensure_ascii=False, indent=2) + "\n").encode()
load = lambda path: json.loads(path.read_bytes())
git = lambda *args: subprocess.check_output(
    ["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false", *args]
).decode("utf-8").strip()
assert git("rev-parse", "HEAD") == final and not git("status", "--porcelain")
assert git("rev-parse", "HEAD^") == initial and git("rev-parse", "HEAD^^") == base
assert git("rev-parse", "origin/main") == base
acceptance = load(F / "b200-acceptance.json")
assert acceptance["snapshot"] == final and acceptance["initialSnapshot"] == initial
assert acceptance["reviewsAccepted"] == ["correctness", "consistency", "comprehensibility"]
assert acceptance["actionableOpenFindings"] == acceptance["pendingReportClarifications"] == []
ledger_path = root / "docs" / "n1-sources" / "batch-200-progress.json"
ledger = load(ledger_path)
assert ledger["baseCommit"] == ledger["selectionBase"] == base
assert ledger["status"] == "unreviewed draft" and not ledger["runtimePublished"]
manifest_raw = (root / "manifest.json").read_bytes()
assert json.loads(manifest_raw)["contentVersion"] == version
destination = root / "docs" / "n1-reviews" / "batch-200-closure"
assert not destination.exists()
artifacts = {
    ".gitattributes": b"reports/** -text\nevidence/** -text\nauthor/** -text\n",
    "acceptance.json": encode(acceptance),
    "reconciliation.md": (F / "b200_reconciliation.md").read_bytes().replace(b"\r\n", b"\n"),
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
        path = F / chosen["path"]
        supplement = F / chosen["supplement"]
        assert sha(path.read_bytes()) == chosen["sha256"]
        assert sha(supplement.read_bytes()) == chosen["supplementSha256"]
        receipt = load(path)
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
                "responseModel": receipt["requestedModel"], "report": report_name,
                "sha256": item["sha256"], "receipt": report_receipt,
                "receiptSha256": chosen["sha256"],
            })
for folder in ("b200-review-runs", "b200-confirmation-runs"):
    for path in (F / folder).glob("*.json"):
        add("reports/raw-" + folder + "/" + path.name, path)

for source, target in (
    ("b200-packet-98790369cb1f", "initial-packet"),
    ("b200-mechanical-98790369cb1f", "initial-mechanical"),
    ("b200-confirm-d303aac85af3", "confirmation"),
):
    tree(source, "evidence/" + target, inventory=True)
tree("b200-supply-confirm-d303aac85af3", "evidence/supply-hypothesis")
expected = {"audit": 0, "quiz_safety": 0, "reading_exposure": 0, "reading_options": 0,
            "lint": 1, "meta_scan": 0, "word_quiz": 0, "budget": 0, "grammar": 0}
assert load(F / "b200-gates-review-final/results.json") == expected
assert (F / "b200-gates-review-final/lint.txt").read_bytes() == (
    F / "b200-gates-author-checked/lint.txt").read_bytes()
for folder in (
    "b200-gates-initial", "b200-gates-author-checked", "b200-gates-review-final",
    "b200-before-final-gate-records", "b200-before-followup-proofs",
    "b200-before-review-fixes-98790369cb1f",
    "b200-baseline-meta-07b940e6fa74", "b200-label-delta-author-checked",
    "b200-labels-author-checked", "b200-labels-before-followup",
    "b200-overlap-evidence", "b200-overlap-evidence-related",
    "b200-additional-label-evidence",
):
    tree(folder, "evidence/" + folder)

for folder, content_version, count in (
    ("b200-render-author-final", "936e9320e5f35093", 76),
    ("b200-render-author-checked", "0b9ae15a0c09faaf", 76),
    ("b200-render-review-final", version, 8),
    ("b200-scroll-author-final", "936e9320e5f35093", 20),
    ("b200-scroll-author-checked", "0b9ae15a0c09faaf", 20),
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
tree("b200-render-dossier", "evidence/b200-render-dossier")
for folder in ("b200-preview", "b200-preview-review-final-r2"):
    add("evidence/" + folder + "-inventory.json", F / folder / "inventory.json")

for path in sorted(F.glob("b200*")):
    if not path.is_file():
        continue
    if path.suffix == ".py":
        add("author/" + path.name, path)
    elif path.suffix in {".json", ".txt", ".log"} and path.name != "b200-acceptance.json":
        add("evidence/" + path.name, path)

binding = load(F / "b200-native-source-binding.json")
native = Path(binding["sourceDirectory"])
for row in binding["sourceFiles"]:
    path = native / row["file"]
    assert sha(path.read_bytes()) == row["sha256"]
    add("evidence/native-callers/" + path.name, path)
for name, digest in binding["retrievalReceipts"].items():
    assert sha((native / name).read_bytes()) == digest
    add("evidence/native-callers/" + name, native / name)
native_root = F / "b200-native-guards"
run_names = ("red-corrected-runner", "green-followup", "red-two-additional", "green-all-32",
             "review-red-33", "review-green-33", "review-final-green-33")
for name in run_names:
    folder = native_root / name
    result = load(folder / "report.json")
    for key, leaf in (("wordInputSha256", "words.bin"), ("pairsSha256", "pairs.tsv"),
                      ("stdoutSha256", "stdout.tsv"), ("stderrSha256", "stderr.txt")):
        assert sha((folder / leaf).read_bytes()) == result[key], (name, leaf)
    for leaf in ("report.json", "pairs.tsv", "stdout.tsv", "stderr.txt"):
        add("evidence/native-guards/" + name + "/" + leaf, folder / leaf)
add("evidence/native-guards/initial-runner-attempt-pairs.tsv", native_root / "red" / "pairs.tsv")
replay = native_root / "compiler" / "Replay.kt"
current_native = load(native_root / "review-final-green-33" / "report.json")
assert sha(replay.read_bytes()) == current_native["compiledSourceSha256"]
assert current_native["exitCode"] == 0 and current_native["contentVersion"] == version
assert current_native["manifestSha256"] == sha(manifest_raw)
assert len(current_native["allWordHashes"]) == 5778
for name, digest in current_native["allWordHashes"].items():
    assert sha(root.joinpath(*name.split("/")).read_bytes().replace(b"\r\n", b"\n")) == digest, name
add("evidence/native-guards/Replay.kt", replay)

proof = load(F / "b200-manifest-d303aac85af3.json")
assert proof["snapshot"] == final and proof["contentVersion"] == version
assert proof["verifiedRuntimeHashes"] == 11225 and not proof["missingOrMismatchedRuntimePaths"]
paths = git("diff", "--name-only", base, final).splitlines()
runtime = [name for name in paths if name.startswith(("kanji/", "words/", "strokes/", "articles/"))
           or name == "manifest.json"]
artifacts["author/b200-integration-evidence.json"] = encode({
    "reviewedSnapshot": final, "integratedSnapshot": final, "baseCommit": base,
    "merged": False, "reviewedPaths": runtime,
    "limits": "No integration merge: live upstream equals the selection base.",
})
artifacts["provenance.json"] = encode({
    "schemaVersion": 1, "batch": 200, "governingIssue": 60,
    "baseCommit": base, "selectionBase": base,
    "initialSnapshot": initial, "reviewedSnapshot": final,
    "contentVersion": version, "runtimePublished": False,
    "reviewIdentity": "B200 blind Opus correctness, GPT consistency/quiz safety and Gemini comprehensibility; same-reviewer serial confirmations, separate scoped coverage and original limits",
    "reports": reports, "responseCounts": acceptance["responseCounts"],
    "reconciliation": "reconciliation.md",
    "reconciliationSha256": sha(artifacts["reconciliation.md"]),
    "serialReview": acceptance["execution"],
    "evidence": {name: sha(raw) for name, raw in artifacts.items() if name.startswith("evidence/")},
    "limits": "Original reports and exact delivered extents are preserved, not comprehension guarantees. Supplied source observations, finite native/port evidence and browser visuals are not native-speaker or device acceptance. Compiler/JRE/JAR/serialized binary inputs and full proprietary pages/images are excluded; their relevant hashes and source code remain.",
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
        "closure": "../n1-reviews/batch-200-closure/provenance.json",
        "acceptance": "Three independent verified response/usage-model family facets with same-reviewer serial confirmations. Four required corrections resolved, one narrow supply hypothesis withdrawn; original limits and optional polish remain.",
    },
)
ledger["accounting"].pop("localUnreviewedDrafts")
ledger["accounting"]["reviewedAwaitingPublicationAtClosure"] = 10
ledger["wordQuizAudit"]["evidence"] = (
    "Complete applicable counterpart articles and dictionary families support direct pairs, not transitive cliques. "
    "The retained initial101-pair Python proof, final33-case actual extracted JVM witness and actual one-header "
    "17-target delta are separate evidence in batch-200-closure. Confirmation completed the419/173 English-label "
    "tiers and withdrew the supply hypothesis after complete1233630 and the actual供給 card. No current102-pair "
    "Python rerun, exhaustive old-corpus semantics or arbitrary-pool/native-device guarantee is asserted."
)
ledger["wordQuizAudit"]["reviewConfirmationHypotheses"] = [{
    "pair": ["頒布", "供給"], "entryIds": ["1482000", "1233630"], "disposition": "withdrawn",
    "evidence": "../n1-reviews/batch-200-closure/evidence/supply-hypothesis/inventory.json",
    "reason": "The broader provision paraphrase drops dissemination. Same objects or events do not establish an interchangeable target label; no guard or prose edit.",
}]
ledger["limits"] = [
    "Independent review is closed on d303aac85; public signatures, exact CI, immutable ZIP and anonymous indexed-package receipts remain required before delivery is counted.",
    "Twenty-six frozen rows remain: fifteen selected, eleven source-only and fourteen effective keys because both駆 kun rows shareか. Unselected does not mean invalid.",
    "Raw legacy lint remains22 errors/30 warnings, byte-identical to the initial output. Baseline/schema/alias reconciliation is not a raw pass.",
    "Initial101-pair Python proof, final33-case JVM matrix and17-target actual one-header delta are distinct; no102-pair Python rerun or arbitrary-pool guarantee.",
    "Five latent reading-exposure cases and the顧/み name-only one-holder case remain. Supported production, Starter-padded and non-name one-holder counts are zero in the bounded models.",
    "Original view-only and incomplete supplements remain. Exact shell/spooled-output supplements establish delivery; model and source hashes do not prove comprehension.",
    "The four required review findings are resolved. The supplied供給 hypothesis is withdrawn without an invented exclusion; optional wording/terminology/hard-wrap suggestions remain nonblocking.",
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
