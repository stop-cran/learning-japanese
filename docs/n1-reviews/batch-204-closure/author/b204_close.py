"""Archive B204 acceptance and integrated evidence without changing runtime."""
import hashlib
import io
import json
import re
import subprocess
import sys
import tarfile
from collections import Counter
from pathlib import Path

F, ROOT = Path(__file__).parent, Path.cwd()
SELECTION = "46ef1be9ba5f64e828dbd90c276537193a7894f1"
INITIAL = "33545cd8713e21c077d80b8c9db8cc82700bb4ff"
REVIEWED = "0633ae36089d0a86b6a6ca195966d195c9daff58"
sha = lambda raw: hashlib.sha256(raw).hexdigest()
encode = lambda value: (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
load = lambda path: json.loads(path.read_bytes())
rawgit = lambda *a: subprocess.check_output(
    ["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false",
     "-c", "core.autocrlf=false", *a], cwd=ROOT)
git = lambda *a: rawgit(*a).decode("utf-8").strip()
assert sys.argv[1:] in (["--check"], ["--write"])
assert not git("status", "--porcelain")
integration = load(F / "b204-final-integration.json")
HEAD, BASE = integration["snapshot"], integration["baseCommit"]
assert git("rev-parse", "HEAD") == HEAD and git("rev-parse", "origin/main") == BASE
assert git("rev-parse", "HEAD^1") == integration["previousHead"]
assert git("rev-parse", "HEAD^2") == BASE
acceptance = load(F / "b204-acceptance.json")
assert acceptance["snapshot"] == REVIEWED
assert acceptance["reviewsAccepted"] == ["correctness", "consistency", "comprehensibility"]
assert acceptance["actionableOpenFindings"] == acceptance["pendingReportClarifications"] == []
assert len(acceptance["articleVerdicts"]) == 18
ledger_path = ROOT / "docs" / "n1-sources" / "batch-204-progress.json"
ledger = load(ledger_path)
assert ledger["baseCommit"] == ledger["base"] == BASE and ledger["selectionBase"] == SELECTION
assert not ledger["runtimePublished"] and not ledger["published"]
manifest_raw = (ROOT / "manifest.json").read_bytes()
assert sha(manifest_raw) == integration["manifestSha256"]
assert manifest_raw == rawgit("show", HEAD + ":manifest.json")
runtime = git("diff", "--name-only", SELECTION, REVIEWED, "--",
              "kanji", "words", "articles", "strokes").splitlines()
assert len(runtime) == 24 and not git("diff", "--name-only", REVIEWED, HEAD, "--", *runtime)
assert set(integration["preservedReviewedBlobs"]) == set(runtime)
destination = ROOT / "docs" / "n1-reviews" / "batch-204-closure"
assert not destination.exists()
artifacts = {
    ".gitattributes": b"reports/** -text\nevidence/** -text\nauthor/** -text\n",
    "acceptance.json": (F / "b204-acceptance.json").read_bytes(),
}
origins = {}


def add(name, path, expected=None):
    payload = path.read_bytes()
    assert expected is None or sha(payload) == expected, str(path)
    assert name not in artifacts or artifacts[name] == payload, name
    artifacts[name] = payload
    origins[name] = {"original": path.relative_to(F).as_posix(), "sha256": sha(payload)}


def tree(source, target):
    directory = F / source
    paths = sorted(p for p in directory.rglob("*") if p.is_file() and "__pycache__" not in p.parts)
    assert paths, source
    allowed = {".json", ".txt", ".log", ".py", ".kt", ".md", ".png", ".diff", ".xml", ".tsv"}
    assert all(p.suffix in allowed for p in paths), source
    for path in paths:
        add(target + "/" + path.relative_to(directory).as_posix(), path)


plan = load(F / "b204-closure-input-plan.json")
assert plan["packetFiles"] == 548 and len(plan["files"]) == 754
for target, row in plan["files"].items():
    add(target, F.joinpath(*row["source"].split("/")), row["sha256"])
artifacts["evidence/raw-input-map.json"] = encode(plan["rawInputMap"])
artifacts["evidence/excluded-generated-binaries.json"] = encode(plan["excludedGeneratedBinaries"])
reports = []
for facet, stages in acceptance["receipts"].items():
    for stage, chosen in stages.items():
        path = F / chosen["path"]
        record = load(path)
        receipt_name = f"reports/{facet}-{stage}-receipt.json"
        add(receipt_name, path, chosen["sha256"])
        add(f"reports/{facet}-{stage}-supplement.json",
            F / chosen["supplement"], chosen["supplementSha256"])
        for index, extra in enumerate(chosen["deliverySupplements"], 1):
            add(f"reports/{facet}-{stage}-delivery-{index}.json",
                F / extra["path"], extra["sha256"])
        for number, item in enumerate(record["reports"], 1):
            name = f"reports/{facet}-{stage}-report-{number}.md"
            add(name, path.parent / f"{facet}-report-{number}.md", item["sha256"])
            reports.append({
                "facet": facet, "stage": stage, "snapshot": record["snapshot"],
                "responseModels": record["observedResponseModels"], "report": name,
                "sha256": item["sha256"], "receipt": receipt_name,
                "receiptSha256": chosen["sha256"],
            })

for prefix in ("b204-six-author-v2", "b204-review-v1"):
    render = load(F / (prefix + "-render") / "results.json")
    assert len(render["captures"]) == 36
    for row in render["captures"]:
        assert sha((F / (prefix + "-render") / row["screenshot"]).read_bytes()) == row["screenshotSha256"]
    tree(prefix + "-render", "evidence/" + prefix.removeprefix("b204-") + "-render")
    tree(prefix + "-table-edges", "evidence/" + prefix.removeprefix("b204-") + "-tables")

for name in (
    "b204-editorial-dispositions.json", "b204-correctness-process-exception.json",
    "b204-correctness-confirmation-process-exception.json", "b204-correctness-cumulative-delivery.json",
    "b204-confirmation-packet-verification.json", "b204-six-author-v2-diagnostics.json",
    "b204-six-review-v1-diagnostics.json", "b204-new-glyph-check-0633ae36089d.json",
    "b204-closure-input-plan.json", "b204-closure-input-plan-before-count.json",
    "b204-integration-lineend-diagnosis.json", "b204-integration-local-commit.json",
    "b204-integration-local-commit-v2.json", "b204-publisher-parent-regression.json",
    "b204-final-integration.json", "b204-closure-custody-correction.json",
):
    add("evidence/" + name, F / name)
for path in sorted(F.glob("b204*.py")):
    add("author/" + path.name, path)
for path in sorted(F.glob("b204*.kt")):
    add("author/" + path.name, path)

for item in integration["evidenceFiles"]:
    add("evidence/integrated/" + item["archiveName"], F / item["path"], item["sha256"])
for directory in integration["gateDirectories"]:
    tree(directory, "evidence/" + directory.removeprefix("b204-"))
for prefix in ("b204-six-author-v2-preview", "b204-review-v1-preview"):
    add("evidence/" + prefix + "-inventory.json", F / prefix / "inventory.json")

excluded_new = {}
for item in integration["nativeResults"]:
    result_path = F / item["path"]
    results = load(result_path)
    add("evidence/native-runs/" + item["archiveName"], result_path, item["sha256"])
    for index, command in enumerate(results["commands"], 1):
        report_path = F / command["report"]
        report = load(report_path)
        target = f"evidence/native-runs/{item['label']}/{index:02d}-{command['name']}"
        add(target + "/report.json", report_path, command["reportSha256"])
        for leaf in ("stdout.tsv", "stderr.txt", "pairs.tsv", "input-hashes.json"):
            path = report_path.parent / leaf
            if path.exists():
                add(target + "/" + leaf, path)
        for path in report_path.parent.glob("*.bin"):
            excluded_new[path.relative_to(F).as_posix()] = {
                "sha256": sha(path.read_bytes()), "bytes": path.stat().st_size,
                "disposition": "Generated native input retained locally; exact runtime source hashes, serialization code and execution report are archived.",
            }
        compiler = report_path.parent / "compiler"
        if not compiler.exists():
            compiler = report_path.parent.parent / "compiler"
        if compiler.exists():
            for path in sorted(compiler.glob("*")):
                if path.suffix in {".kt", ".json", ".txt"}:
                    add(target + "/compiler-" + path.name, path)
                elif path.suffix == ".jar":
                    excluded_new[path.relative_to(F).as_posix()] = {
                        "sha256": sha(path.read_bytes()), "bytes": path.stat().st_size,
                        "disposition": "Generated compiler output retained locally; source and toolchain/execution hashes are archived.",
                    }
artifacts["evidence/integrated-generated-binaries.json"] = encode(excluded_new)

native_binding = load(F / "b201-native-source-binding.json")
native_directory = Path(native_binding["sourceDirectory"])
for row in native_binding["sourceFiles"]:
    add("evidence/native-callers/" + row["file"], native_directory / row["file"], row["sha256"])
for name, expected in native_binding["retrievalReceipts"].items():
    add("evidence/native-callers/" + name, native_directory / name, expected)
add("evidence/native-callers/current-binding.json", F / "b204-native-source-author-v2" / "receipt.json")
add("evidence/native-harness/word-guards-Replay.kt", F / "b200-native-guards" / "compiler" / "Replay.kt")
add("evidence/native-harness/shared-toolchain.json",
    F / "b203-native-reading" / "compiler" / "toolchain.json",
    "08062dd23602ab4fc8f8da3d13cb3263b35c031e9ee7fc9a57a5605dea3a5a92")
archived_hashes = {sha(raw) for raw in artifacts.values()}
native_custody = []
for item in integration["nativeResults"]:
    for command in load(F / item["path"])["commands"]:
        report = load(F / command["report"])
        checked = {}
        for key in ("compiledSourceSha256", "stdoutSha256", "stderrSha256",
                    "pairsSha256", "inputHashesSha256", "toolchainRecordSha256"):
            if key in report:
                assert report[key] in archived_hashes, (command["report"], key, report[key])
                checked[key] = report[key]
        native_custody.append({"report": command["report"], "archivedEvidenceHashes": checked})
artifacts["evidence/integrated-native-custody.json"] = encode(native_custody)

source_path = "docs/n1-sources/source-index.json"
source_raw = rawgit("show", BASE + ":" + source_path)
assert source_raw == rawgit("show", HEAD + ":" + source_path)
index = json.loads(source_raw)
pending = [r for r in index if r["statusAtFreeze"] == "pending"]
with tarfile.open(fileobj=io.BytesIO(rawgit("archive", "--format=tar", BASE, "kanji"))) as archive:
    cards = {r.name: archive.extractfile(r).read() for r in archive.getmembers()
             if r.isfile() and r.name.endswith(".md")}
delivered = [r for r in pending if r["article"] in cards]
remaining = [r for r in pending if r["article"] not in cards]
levels = Counter(int(re.search(rb"(?m)^jlpt: ([1-5])\r?$", cards[r["article"]]).group(1)) for r in delivered)
assert len(index) == 1232 and len(pending) == 1228
assert len(delivered) == 1043 and len(remaining) == 185 and levels == {1: 1037, 2: 6}
assert set(ledger["members"]) <= {r["kanji"] for r in remaining}
previous = rawgit("show", BASE + ":docs/n1-reviews/batch-203-publication/provenance.json")
assert json.loads(previous)["sourceAccounting"] == {
    "delivered": 1043, "n1Additions": 1037, "n2Placements": 6,
    "remaining": 185, "overallN1TaskComplete": False,
}
artifacts["author/b204-baseline-accounting.json"] = encode({
    "baseCommit": BASE, "selectionBase": SELECTION, "sourceIndexSha256": sha(source_raw),
    "previousPublicationReceiptSha256": sha(previous), "sourceRows": len(index),
    "frozenAdditions": len(pending), "delivered": len(delivered), "levels": dict(levels),
    "undelivered": len(remaining),
    "remainingGrades": dict(Counter(str(r["metadata"]["grade"]) for r in remaining)),
    "remainingSourceRows": [{"sourceRow": r["sourceRow"], "kanji": r["kanji"]} for r in remaining],
    "method": "Actual live-base Git blobs versus frozen source rows, reconciled with the prior immutable publication receipt. The six local candidates are not counted as delivered.",
})
post = {"merged": True, "upstream": BASE, "previousHead": integration["previousHead"]}
artifacts["author/b204-integration-evidence.json"] = encode({
    "reviewedSnapshot": REVIEWED, "learnerReviewedSnapshot": REVIEWED,
    "integratedSnapshot": HEAD, "baseCommit": BASE, "selectionBase": SELECTION,
    "reviewedPaths": runtime, "postReviewIntegration": post,
    "manifestSha256": sha(manifest_raw), "integrationReceiptSha256": sha(encode(integration)),
    "limits": "All24 B204 runtime blobs match the reviewed snapshot byte for byte. The aggregate manifest intentionally differs after preserving accepted upstream words; it is checked separately, not falsely included among unchanged reviewed paths. Earlier local merges and all original evidence remain in history.",
})

lines = [
    "# B204 review closure", "",
    f"**Snapshot:** learner `{REVIEWED}`; integrated `{HEAD}`; accepted base `{BASE}`; selection base `{SELECTION}`.",
    "", "**Scope:** 佑・倖・倭・偲・匡・叡; six supporting word articles; six retained-card additions; 19 frozen reading dispositions and 12 reciprocal pairs.",
    "", "**Verdicts:** correctness, consistency/quiz safety, scoped coverage and comprehensibility **CLEAN** within the separately assigned and inspected scopes. This is not exhaustive certification.",
    "", "| Facet | Actual response/usage model | Initial / confirmation / addendum responses |",
    "|---|---|---|",
]
for facet, counts in acceptance["responseCounts"].items():
    model = next(iter(acceptance["launchAndActualModels"][facet].values()))["responseAndUsage"]
    lines.append(f"| {facet} | {model} | " + " / ".join(str(n) for n in counts.values()) + " |")
lines += ["", "**Findings:**", "", "| Finding | Disposition | Evidence |", "|---|---|---|"]
for finding in acceptance["findings"]:
    lines.append("| " + finding["id"] + " | " + finding["disposition"] + " | "
                 + finding["evidence"].replace("|", "&#124;") + " |")
lines += ["", "**Scope and evidence boundaries:**"]
for facet, scope in acceptance["verdictScopes"].items():
    lines.append("\n- **" + facet + ":** " + scope)
lines += ["", "**Process:** " + acceptance["processDisposition"],
          "", "**Optional:** the remaining nonblocking notes above remain optional; no extra content was added to force agreement.",
          "", "**Limits:**", ""]
lines += ["- " + limit for limit in acceptance["limits"]]
lines += [
    "- The final integration receipt and exact input bindings distinguish completed local checks from still-pending public delivery. Earlier review/render/native records are not relabeled as runs at the integrated commit.",
    "", "**Accounting:** 1,043/1,228 additions delivered at the accepted base;185 absent. These six reviewed candidates remain unpublished at closure. Publication receipts, not this document, advance membership accounting.",
    "", "Complete original reports, additive corrections, execution receipts, raw diagnostics and source/code bindings are retained alongside `acceptance.json` and `provenance.json`.", "",
]
artifacts["reconciliation.md"] = "\n".join(lines).encode("utf-8")
artifacts["provenance.json"] = encode({
    "schemaVersion": 1, "batch": 204, "governingIssue": 60,
    "baseCommit": BASE, "selectionBase": SELECTION, "initialSnapshot": INITIAL,
    "learnerReviewedSnapshot": REVIEWED, "reviewedSnapshot": REVIEWED, "integratedSnapshot": HEAD,
    "contentVersion": integration["contentVersion"], "runtimePublished": False,
    "reviewIdentity": "Blind Claude correctness, GPT consistency/quiz safety and Gemini comprehensibility; verified response/usage families and original-reviewer confirmations. Correctness's two tool-overlap exceptions, corrected claims and serial coverage addendum remain explicit. Integrated runtime is separately bound without relabeling the reviews.",
    "reports": reports, "responseCounts": acceptance["responseCounts"],
    "usageCounts": acceptance["usageCounts"], "serialReview": acceptance["execution"],
    "reconciliation": "reconciliation.md", "reconciliationSha256": sha(artifacts["reconciliation.md"]),
    "origins": origins,
    "evidence": {name: sha(raw) for name, raw in artifacts.items() if name.startswith("evidence/")},
    "limits": "Byte-exact retained evidence is not an additional review. Private event transcripts, compiler/JRE/JAR/generated binary payloads and full proprietary publisher pages are not archived. Explicit exclusion inventories retain checksums and limits.",
})
artifacts["capture-inventory.json"] = encode({
    "snapshot": HEAD, "files": {name: {"sha256": sha(raw), "bytes": len(raw)} for name, raw in artifacts.items()},
    "limits": "Byte custody excluding this self-describing inventory, not comprehension or public delivery.",
})
ledger.update(
    status="review closed; publication pending", initialSnapshot=INITIAL,
    learnerReviewedSnapshot=REVIEWED, reviewedSnapshot=REVIEWED, integratedSnapshot=HEAD,
    reviewClosed=ledger["members"], postReviewIntegration=post,
    review={
        "closure": "../n1-reviews/batch-204-closure/provenance.json",
        "acceptance": "Three verified independent model families and original-reviewer confirmations; separate facet/coverage verdicts, all dispositions, bounded visual exposure and both correctness process exceptions remain in acceptance.json.",
    },
    accounting={
        "frozenPendingRecords": 1228, "publishedPendingRecordsWithCards": 1043,
        "publishedN1Additions": 1037, "n2Placements": 6, "undelivered": 185,
        "notStarted": 179, "reviewedAwaitingPublicationAtClosure": 6, "overallN1TaskComplete": False,
    },
)
ledger["draftOnlyAccounting"]["scope"] = (
    "Historical pre-publication draft inventory at the reviewed snapshot. "
    "Current delivery is determined by runtimePublished, publication and accounting.")
ledger["limits"] = acceptance["limits"] + integration["limits"]
longest = max(len(str(destination.joinpath(*name.split("/")))) for name in artifacts)
assert longest < 260, longest
assert (ROOT / "manifest.json").read_bytes() == manifest_raw
if sys.argv[1] == "--write":
    for name, raw in artifacts.items():
        path = destination.joinpath(*name.split("/"))
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(raw)
        assert path.read_bytes() == raw
    ledger_path.write_bytes(encode(ledger))
print(json.dumps({
    "mode": sys.argv[1], "snapshot": HEAD, "artifacts": len(artifacts), "reports": len(reports),
    "archivedBytes": sum(map(len, artifacts.values())), "longestAbsolutePath": longest,
    "deliveredBeforePublication": len(delivered), "remainingBeforePublication": len(remaining),
    "runtimePublished": False,
}))
