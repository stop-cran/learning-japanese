"""Archive accepted B209 evidence while preserving all reviewed runtime bytes."""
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
assert sys.argv[1:] in (["--check"], ["--write"])
assert not git("status", "--porcelain")
acceptance_path, plan_path = F / "b209-acceptance.json", F / "b209-corrected-custody.json"
acceptance, plan = load(acceptance_path), load(plan_path)
INITIAL, REVIEWED, BASE = (acceptance[key] for key in ("initialSnapshot", "snapshot", "baseCommit"))
LEARNER = acceptance["learnerReviewedSnapshot"]
assert INITIAL == "b844f9b66ce9a01855f5dd07a466ca3d22f22e1e"
assert git("rev-parse", "HEAD") == REVIEWED and git("rev-parse", "origin/main") == BASE
assert acceptance["integratedSnapshot"] == REVIEWED
assert plan["acceptanceSha256"] == sha(acceptance_path.read_bytes())
assert acceptance["reviewsAccepted"] == ["correctness", "consistency", "comprehensibility"]
assert acceptance["actionableOpenFindings"] == acceptance["pendingReportClarifications"] == []
assert acceptance["codeIntegrationVerdict"] == "CLEAN" and len(acceptance["articleVerdicts"]) == 17
ledger_path = ROOT / "docs" / "n1-sources" / "batch-209-progress.json"
reconciliation_path = ROOT / "docs" / "n1-sources" / "batch-209-review-reconciliation.json"
ledger = load(ledger_path)
assert ledger["base"] == ledger["baseCommit"] == ledger["selectionBase"] == BASE
assert not ledger["runtimePublished"] and not ledger["published"] and len(ledger["members"]) == 5
assert not reconciliation_path.exists()
manifest_raw = rawgit("show", REVIEWED + ":manifest.json")
assert (ROOT / "manifest.json").read_bytes() == manifest_raw
assert sha(manifest_raw) == acceptance["manifestSha256"]
manifest = json.loads(manifest_raw)
runtime = git("diff", "--name-only", BASE, REVIEWED, "--", "kanji", "words", "articles", "strokes").splitlines()
statuses = Counter(line.split("\t")[0] for line in
                   git("diff", "--name-status", BASE, REVIEWED, "--", *runtime).splitlines())
assert len(runtime) == 22 and statuses == {"A": 15, "M": 7}
for row in acceptance["articleVerdicts"]:
    assert manifest["files"][row["article"]] == row["runtimeSha256"]
    assert sha(rawgit("show", REVIEWED + ":" + row["article"]).replace(b"\r\n", b"\n")) == row["runtimeSha256"]
    assert rawgit("show", REVIEWED + ":" + row["article"]) == rawgit("show", LEARNER + ":" + row["article"])
destination = ROOT / "docs" / "n1-reviews" / "batch-209-closure"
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


assert plan["packetFiles"] == 345 and len(plan["files"]) >= 891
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
        if "delivery" in chosen:
            add(f"reports/{facet}-{stage}-delivery.json", F / chosen["delivery"],
                chosen["deliverySha256"])
        for number, item in enumerate(record["reports"], 1):
            name = f"reports/{facet}-{stage}-report-{number}.md"
            add(name, path.parent / f"report-{number}.md", item["sha256"])
            reports.append({
                "facet": facet, "stage": stage, "snapshot": record["snapshot"], "report": name,
                "responseModels": record["observedResponseModels"], "sha256": item["sha256"],
                "receipt": receipt_name, "receiptSha256": chosen["sha256"],
            })
        learner_confirmation = stage == acceptance["learnerConfirmationStages"][facet]
        code_confirmation = facet == "consistency" and stage == "confirmation-final"
        if learner_confirmation or code_confirmation:
            confirmations.append({
                "facet": facet, "snapshot": record["snapshot"],
                "kind": "learner" if learner_confirmation else "code-only",
                "actualResponseAndUsageModel": acceptance["actualResponseAndUsageModels"][facet],
                "responseRecords": acceptance["responseCounts"][facet][stage],
                "usageRecords": acceptance["usageCounts"][facet][stage],
                "receipt": "../n1-reviews/batch-209-closure/" + receipt_name,
                "receiptSha256": chosen["sha256"],
                "scope": (acceptance["verdictScopes"][facet] if learner_confirmation
                          else acceptance["codeConfirmationScope"]),
            })
assert len(confirmations) == 4 and sum(row["kind"] == "learner" for row in confirmations) == 3
for name in ("b209-initial-custody.json", "b209-corrected-custody.json", "b209-review-routing-final.json"):
    add("evidence/" + name, F / name)
