"""Archive B207 acceptance while preserving the reviewed learner bytes."""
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
BASE = "b9228b49c381aa1ddbd9478e49e4d9996cbe5420"
SELECTION = "b9228b49c381aa1ddbd9478e49e4d9996cbe5420"
INITIAL = "832e38bf973109d7bbac23b803214bafc272ffe8"
REVIEWED = "f25e5cbbf4d61761a391f33ba0ed352b0312e817"
INTEGRATED = "f25e5cbbf4d61761a391f33ba0ed352b0312e817"
sha = lambda raw: hashlib.sha256(raw).hexdigest()
encode = lambda value: (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode()
load = lambda path: json.loads(path.read_bytes())
rawgit = lambda *args: subprocess.check_output(
    ["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false",
     "-c", "core.autocrlf=false", *args], cwd=ROOT)
git = lambda *args: rawgit(*args).decode("utf-8").strip()
assert sys.argv[1:] in (["--check"], ["--write"])
assert not git("status", "--porcelain")
assert git("rev-parse", "HEAD") == INTEGRATED and git("rev-parse", "origin/main") == BASE
acceptance_path = F / "b207-acceptance-v2.json"
assert sha(acceptance_path.read_bytes()) == "e3ba2c00d688a4640a0d56b726c1d420446ae9347f9b8e51b49c4b06e2b386ff"
acceptance = load(acceptance_path)
assert acceptance["snapshot"] == REVIEWED and acceptance["integratedSnapshot"] == INTEGRATED
assert acceptance["actionableOpenFindings"] == acceptance["pendingReportClarifications"] == []
assert acceptance["reviewsAccepted"] == ["correctness", "consistency", "comprehensibility"]
assert len(acceptance["articleVerdicts"]) == 17
ledger_path = ROOT / "docs" / "n1-sources" / "batch-207-progress.json"
reconciliation_path = ROOT / "docs" / "n1-sources" / "batch-207-review-reconciliation.json"
assert not reconciliation_path.exists()
ledger = load(ledger_path)
assert ledger["baseCommit"] == ledger["base"] == BASE and ledger["selectionBase"] == SELECTION
assert not ledger["runtimePublished"] and not ledger["published"]
manifest_raw = (ROOT / "manifest.json").read_bytes()
assert manifest_raw == rawgit("show", REVIEWED + ":manifest.json") == rawgit("show", INTEGRATED + ":manifest.json")
assert sha(manifest_raw) == acceptance["manifestSha256"]
manifest = json.loads(manifest_raw)
assert manifest["contentVersion"] == acceptance["contentVersion"] == "3a812523c47529f3"
runtime = git("diff", "--name-only", BASE, REVIEWED, "--", "kanji", "words", "articles", "strokes").splitlines()
assert len(runtime) == 22 and not git("diff", "--name-only", REVIEWED, INTEGRATED, "--", *runtime)
statuses = Counter(line.split("\t")[0] for line in git(
    "diff", "--name-status", BASE, REVIEWED, "--", *runtime).splitlines())
assert statuses == {"A": 16, "M": 6}
for row in acceptance["articleVerdicts"]:
    assert manifest["files"][row["article"]] == row["runtimeSha256"]
    assert sha(rawgit("show", REVIEWED + ":" + row["article"]).replace(b"\r\n", b"\n")) == row["runtimeSha256"]
destination = ROOT / "docs" / "n1-reviews" / "batch-207-closure"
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


plan_path = F / "b207-corrected-custody.json"
assert sha(plan_path.read_bytes()) == "0cb45fd782efc10e50116b833461faef3c3db097885a8c5d95200289dee4423c"
plan = load(plan_path)
assert plan["packetFiles"] == 290 and len(plan["files"]) == 926
for target, row in plan["files"].items():
    add(target, F / row["source"], row["sha256"])
artifacts["evidence/raw-input-map.json"] = encode(plan["rawInputMap"])
artifacts["evidence/excluded-payloads.json"] = encode(plan["excludedGeneratedOrPublisherPayloads"])
reports, confirmations = [], []
for facet, stages in acceptance["receipts"].items():
    for stage, chosen in stages.items():
        path = F / chosen["path"]
        record = load(path)
        receipt_name = f"reports/{facet}-{stage}-receipt.json"
        add(receipt_name, path, chosen["sha256"])
        for key in ("delivery", "additionalDelivery"):
            if key in chosen:
                add(f"reports/{facet}-{stage}-{key}.json", F / chosen[key], chosen[key + "Sha256"])
        for number, item in enumerate(record["reports"], 1):
            name = f"reports/{facet}-{stage}-report-{number}.md"
            add(name, path.parent / f"report-{number}.md", item["sha256"])
            reports.append({
                "facet": facet, "stage": stage, "snapshot": record["snapshot"],
                "responseModels": record["observedResponseModels"], "report": name,
                "sha256": item["sha256"], "receipt": receipt_name, "receiptSha256": chosen["sha256"],
            })
        if stage == "confirmation":
            confirmations.append({
                "facet": facet, "snapshot": REVIEWED,
                "actualResponseAndUsageModel": acceptance["actualResponseAndUsageModels"][facet],
                "responseRecords": acceptance["responseCounts"][facet][stage],
                "usageRecords": acceptance["usageCounts"][facet][stage],
                "receipt": "../n1-reviews/batch-207-closure/" + receipt_name,
                "receiptSha256": chosen["sha256"], "scope": acceptance["verdictScopes"][facet],
            })
for refs in acceptance["comparisonDeliverySupplements"]:
    add("reports/consistency-initial-comparison-delivery.json",
        F / refs["path"], refs["sha256"])
for name in ("b207-initial-custody.json", "b207-corrected-custody.json", "b207-review-routing-final.json"):
    add("evidence/" + name, F / name)
for pattern in ("b207*.py", "b207*.kt"):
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
assert len(delivered) == 1060 and len(remaining) == 168 and levels == {1: 1054, 2: 6}
assert set(ledger["members"]) <= {row["kanji"] for row in remaining}
previous = rawgit("show", BASE + ":docs/n1-reviews/batch-206-publication/provenance.json")
assert json.loads(previous)["sourceAccounting"] == {
    "delivered": 1060, "n1Additions": 1054, "n2Placements": 6,
    "remaining": 168, "overallN1TaskComplete": False,
}
artifacts["author/b207-baseline-accounting.json"] = encode({
    "baseCommit": BASE, "selectionBase": SELECTION, "sourceIndexSha256": sha(source_raw),
    "previousPublicationReceiptSha256": sha(previous), "sourceRows": len(index),
    "frozenAdditions": len(pending), "delivered": len(delivered), "levels": dict(levels),
    "undelivered": len(remaining),
    "remainingGrades": dict(Counter(str(row["metadata"]["grade"]) for row in remaining)),
    "remainingSourceRows": [{"sourceRow": row["sourceRow"], "kanji": row["kanji"]} for row in remaining],
    "method": "Actual accepted-base Git blobs reconciled with frozen rows and the prior immutable publication receipt. Five local candidates are not counted as delivered.",
})
post = {"merged": False, "upstream": BASE}
artifacts["author/b207-integration-evidence.json"] = encode({
    "reviewedSnapshot": REVIEWED, "learnerReviewedSnapshot": REVIEWED,
    "integratedSnapshot": INTEGRATED, "baseCommit": BASE, "selectionBase": SELECTION,
    "reviewedPaths": runtime, "postReviewIntegration": post,
    "manifestSha256": sha(manifest_raw), "contentVersion": manifest["contentVersion"],
    "reviewedBlobSha256": {name: sha(rawgit("show", REVIEWED + ":" + name)) for name in runtime},
    "hashBoundary": "Raw Git bytes and normalized manifest runtime hashes are checked separately.",
    "runtimeDelta": dict(statuses),
    "limits": "Main remains the accepted selection/base commit. Reviewed and integrated snapshots are identical. The corrected candidate has22 changed runtime paths, with16 additions and six retained modifications. All runtime hashes and the manifest stay unchanged during closure. Local archive/package verification is not public delivery.",
})
reconciliation = {
    "schemaVersion": 1, "batch": 207, "governingIssue": 60,
    "status": "Original-reviewer confirmations complete; public delivery is tracked separately.",
    "initialSnapshot": INITIAL, "reviewedSnapshot": REVIEWED, "integratedSnapshot": INTEGRATED,
    "baseCommit": BASE, "selectionBase": SELECTION,
    "articleVerdicts": acceptance["articleVerdicts"], "findings": acceptance["findings"],
    "reviewCorrections": acceptance["reviewCorrections"], "optionalDispositions": acceptance["optionalDispositions"],
    "writerDiagnostics": acceptance["writerDiagnostics"], "confirmations": confirmations,
    "execution": acceptance["execution"],
    "closureAcceptance": "../n1-reviews/batch-207-closure/acceptance.json",
    "limits": acceptance["limits"],
}
artifacts["review-reconciliation.json"] = encode(reconciliation)
lines = [
    "# B207 review closure", "",
    f"**Snapshot:** initial `{INITIAL}`; corrected learner/integrated `{REVIEWED}`; accepted selection/base `{BASE}`. No uncommitted learner edits are included.",
    "",
    "**Scope:** 尭・峻・嵩・嶺・巌, six new word articles, and retained deltas of 分・別・壁・水・岩・峰. All17 frozen reading rows have dispositions: eight selected raw rows and nine source-only rows, yielding seven native queued keys. Fourteen reciprocal pairs include the unchanged primary 岩/岩 and 峰/峰 pairs. Three blind facet reviewers received the same initial17-article sample and source access; scoped coverage was assessed separately.",
    "",
    "**Verdicts:** CLEAN within each assigned scope, not exhaustive certification. The two changed articles received confirmations from all three original reviewers;15 byte-identical articles carry their original scoped verdicts, not fresh rereads.",
    "",
    "| Article | Correctness | Consistency / quiz safety | Comprehensibility | Scoped coverage |",
    "|---|---|---|---|---|",
]
for row in acceptance["articleVerdicts"]:
    label = row["article"] + (" (retained delta)" if row["scope"].startswith("retained") else "")
    lines.append(f"| `{label}` | CLEAN | CLEAN | CLEAN | CLEAN |")
lines += ["", "| Facet | Actual response/usage model | Initial | Confirmation |",
          "|---|---|---|---|"]
for facet, counts in acceptance["responseCounts"].items():
    lines.append(f"| {facet} | {acceptance['actualResponseAndUsageModels'][facet]} | {counts['initial']} | {counts['confirmation']} |")
lines += [
    "",
    "Response and usage counts match:209 records across six serial active review segments, with one direct tool call per response and no overlapping calls or parallel wrappers. Requested, selected and exposed response/usage labels agree; no hidden provider identity is inferred. App idle observations establish handoffs, not physical exit of idle CLI processes.",
    "",
    "**Findings:**",
]
for finding in acceptance["findings"]:
    location = finding["article"] + ":" + str(finding.get("lines", finding.get("initialLines"))[0])
    lines.append(f"\n- **{finding['id']} — {finding['severity']}, {finding['facet']}, {finding['disposition']}; `{location}`:** "
                 + finding["claim"] + " " + finding["change"] + " " + finding["evidence"]
                 + " " + finding["deduplication"] + " Confidence: " + finding["confidence"])
lines += ["", "**Review corrections (original reports preserved):**"]
for row in acceptance["reviewCorrections"]:
    lines.append(f"\n- **{row['id']} — {row['disposition']}:** {row['evidence']}")
lines += ["", "**Writer diagnostics:**"]
for row in acceptance["writerDiagnostics"]:
    lines.append(f"\n- **{row['id']} — {row['disposition']}:** {row['evidence']}")
lines += [
    "",
    "The correctness view-only receipts have separate exact-text shell-delivery supplements for both stages. Failed alias commands receive no read credit. All17 shared article texts were delivered completely. "
    + acceptance["comparisonDeliveryLimit"],
    "",
    "The initial777-file custody plan is preserved additively. Corrected drafts, fresh targeted runs, source rechecks and five fresh browser captures remain distinct from initial evidence. Ten saved report artifacts represent six review segments, not ten independent reviews.",
    "",
    "**Optional:**",
]
for row in acceptance["optionalDispositions"]:
    lines.append(f"\n- **{row['source']}, {row['topic']} — {row['disposition']}:** {row['action']}")
lines += ["", "**Limits:**"]
for limit in acceptance["limits"]:
    lines.append("\n- " + limit)
lines += [
    "",
    "**Accounting:**1,060/1,228 frozen additions delivered at the accepted base =1,054 N1 additions plus six preserved N2 placements;168 name-use rows absent. These five reviewed candidates are not yet delivered at closure. Publication receipts, not this document, advance those counts.",
    "",
    "Original reports, failed attempts, scoped corrections and source bindings remain inspectable. Hash equality establishes byte custody, not comprehension. Public delivery, browser rendering, native JVM witnesses and physical-device/font acceptance are distinct.",
    "",
]
artifacts["reconciliation.md"] = "\n".join(lines).encode()
review_identity = (
    "Blind Claude correctness, GPT consistency/quiz safety and Gemini comprehensibility; "
    "verified exposed response/usage families across six serial review segments,209 matching "
    "records and all three original-reviewer confirmations. Two minor prose defects resolved. "
    "All17 shared article bodies delivered completely;15 unchanged verdicts retain initial scopes. "
    "Original lint failures,136 retained 峰/ね exposures, carried evidence and image-coverage "
    "corrections remain explicit. Bounded review, not exhaustive or device/font certification."
)
artifacts["provenance.json"] = encode({
    "schemaVersion": 1, "batch": 207, "governingIssue": 60,
    "baseCommit": BASE, "selectionBase": SELECTION, "initialSnapshot": INITIAL,
    "learnerReviewedSnapshot": REVIEWED, "reviewedSnapshot": REVIEWED, "integratedSnapshot": INTEGRATED,
    "contentVersion": manifest["contentVersion"], "runtimePublished": False,
    "reviewIdentity": review_identity, "reports": reports,
    "responseCounts": acceptance["responseCounts"], "usageCounts": acceptance["usageCounts"],
    "serialReview": acceptance["execution"],
    "reconciliation": "reconciliation.md", "reconciliationSha256": sha(artifacts["reconciliation.md"]),
    "origins": origins, "evidence": {name: sha(raw) for name, raw in artifacts.items() if name.startswith("evidence/")},
    "limits": "Byte-exact evidence custody is not another review. Private events and full proprietary publisher pages are not archived. Generated binaries are represented by checksums, code, sources and scope.",
})
artifacts["capture-inventory.json"] = encode({
    "snapshot": REVIEWED, "integratedSnapshot": INTEGRATED,
    "files": {name: {"sha256": sha(raw), "bytes": len(raw)} for name, raw in artifacts.items()},
    "limits": "Byte custody excluding this self-describing inventory, not comprehension or publication.",
})
ledger.update(
    status="review closed; publication pending", initialSnapshot=INITIAL,
    learnerReviewedSnapshot=REVIEWED, reviewedSnapshot=REVIEWED, integratedSnapshot=INTEGRATED,
    reviewClosed=ledger["members"], postReviewIntegration=post,
    review={
        "closure": "../n1-reviews/batch-207-closure/provenance.json",
        "acceptance": "Three verified independent response/usage families, serial original-reviewer confirmations, separate facet/coverage verdicts and preserved evidence limitations; see acceptance.json.",
    },
    accounting={
        "frozenPendingRecords": 1228, "publishedPendingRecordsWithCards": 1060,
        "publishedN1Additions": 1054, "n2Placements": 6, "undelivered": 168,
        "notStarted": 163, "reviewedAwaitingPublicationAtClosure": 5, "overallN1TaskComplete": False,
    },
)
ledger["draftOnlyAccounting"]["scope"] = (
    "Historical pre-publication draft inventory at the reviewed snapshot. "
    "Current delivery is determined by runtimePublished, publication and accounting.")
ledger["limits"] = acceptance["limits"]
longest = max(len(str(destination.joinpath(*name.split("/")))) for name in artifacts)
assert longest < 260 and (ROOT / "manifest.json").read_bytes() == manifest_raw
if sys.argv[1] == "--write":
    for name, payload in artifacts.items():
        path = destination.joinpath(*name.split("/"))
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(payload)
        assert path.read_bytes() == payload
    ledger_path.write_bytes(encode(ledger))
    reconciliation_path.write_bytes(encode(reconciliation))
print(json.dumps({
    "mode": sys.argv[1], "snapshot": REVIEWED, "integratedSnapshot": INTEGRATED,
    "artifacts": len(artifacts), "reports": len(reports),
    "archivedBytes": sum(map(len, artifacts.values())), "longestAbsolutePath": longest,
    "deliveredBeforePublication": len(delivered), "remainingBeforePublication": len(remaining),
    "runtimePublished": False,
}))
