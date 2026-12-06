"""Archive B205's bounded acceptance without changing its reviewed runtime."""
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
BASE = "03ab49d3433cd84540495b3de317877f33a68f0f"
INITIAL = "1319c8e35ea327d6c9742c0a6ca7d9d3b1a875b1"
REVIEWED = "87919d6d087083f727bf01fd30513ef7aa9c5110"
sha = lambda raw: hashlib.sha256(raw).hexdigest()
encode = lambda value: (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
load = lambda path: json.loads(path.read_bytes())
rawgit = lambda *a: subprocess.check_output(
    ["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false",
     "-c", "core.autocrlf=false", *a], cwd=ROOT)
git = lambda *a: rawgit(*a).decode("utf-8").strip()
assert sys.argv[1:] in (["--check"], ["--write"])
assert not git("status", "--porcelain")
assert git("rev-parse", "HEAD") == REVIEWED and git("rev-parse", "origin/main") == BASE
acceptance_path = F / "b205-acceptance.json"
assert sha(acceptance_path.read_bytes()) == "85d3e6a59028ce53534d08a1ca6672d8809cfb30bb1ab3a82ee67e9537d6a001"
acceptance = load(acceptance_path)
assert acceptance["snapshot"] == REVIEWED and acceptance["baseCommit"] == BASE
assert acceptance["reviewsAccepted"] == ["correctness", "consistency", "comprehensibility"]
assert acceptance["actionableOpenFindings"] == acceptance["pendingReportClarifications"] == []
assert len(acceptance["articleVerdicts"]) == 17
ledger_path = ROOT / "docs" / "n1-sources" / "batch-205-progress.json"
reconciliation_path = ROOT / "docs" / "n1-sources" / "batch-205-review-reconciliation.json"
ledger, reconciliation = load(ledger_path), load(reconciliation_path)
assert ledger["baseCommit"] == ledger["base"] == ledger["selectionBase"] == BASE
assert not ledger["runtimePublished"] and not ledger["published"]
manifest_raw = (ROOT / "manifest.json").read_bytes()
assert manifest_raw == rawgit("show", REVIEWED + ":manifest.json")
assert sha(manifest_raw) == acceptance["manifestSha256"]
manifest = json.loads(manifest_raw)
assert manifest["contentVersion"] == acceptance["contentVersion"] == "0f55c38aad02f21e"
runtime = git("diff", "--name-only", BASE, REVIEWED, "--",
              "kanji", "words", "articles", "strokes").splitlines()
assert len(runtime) == 23
diff_statuses = Counter(line.split("\t")[0] for line in git(
    "diff", "--name-status", BASE, REVIEWED, "--", *runtime).splitlines())
assert diff_statuses == {"A": 19, "M": 4}
for row in acceptance["articleVerdicts"]:
    assert manifest["files"][row["article"]] == row["runtimeSha256"]
    committed = rawgit("show", REVIEWED + ":" + row["article"])
    assert sha(committed.replace(b"\r\n", b"\n")) == row["runtimeSha256"], row["article"]
    if "not a new read" in row["reviewBasis"]:
        assert rawgit("show", INITIAL + ":" + row["article"]) == rawgit("show", REVIEWED + ":" + row["article"])

destination = ROOT / "docs" / "n1-reviews" / "batch-205-closure"
assert not destination.exists()
artifacts = {
    ".gitattributes": b"reports/** -text\nevidence/** -text\nauthor/** -text\n",
    "acceptance.json": acceptance_path.read_bytes(),
}
origins = {}


def add(name, path, expected=None):
    payload = path.read_bytes()
    assert expected is None or sha(payload) == expected, str(path)
    assert name not in artifacts or artifacts[name] == payload, name
    artifacts[name] = payload
    origins[name] = {"original": path.relative_to(F).as_posix(), "sha256": sha(payload)}


plan_path = F / "b205-corrected-custody.json"
assert sha(plan_path.read_bytes()) == "d45b8c880cc935998c377948f9bb578bb2f5af7b38b6e1e5afe3a0de9aceeb65"
plan = load(plan_path)
assert plan["packetFiles"] == 341 and len(plan["files"]) == 614
for target, row in plan["files"].items():
    add(target, F.joinpath(*row["source"].split("/")), row["sha256"])
artifacts["evidence/raw-input-map.json"] = encode(plan["rawInputMap"])
artifacts["evidence/excluded-generated-binaries.json"] = encode(plan["excludedGeneratedBinaries"])

reports, confirmations = [], []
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
        if stage == "confirmation":
            confirmations.append({
                "facet": facet, "snapshot": REVIEWED,
                "actualModel": acceptance["launchAndActualModels"][facet][stage]["responseAndUsage"],
                "responseRecords": acceptance["responseCounts"][facet][stage],
                "usageRecords": acceptance["usageCounts"][facet][stage],
                "receipt": "../n1-reviews/batch-205-closure/" + receipt_name,
                "receiptSha256": chosen["sha256"],
                "scope": acceptance["verdictScopes"][facet],
                "toolSerialization": "Maximum one direct call per response; zero overlaps or batched requests; required deliveries verified.",
            })
for name in (
    "b205-author-custody.json", "b205-corrected-custody.json",
    "b205-review-checks-crlf-diagnostic.json", "b205-review-correction-package-v2.txt",
    "b205-manifest-87919d6d0870.json", "b205-closure-hash-diagnostic.json",
):
    add("evidence/" + name, F / name)
for path in sorted(F.glob("b205*.py")):
    add("author/" + path.name, path)
for path in sorted(F.glob("b205*.kt")):
    add("author/" + path.name, path)
for facet in acceptance["reviewsAccepted"]:
    path = F / ("b205-confirmation-launch-" + facet + ".json")
    boundary = load(path)
    assert boundary["facet"] == facet and boundary["snapshot"] == REVIEWED
    add("evidence/confirmation-boundaries/" + path.name, path)
artifacts["reports/writer-citation-erratum.json"] = encode(acceptance["citationErrata"])

source_path = "docs/n1-sources/source-index.json"
source_raw = rawgit("show", BASE + ":" + source_path)
assert source_raw == rawgit("show", REVIEWED + ":" + source_path)
candidate_path = "docs/n1-sources/baseline-word-candidates.json"
assert rawgit("show", BASE + ":" + candidate_path) == rawgit("show", REVIEWED + ":" + candidate_path)
index = json.loads(source_raw)
pending = [row for row in index if row["statusAtFreeze"] == "pending"]
with tarfile.open(fileobj=io.BytesIO(rawgit("archive", "--format=tar", BASE, "kanji"))) as archive:
    cards = {row.name: archive.extractfile(row).read() for row in archive.getmembers()
             if row.isfile() and row.name.endswith(".md")}
delivered = [row for row in pending if row["article"] in cards]
remaining = [row for row in pending if row["article"] not in cards]
levels = Counter(int(re.search(rb"(?m)^jlpt: ([1-5])\r?$", cards[row["article"]]).group(1)) for row in delivered)
assert len(index) == 1232 and len(pending) == 1228
assert len(delivered) == 1049 and len(remaining) == 179 and levels == {1: 1043, 2: 6}
assert set(ledger["members"]) <= {row["kanji"] for row in remaining}
previous = rawgit("show", BASE + ":docs/n1-reviews/batch-204-publication/provenance.json")
assert json.loads(previous)["sourceAccounting"] == {
    "delivered": 1049, "n1Additions": 1043, "n2Placements": 6,
    "remaining": 179, "overallN1TaskComplete": False,
}
artifacts["author/b205-baseline-accounting.json"] = encode({
    "baseCommit": BASE, "selectionBase": BASE, "sourceIndexSha256": sha(source_raw),
    "previousPublicationReceiptSha256": sha(previous), "sourceRows": len(index),
    "frozenAdditions": len(pending), "delivered": len(delivered), "levels": dict(levels),
    "undelivered": len(remaining),
    "remainingGrades": dict(Counter(str(row["metadata"]["grade"]) for row in remaining)),
    "remainingSourceRows": [{"sourceRow": row["sourceRow"], "kanji": row["kanji"]} for row in remaining],
    "method": "Actual accepted-base Git blobs versus frozen source rows, reconciled with the prior immutable publication receipt. The six local candidates are not counted as delivered.",
})
post = {"merged": False, "upstream": BASE}
artifacts["author/b205-integration-evidence.json"] = encode({
    "reviewedSnapshot": REVIEWED, "learnerReviewedSnapshot": REVIEWED,
    "integratedSnapshot": REVIEWED, "baseCommit": BASE, "selectionBase": BASE,
    "reviewedPaths": runtime, "postReviewIntegration": post,
    "manifestSha256": sha(manifest_raw), "contentVersion": manifest["contentVersion"],
    "reviewedBlobSha256": {name: sha(rawgit("show", REVIEWED + ":" + name)) for name in runtime},
    "hashBoundary": "reviewedBlobSha256 binds raw Git bytes. Manifest files hashes normalize CRLF to LF under tools/build_manifest.py; the retained 木 blob is CRLF. Raw byte identity and normalized runtime identity are checked separately.",
    "runtimeDelta": dict(diff_statuses),
    "limits": "No integration merge was necessary: origin/main still equals the accepted selection base. All23 runtime paths and the manifest are exactly the reviewed commit. Local package/archive evidence is not public delivery.",
})

by_id = {row["id"]: row for row in acceptance["findings"]}
for finding in reconciliation["findings"]:
    final = by_id[finding["id"]]
    finding["disposition"] = final["disposition"]
    finding["confirmationEvidence"] = final["evidence"]
    finding.pop("remaining")
    if "withdrawnPremise" in final:
        finding["withdrawnPremise"] = final["withdrawnPremise"]
for initial in reconciliation["initialReviews"]:
    if "processException" in initial:
        initial["processException"]["status"] = acceptance["processDisposition"]
reconciliation.update(
    status="Original-reviewer confirmations complete; findings reconciled. Public delivery is tracked separately in batch-205-progress.json.",
    reviewedSnapshot=REVIEWED, confirmations=confirmations,
    optionalDispositions=acceptance["optionalDispositions"],
    citationErrata=acceptance["citationErrata"],
    closureAcceptance="../n1-reviews/batch-205-closure/acceptance.json",
    limits=acceptance["limits"],
)
reconciliation["authoringDiagnostics"][1]["confirmation"] = (
    "b205-review-correction-package-v2.txt explicitly checks87919d6d and0f55c38aad02f21e. "
    "b205-manifest-87919d6d0870.json separately verifies all11309 runtime hashes in the exact local Git archive. Neither is yet public delivery.")
artifacts["review-reconciliation.json"] = encode(reconciliation)

lines = [
    "# B205 review closure", "",
    f"**Snapshot:** initial `{INITIAL}`; corrected/reviewed `{REVIEWED}`; accepted and selection base `{BASE}`. No integration merge was needed.",
    "", "**Scope:** 叶・哉・啄・喬・嘉・圭; seven new word articles; changed passages of 快・木・納・角;18 frozen reading dispositions and12 reciprocal pairs.",
    "", "**Verdicts:** correctness, consistency/quiz safety, comprehensibility and scoped coverage **CLEAN** within the assigned scopes. Seven revised articles received bounded confirmations; the ten other shared articles retain their initial verdicts under verified unchanged bytes. This is not exhaustive certification.",
    "", "| Facet | Actual response/usage model | Initial / confirmation response records | Initial / confirmation usage records |",
    "|---|---|---|---|",
]
for facet, counts in acceptance["responseCounts"].items():
    model = acceptance["launchAndActualModels"][facet]["initial"]["responseAndUsage"]
    lines.append(f"| {facet} | {model} | " + " / ".join(str(n) for n in counts.values())
                 + " | " + " / ".join(str(n) for n in acceptance["usageCounts"][facet].values()) + " |")
lines += ["", "**Findings:**", "", "| Finding | Disposition | Evidence |", "|---|---|---|"]
for finding in acceptance["findings"]:
    evidence = finding["evidence"]
    if "withdrawnPremise" in finding:
        evidence += " " + finding["withdrawnPremise"]
    lines.append(f"| {finding['id']} | {finding['disposition']} | {evidence.replace('|', '&#124;')} |")
lines += ["", "**Evidence boundaries:**"]
for facet, scope in acceptance["verdictScopes"].items():
    lines.append("\n- **" + facet + ":** " + scope)
lines += ["", "**Process:** " + acceptance["processDisposition"],
          "", "**Citation erratum:** " + acceptance["citationErrata"]["correction"]
          + " The original reports remain unchanged.",
          "", "**Optional:** see `acceptance.json` for each disposition. The newly suggested Nikkoku gloss remains nonblocking and unapplied; the frozen learner snapshot was not reopened for polish.",
          "", "**Limits:**", ""]
lines += ["- " + limit for limit in acceptance["limits"]]
lines += [
    "", "**Accounting:**1,049/1,228 additions delivered at the accepted base;179 absent. These six reviewed candidates remain unpublished at closure. Public receipts, not this document, advance membership accounting.",
    "", "Complete original reports, additive confirmations/corrections, execution and image-delivery receipts, source bindings and diagnostics are retained with `acceptance.json`, `review-reconciliation.json` and `provenance.json`.", "",
]
artifacts["reconciliation.md"] = "\n".join(lines).encode("utf-8")
artifacts["provenance.json"] = encode({
    "schemaVersion": 1, "batch": 205, "governingIssue": 60,
    "baseCommit": BASE, "selectionBase": BASE, "initialSnapshot": INITIAL,
    "learnerReviewedSnapshot": REVIEWED, "reviewedSnapshot": REVIEWED, "integratedSnapshot": REVIEWED,
    "contentVersion": manifest["contentVersion"], "runtimePublished": False,
    "reviewIdentity": "Blind GPT correctness, Claude consistency/quiz safety and Gemini comprehensibility; verified response/usage families and serial original-reviewer confirmations. Initial consistency's three overlapping call pairs and corrected process/exposure claims remain explicit;21/49 initial and18/18 revised browser images are binary-delivery-bound. Bounded verdicts, not exhaustive or device certification.",
    "reports": reports, "responseCounts": acceptance["responseCounts"],
    "usageCounts": acceptance["usageCounts"], "serialReview": acceptance["execution"],
    "reconciliation": "reconciliation.md", "reconciliationSha256": sha(artifacts["reconciliation.md"]),
    "origins": origins,
    "evidence": {name: sha(raw) for name, raw in artifacts.items() if name.startswith("evidence/")},
    "limits": "Byte-exact retained evidence is not another review. Private event transcripts, generated compiler/JRE/JAR/bin/archive payloads and full proprietary publisher pages are not archived. Explicit exclusion inventories retain checksums and scope limits.",
})
artifacts["capture-inventory.json"] = encode({
    "snapshot": REVIEWED,
    "files": {name: {"sha256": sha(raw), "bytes": len(raw)} for name, raw in artifacts.items()},
    "limits": "Byte custody excluding this self-describing inventory, not comprehension or public delivery.",
})
ledger.update(
    status="review closed; publication pending", initialSnapshot=INITIAL,
    learnerReviewedSnapshot=REVIEWED, reviewedSnapshot=REVIEWED, integratedSnapshot=REVIEWED,
    reviewClosed=ledger["members"], postReviewIntegration=post,
    review={
        "closure": "../n1-reviews/batch-205-closure/provenance.json",
        "acceptance": "Three verified independent model families and original-reviewer confirmations; separate facet/coverage verdicts, preserved process exception, bounded visual exposure and all finding dispositions in acceptance.json.",
    },
    accounting={
        "frozenPendingRecords": 1228, "publishedPendingRecordsWithCards": 1049,
        "publishedN1Additions": 1043, "n2Placements": 6, "undelivered": 179,
        "notStarted": 173, "reviewedAwaitingPublicationAtClosure": 6, "overallN1TaskComplete": False,
    },
)
ledger["draftOnlyAccounting"]["scope"] = (
    "Historical pre-publication draft inventory at the reviewed snapshot. "
    "Current delivery is determined by runtimePublished, publication and accounting.")
ledger["limits"] = acceptance["limits"]
longest = max(len(str(destination.joinpath(*name.split("/")))) for name in artifacts)
assert longest < 260
assert (ROOT / "manifest.json").read_bytes() == manifest_raw
if sys.argv[1] == "--write":
    for name, raw in artifacts.items():
        path = destination.joinpath(*name.split("/"))
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(raw)
        assert path.read_bytes() == raw
    ledger_path.write_bytes(encode(ledger))
    reconciliation_path.write_bytes(encode(reconciliation))
print(json.dumps({
    "mode": sys.argv[1], "snapshot": REVIEWED, "artifacts": len(artifacts), "reports": len(reports),
    "archivedBytes": sum(map(len, artifacts.values())), "longestAbsolutePath": longest,
    "deliveredBeforePublication": len(delivered), "remainingBeforePublication": len(remaining),
    "runtimePublished": False,
}))