for pattern in ("b209*.py", "b209*.kt"):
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
assert len(delivered) == 1071 and len(remaining) == 157 and levels == {1: 1065, 2: 6}
assert set(ledger["members"]) <= {row["kanji"] for row in remaining}
previous = rawgit("show", BASE + ":docs/n1-reviews/batch-208-publication/provenance.json")
assert json.loads(previous)["sourceAccounting"] == {
    "delivered": 1071, "n1Additions": 1065, "n2Placements": 6, "remaining": 157,
    "overallN1TaskComplete": False,
}
artifacts["author/b209-baseline-accounting.json"] = encode({
    "baseCommit": BASE, "selectionBase": BASE, "sourceIndexSha256": sha(source_raw),
    "previousPublicationReceiptSha256": sha(previous), "sourceRows": len(index),
    "frozenAdditions": len(pending), "delivered": len(delivered), "levels": dict(levels),
    "undelivered": len(remaining), "remainingGrades": dict(Counter(str(row["metadata"]["grade"]) for row in remaining)),
    "remainingSourceRows": [{"sourceRow": row["sourceRow"], "kanji": row["kanji"]} for row in remaining],
    "method": "Accepted-base Git blobs, frozen source membership and the prior publication receipt; five candidates are not yet counted as delivered.",
})
post = {"merged": False, "upstream": BASE}
artifacts["author/b209-integration-evidence.json"] = encode({
    "reviewedSnapshot": REVIEWED, "learnerReviewedSnapshot": LEARNER,
    "integratedSnapshot": REVIEWED, "baseCommit": BASE, "selectionBase": BASE,
    "reviewedPaths": runtime, "postReviewIntegration": post, "contentVersion": manifest["contentVersion"],
    "manifestSha256": sha(manifest_raw), "runtimeDelta": dict(statuses),
    "reviewedBlobSha256": {name: sha(rawgit("show", REVIEWED + ":" + name)) for name in runtime},
    "hashBoundary": "Raw Git bytes and normalized runtime hashes are checked separately.",
    "limits": "Learner confirmations identify the prior learner snapshot; its17 article blobs and manifest are identical at the later code-reviewed/integrated snapshot. There are22 changed runtime paths against base. Closure preserves those bytes. Local proofs are not public delivery.",
})
reconciliation = {
    "schemaVersion": 1, "batch": 209, "governingIssue": 60,
    "status": "Original-reviewer confirmations complete; public delivery remains separate.",
    "initialSnapshot": INITIAL, "learnerReviewedSnapshot": LEARNER,
    "reviewedSnapshot": REVIEWED, "integratedSnapshot": REVIEWED,
    "baseCommit": BASE, "selectionBase": BASE, "articleVerdicts": acceptance["articleVerdicts"],
    "findings": acceptance["findings"], "reviewCorrections": acceptance["reviewCorrections"],
    "optionalDispositions": acceptance["optionalDispositions"], "writerDiagnostics": acceptance["writerDiagnostics"],
    "codeIntegrationVerdict": acceptance["codeIntegrationVerdict"],
    "confirmations": confirmations, "execution": acceptance["execution"],
    "closureAcceptance": "../n1-reviews/batch-209-closure/acceptance.json", "limits": acceptance["limits"],
}
artifacts["review-reconciliation.json"] = encode(reconciliation)
lines = [
    "# B209 review closure", "",
    f"**Snapshot:** initial `{INITIAL}`; learner confirmations `{LEARNER}`; final code-reviewed `{REVIEWED}`; accepted base `{BASE}`. No uncommitted learner edits.", "",
    "**Scope:** 恕・惇・惟・惣・慧, five new word articles and seven retained article deltas:17 article scopes. Seventeen frozen reading dispositions comprise five selected keys and12 source-only rows;11 reciprocal support pairs remain. All three initial facets and learner confirmations had the same complete shared sample. The final C2 follow-up is code-only; learner verdicts carry by exact byte equality, not another article reread.", "",
    "**Verdicts:** bounded assigned-facet results, not exhaustive certification. Eight article bodies changed; nine byte-identical bodies carry the stated prior evidence and confirmation interactions.", "",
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
segments = len(acceptance["execution"]["reviewIntervals"])
responses = sum(sum(counts.values()) for counts in acceptance["responseCounts"].values())
usages = sum(sum(counts.values()) for counts in acceptance["usageCounts"].values())
lines += ["", f"{segments} serial review segments contain{responses} response and{usages} usage records. One direct call per response, no overlapping calls or review intervals; App idle handoffs are not physical process-exit claims.", "",
          f"**Code/integration:** {acceptance['codeIntegrationVerdict']} for the bounded raw-alternative audit change and shared existing list-declaration validation.", "",
          "**Findings:**"]
for row in acceptance["findings"]:
    lines.append(f"\n- **{row['id']} — {row['severity']}; {row['facet']}; {row['disposition']}; `{row['article']}:{row['initialLines'][0]}`:** "
                 + row["claim"] + " Remedy: " + row["change"] + " Evidence: " + row["evidence"] + " Confidence: " + row["confidence"] + ".")
for title, key in (("Review corrections; original reports preserved", "reviewCorrections"),
                   ("Writer diagnostics", "writerDiagnostics")):
    lines += ["", f"**{title}:**"]
    lines.extend(f"\n- **{row['id']} — {row['disposition']}:** {row['evidence']}" for row in acceptance[key])
lines += ["", "**Optional:**"]
lines.extend(f"\n- **{row['source']}; {row['topic']} — {row['disposition']}:** {row['action']}"
             for row in acceptance["optionalDispositions"])
lines += ["", "**Limits:**"]
lines.extend("\n- " + value for value in acceptance["limits"])
lines += ["", "**Accounting:**1,071/1,228 additions delivered at the accepted base =1,065 N1 +six preserved N2;157 name-use rows absent. Five reviewed candidates are not yet delivered. Only verified publication advances those counts.", "",
          "All891 initial custody artifacts remain intact alongside corrected evidence and original reports. Independent review, byte custody, local native witnesses, public delivery and device acceptance are distinct.", ""]
artifacts["reconciliation.md"] = "\n".join(lines).encode()
review_identity = acceptance["reviewIdentity"]
artifacts["provenance.json"] = encode({
    "schemaVersion": 1, "batch": 209, "governingIssue": 60, "baseCommit": BASE, "selectionBase": BASE,
    "initialSnapshot": INITIAL, "learnerReviewedSnapshot": LEARNER, "reviewedSnapshot": REVIEWED,
    "integratedSnapshot": REVIEWED, "contentVersion": manifest["contentVersion"], "runtimePublished": False,
    "reviewIdentity": review_identity, "reports": reports, "responseCounts": acceptance["responseCounts"],
    "usageCounts": acceptance["usageCounts"], "serialReview": acceptance["execution"],
    "reconciliation": "reconciliation.md", "reconciliationSha256": sha(artifacts["reconciliation.md"]),
    "origins": origins, "evidence": {name: sha(raw) for name, raw in artifacts.items() if name.startswith("evidence/")},
    "limits": "Byte custody is not another review. Private events, hidden reasoning and full proprietary pages are excluded; generated payloads have hashes/source bindings.",
})
artifacts["capture-inventory.json"] = encode({
    "snapshot": REVIEWED, "integratedSnapshot": REVIEWED,
    "files": {name: {"sha256": sha(raw), "bytes": len(raw)} for name, raw in artifacts.items()},
    "limits": "Byte custody, excluding this self-describing inventory; not comprehension or publication.",
})
ledger.update(
    status="review closed; publication pending", initialSnapshot=INITIAL, learnerReviewedSnapshot=LEARNER,
    reviewedSnapshot=REVIEWED, integratedSnapshot=REVIEWED, reviewClosed=ledger["members"], postReviewIntegration=post,
    review={"closure": "../n1-reviews/batch-209-closure/provenance.json",
            "acceptance": "Three verified independent families, serial original-reviewer confirmations and separate facet/coverage verdicts; see acceptance.json."},
    accounting={"frozenPendingRecords": 1228, "publishedPendingRecordsWithCards": 1071,
                "publishedN1Additions": 1065, "n2Placements": 6, "undelivered": 157,
                "notStarted": 152, "reviewedAwaitingPublicationAtClosure": 5, "overallN1TaskComplete": False},
)
ledger["draftOnlyAccounting"]["scope"] = "Historical draft inventory. Current delivery is determined by runtimePublished, publication and accounting."
ledger["reviewCorrection"]["status"] = "Original-reviewer confirmations complete; publication remains separate."
ledger["reviewCorrection"]["reconciliation"] = "batch-209-review-reconciliation.json"
ledger["reviewCorrection"]["initialAuthorRulings"] = "The preserved author dispositions are historical; the final finding statuses and evidence are in the linked reconciliation."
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
print(json.dumps({"mode": sys.argv[1], "snapshot": REVIEWED, "artifacts": len(artifacts),
                  "reports": len(reports), "archivedBytes": sum(map(len, artifacts.values())),
                  "longestAbsolutePath": longest, "deliveredBeforePublication": len(delivered),
                  "remainingBeforePublication": len(remaining), "runtimePublished": False}))
