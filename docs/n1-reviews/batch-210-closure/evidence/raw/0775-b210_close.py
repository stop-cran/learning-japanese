"""Archive accepted B210 evidence without changing the reviewed runtime bytes."""
from collections import Counter
from pathlib import Path
import hashlib
import io
import json
import re
import subprocess
import sys
import tarfile

F, ROOT = Path(__file__).parent, Path.cwd()
sha = lambda raw: hashlib.sha256(raw).hexdigest()
encode = lambda value: (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode()
load = lambda path: json.loads(path.read_bytes())
rawgit = lambda *args: subprocess.check_output(
    ["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false",
     "-c", "core.autocrlf=false", *args], cwd=ROOT)
git = lambda *args: rawgit(*args).decode("utf-8").strip()
assert sys.argv[1:] in (["--check"], ["--write"]) and not git("status", "--porcelain")
acceptance_path, plan_path = F / "b210-acceptance.json", F / "b210-corrected-custody.json"
acceptance, plan = load(acceptance_path), load(plan_path)
INITIAL, REVIEWED, BASE, SELECTION = (acceptance[key] for key in ("initialSnapshot", "snapshot", "baseCommit", "selectionBase"))
assert git("rev-parse", "HEAD") == REVIEWED and git("rev-parse", "origin/main") == BASE
assert acceptance["integratedSnapshot"] == acceptance["learnerReviewedSnapshot"] == REVIEWED
assert plan["acceptanceSha256"] == sha(acceptance_path.read_bytes())
assert acceptance["reviewsAccepted"] == ["correctness", "consistency", "comprehensibility"]
assert acceptance["actionableOpenFindings"] == acceptance["pendingReportClarifications"] == []
assert len(acceptance["articleVerdicts"]) == 21
ledger_path = ROOT / "docs/n1-sources/batch-210-progress.json"
reconciliation_path = ROOT / "docs/n1-sources/batch-210-review-reconciliation.json"
ledger = load(ledger_path)
assert ledger["base"] == ledger["baseCommit"] == BASE and ledger["selectionBase"] == SELECTION
assert not ledger["runtimePublished"] and not ledger["published"] and len(ledger["members"]) == 5
assert not reconciliation_path.exists()
manifest_raw = rawgit("show", REVIEWED + ":manifest.json")
assert (ROOT / "manifest.json").read_bytes() == manifest_raw
assert sha(manifest_raw) == acceptance["manifestSha256"]
manifest = json.loads(manifest_raw)
runtime = git("diff", "--name-only", BASE, REVIEWED, "--", "kanji", "words", "articles", "strokes").splitlines()
statuses = Counter(line.split("\t")[0] for line in git("diff", "--name-status", BASE, REVIEWED, "--", *runtime).splitlines())
assert len(runtime) == 26 and statuses == {"A": 16, "M": 10}
for row in acceptance["articleVerdicts"]:
    assert manifest["files"][row["article"]] == row["runtimeSha256"]
    assert sha(rawgit("show", REVIEWED + ":" + row["article"]).replace(b"\r\n", b"\n")) == row["runtimeSha256"]
destination = ROOT / "docs/n1-reviews/batch-210-closure"
assert not destination.exists()
artifacts = {".gitattributes": b"reports/** -text\nevidence/** -text\nauthor/** -text\n",
             "acceptance.json": acceptance_path.read_bytes()}
origins = {}


def add(name, path, expected=None):
    payload = path.read_bytes()
    assert expected is None or sha(payload) == expected, str(path)
    assert name not in artifacts or artifacts[name] == payload, name
    artifacts[name] = payload
    origins[name] = {"original": path.relative_to(F).as_posix(), "sha256": sha(payload)}


assert plan["packetFiles"] == 631 and len(plan["files"]) > 1361
for target, row in plan["files"].items():
    add(target, F / row["source"], row["sha256"])
artifacts["evidence/raw-input-map.json"] = encode(plan["rawInputMap"])
artifacts["evidence/excluded-payloads.json"] = encode(plan["excludedGeneratedOrPublisherPayloads"])
derivative = load(F / "b210-public-reports/derivative-provenance.json")
unsafe = set(derivative["originals"])
original_source_report = (F / derivative["originals"][0]).read_text("utf-8")
definition_line = next(line for line in original_source_report.splitlines() if line.startswith("1. 押捺:"))
removed_definition = re.search(r' has [^"\n]+"([^"\n]+)"', definition_line).group(1).encode()
assert sha(removed_definition) == derivative["removedQuotationSha256"]
reports, confirmations = [], []
stages_to_copy = [(facet, stage, chosen, True) for facet, stages in acceptance["receipts"].items()
                  for stage, chosen in stages.items()]
historical = F / "b210-review-runs/correctness/policy/receipt.json"
stages_to_copy.append(("correctness", "historical-policy-overlap",
                      {"path": historical.relative_to(F).as_posix(), "sha256": sha(historical.read_bytes())}, False))
for facet, stage, chosen, counted in stages_to_copy:
    path = F / chosen["path"]
    record = load(path)
    receipt_name = f"reports/{facet}-{stage}-receipt.json"
    add(receipt_name, path, chosen["sha256"])
    for number, item in enumerate(record["reports"], 1):
        original = path.parent / f"report-{number}.md"
        assert sha(original.read_bytes()) == item["sha256"]
        report_name = f"reports/{facet}-{stage}-report-{number}.md"
        public_derivative = original.relative_to(F).as_posix() in unsafe
        if public_derivative:
            assert item["sha256"] == derivative["originalSha256"]
            add(report_name, F / derivative["publicDerivative"], derivative["publicSha256"])
        else:
            add(report_name, original, item["sha256"])
        reports.append({
            "facet": facet, "stage": stage, "snapshot": record["snapshot"], "report": report_name,
            "responseModels": record["observedResponseModels"], "sha256": sha(artifacts[report_name]),
            "originalSha256": item["sha256"], "publicDerivative": public_derivative,
            "receipt": receipt_name, "receiptSha256": chosen["sha256"], "countedInExecution": counted,
        })
    if stage == "confirmation-final":
        confirmations.append({
            "facet": facet, "snapshot": record["snapshot"], "kind": "bounded learner confirmation",
            "actualResponseAndUsageModel": acceptance["actualResponseAndUsageModels"][facet],
            "responseRecords": acceptance["responseCounts"][facet][stage],
            "usageRecords": acceptance["usageCounts"][facet][stage],
            "receipt": "../n1-reviews/batch-210-closure/" + receipt_name,
            "receiptSha256": chosen["sha256"], "scope": acceptance["verdictScopes"][facet],
        })
assert len(confirmations) == 3 and sum(row["publicDerivative"] for row in reports) == 2
for name in ("b210-initial-custody.json", "b210-corrected-custody.json", "b210-review-routing-final.json"):
    add("evidence/" + name, F / name)
for pattern in ("b210*.py", "b210*.kt"):
    for path in sorted(F.glob(pattern)):
        add("author/" + path.name, path)
source_path = "docs/n1-sources/source-index.json"
source_raw = rawgit("show", BASE + ":" + source_path)
assert source_raw == rawgit("show", REVIEWED + ":" + source_path)
assert sha(source_raw) == "0d517145b92c19ea4a17ba5aa9ca12c18f408001fdc01f0f7bb1a99659bbe1dd"
candidate_path = "docs/n1-sources/baseline-word-candidates.json"
candidate_raw = rawgit("show", BASE + ":" + candidate_path)
assert candidate_raw == rawgit("show", REVIEWED + ":" + candidate_path)
assert sha(candidate_raw) == "5e82f1f1c1f7f0893b767131a31151b2484c0cd753d21bc9f15b6d59e6fb7dfd"
index = json.loads(source_raw)
pending = [row for row in index if row["statusAtFreeze"] == "pending"]
with tarfile.open(fileobj=io.BytesIO(rawgit("archive", "--format=tar", BASE, "kanji"))) as archive:
    cards = {row.name: archive.extractfile(row).read() for row in archive.getmembers()
             if row.isfile() and row.name.endswith(".md")}
delivered = [row for row in pending if row["article"] in cards]
remaining = [row for row in pending if row["article"] not in cards]
levels = Counter(int(re.search(rb"(?m)^jlpt: ([1-5])\r?$", cards[row["article"]]).group(1)) for row in delivered)
assert len(index) == 1232 and len(pending) == 1228
assert len(delivered) == 1076 and len(remaining) == 152 and levels == {1: 1070, 2: 6}
assert set(ledger["members"]) <= {row["kanji"] for row in remaining}
previous = rawgit("show", BASE + ":docs/n1-reviews/batch-209-publication/provenance.json")
assert json.loads(previous)["sourceAccounting"] == {
    "delivered": 1076, "n1Additions": 1070, "n2Placements": 6, "remaining": 152, "overallN1TaskComplete": False,
}
artifacts["author/b210-baseline-accounting.json"] = encode({
    "baseCommit": BASE, "selectionBase": SELECTION, "sourceIndexSha256": sha(source_raw),
    "previousPublicationReceiptSha256": sha(previous), "sourceRows": len(index),
    "frozenAdditions": len(pending), "delivered": len(delivered), "levels": dict(levels),
    "undelivered": len(remaining), "remainingGrades": dict(Counter(str(row["metadata"]["grade"]) for row in remaining)),
    "remainingSourceRows": [{"sourceRow": row["sourceRow"], "kanji": row["kanji"]} for row in remaining],
    "method": "Accepted-base Git blobs, frozen source membership and prior publication receipt; candidates are not counted as delivered.",
})
post = {"merged": False, "upstream": BASE, "explanation": "The original integration merge preceded expanded/final reviews; no merge followed final review."}
artifacts["author/b210-integration-evidence.json"] = encode({
    "reviewedSnapshot": REVIEWED, "learnerReviewedSnapshot": REVIEWED, "integratedSnapshot": REVIEWED,
    "baseCommit": BASE, "selectionBase": SELECTION, "reviewedPaths": runtime,
    "priorIntegration": ledger["integration"], "postReviewIntegration": post,
    "contentVersion": manifest["contentVersion"], "manifestSha256": sha(manifest_raw),
    "runtimeDelta": dict(statuses), "reviewedBlobSha256": {name: sha(rawgit("show", REVIEWED + ":" + name)) for name in runtime},
    "hashBoundary": "Raw Git bytes and normalized runtime hashes checked separately.",
    "limits": "Twenty unchanged article bodies carry qualified earlier review; final review covers the sole English word change. Closure preserves all26 changed runtime paths. Local proofs are not public delivery.",
})
reconciliation = {
    "schemaVersion": 1, "batch": 210, "governingIssue": 60,
    "status": "Original-reviewer confirmations complete; public delivery remains separate.",
    "initialSnapshot": INITIAL, "expandedSnapshot": acceptance["expandedSnapshot"],
    "learnerReviewedSnapshot": REVIEWED, "reviewedSnapshot": REVIEWED, "integratedSnapshot": REVIEWED,
    "baseCommit": BASE, "selectionBase": SELECTION,
    **{key: acceptance[key] for key in ("articleVerdicts", "findings", "reviewCorrections",
                                       "optionalDispositions", "writerDiagnostics", "execution", "limits")},
    "confirmations": confirmations, "closureAcceptance": "../n1-reviews/batch-210-closure/acceptance.json",
}
artifacts["review-reconciliation.json"] = encode(reconciliation)
lines = [
    "# B210 review closure", "",
    f"**Snapshot:** initial `{INITIAL}`; expanded `{acceptance['expandedSnapshot']}`; final `{REVIEWED}`. Integrated base `{BASE}`; selection base `{SELECTION}`. No uncommitted learner changes.", "",
    "**Scope:** 捷・捺・敦・斐・於; six new word articles and ten retained deltas:21 scopes. Twenty raw reading rows comprise five selected keys and15 source-only rows. Eighteen reciprocal pairs cover eight mapped articles. All three original facets reviewed the expanded peer articles; final confirmations cover one English word change and explicitly carry unchanged evidence.", "",
    "**Verdicts:** CLEAN means no actionable defect established within the assigned scope, not exhaustive certification. Retained verdicts cover changes and direct interactions, not inherited teaching.", "",
    "| Article | Correctness | Consistency / quiz safety | Comprehensibility | Scoped coverage |",
    "|---|---|---|---|---|",
]
for row in acceptance["articleVerdicts"]:
    label = row["article"] + (" (retained delta)" if row["scope"].startswith("retained") else "")
    lines.append(f"| `{label}` | {row['correctness']} | {row['consistencyQuizSafety']} | {row['comprehensibility']} | {row['scopedCoverage']} |")
lines += ["", "| Facet | Actual response/usage model | Stage | Responses | Usage records |",
          "|---|---|---|---|---|"]
for facet, counts in acceptance["responseCounts"].items():
    for stage, count in counts.items():
        lines.append(f"| {facet} | {acceptance['actualResponseAndUsageModels'][facet]} | {stage} | {count} | {acceptance['usageCounts'][facet][stage]} |")
lines += ["", "Twelve disjoint serial stages contain296 response and294 usage records. The combined historical C1 policy receipt is preserved but not added twice. App idle handoffs are not physical-process exit claims.", "",
          "**Findings:**"]
for row in acceptance["findings"]:
    lines.append(f"\n- **{row['id']} — {row['severity']}; {row['facet']}; {row['disposition']}; `{row['article']}:{row['initialLines'][0]}`:** "
                 + row["claim"] + " Remedy: " + row["change"] + " Evidence: " + row["evidence"] + " Confidence: " + row["confidence"] + ".")
for title, key in (("Review corrections; original reports preserved", "reviewCorrections"), ("Writer diagnostics", "writerDiagnostics")):
    lines += ["", f"**{title}:**"]
    lines.extend(f"\n- **{row['id']} — {row['disposition']}:** {row['evidence']}" for row in acceptance[key])
lines += ["", "**Optional:**"]
lines.extend(f"\n- **{row['source']}; {row['topic']} — {row['disposition']}:** {row['action']}" for row in acceptance["optionalDispositions"])
lines += ["", "**Limits:**"]
lines.extend("\n- " + value for value in acceptance["limits"])
lines += ["", "**Execution deviation:** " + acceptance["execution"]["processDeviation"], "",
          "**Accounting:**1,076/1,228 additions delivered at base =1,070 N1 +six preserved N2;152 absent. These five reviewed candidates are not yet delivered. Verified publication alone advances those counts.", "",
          "All727 initial custody artifacts remain intact. One complete proprietary definition in two identical report occurrences uses a labeled public derivative; untouched originals and checksums remain local. Byte custody is not another review.", ""]
artifacts["reconciliation.md"] = "\n".join(lines).encode()
artifacts["provenance.json"] = encode({
    "schemaVersion": 1, "batch": 210, "governingIssue": 60, "baseCommit": BASE, "selectionBase": SELECTION,
    "initialSnapshot": INITIAL, "learnerReviewedSnapshot": REVIEWED, "reviewedSnapshot": REVIEWED,
    "integratedSnapshot": REVIEWED, "contentVersion": manifest["contentVersion"], "runtimePublished": False,
    "reviewIdentity": acceptance["reviewIdentity"], "reports": reports,
    "responseCounts": acceptance["responseCounts"], "usageCounts": acceptance["usageCounts"],
    "serialReview": acceptance["execution"], "publicReportDerivative": derivative,
    "reconciliation": "reconciliation.md", "reconciliationSha256": sha(artifacts["reconciliation.md"]),
    "origins": origins, "evidence": {name: sha(raw) for name, raw in artifacts.items() if name.startswith("evidence/")},
    "limits": "Byte custody is not another review. Private events/reasoning, credentials and full proprietary pages are excluded. Generated payloads retain hashes/source bindings.",
})
artifacts["capture-inventory.json"] = encode({
    "snapshot": REVIEWED, "integratedSnapshot": REVIEWED,
    "files": {name: {"sha256": sha(raw), "bytes": len(raw)} for name, raw in artifacts.items()},
    "limits": "Byte custody excluding this self-describing inventory; not comprehension or publication.",
})
ledger.update(
    status="review closed; publication pending", initialSnapshot=INITIAL, learnerReviewedSnapshot=REVIEWED,
    reviewedSnapshot=REVIEWED, integratedSnapshot=REVIEWED, reviewClosed=ledger["members"], postReviewIntegration=post,
    review={"closure": "../n1-reviews/batch-210-closure/provenance.json",
            "acceptance": "Three verified independent families; serial original-reviewer expanded reviews and bounded final confirmations; separate facet/coverage verdicts."},
    accounting={"frozenPendingRecords": 1228, "publishedPendingRecordsWithCards": 1076,
                "publishedN1Additions": 1070, "n2Placements": 6, "undelivered": 152,
                "notStarted": 147, "reviewedAwaitingPublicationAtClosure": 5, "overallN1TaskComplete": False},
)
ledger["draftOnlyAccounting"]["scope"] = "Historical draft inventory; current delivery is determined by runtimePublished, publication and accounting."
ledger["reviewCorrectionState"]["boundary"] = "Original-reviewer confirmations complete. Initial author dispositions above are historical; final evidence/statuses are in the linked reconciliation. No publication claim."
ledger["reviewCorrectionState"]["reconciliation"] = "batch-210-review-reconciliation.json"
ledger["limits"] = acceptance["limits"]
longest = max(len(str(destination.joinpath(*name.split("/")))) for name in artifacts)
assert longest < 260 and (ROOT / "manifest.json").read_bytes() == manifest_raw
assert not any(name.endswith(".jsonl") or "events.jsonl" in name for name in artifacts)
for name, payload in artifacts.items():
    assert sha(payload) != derivative["originalSha256"], ("unsafe original source report", name)
    assert removed_definition not in payload, ("omitted proprietary definition", name)
    assert not re.search(rb"(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,}|-----BEGIN (?:RSA |OPENSSH )?PRIVATE KEY-----)", payload), name
if sys.argv[1] == "--write":
    for name, payload in artifacts.items():
        path = destination.joinpath(*name.split("/"))
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(payload)
        assert path.read_bytes() == payload
    ledger_path.write_bytes(encode(ledger))
    reconciliation_path.write_bytes(encode(reconciliation))
print(json.dumps({"mode": sys.argv[1], "snapshot": REVIEWED, "artifacts": len(artifacts),
                  "reports": len(reports), "publicDerivatives": sum(row["publicDerivative"] for row in reports),
                  "archivedBytes": sum(map(len, artifacts.values())), "longestAbsolutePath": longest,
                  "deliveredBeforePublication": len(delivered), "remainingBeforePublication": len(remaining),
                  "runtimePublished": False}))
