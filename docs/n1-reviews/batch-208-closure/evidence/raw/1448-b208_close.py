"""Archive accepted B208 evidence without changing reviewed runtime bytes."""
from pathlib import Path
from collections import Counter
import hashlib
import io
import json
import re
import subprocess
import sys
import tarfile

F, ROOT = Path(__file__).parent, Path.cwd()
INITIAL = "fa197b9370bb546a22e550997e9005304c63e038"
REVIEWED = "905d3f665706fcb7c2172ce1d04af9e6022f32f0"
BASE = "b92566a40be1f223926e4826bd22bdc2ac0b3c2a"
sha = lambda raw: hashlib.sha256(raw).hexdigest()
encode = lambda value: (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode()
load = lambda path: json.loads(path.read_bytes())
rawgit = lambda *args: subprocess.check_output(
    ["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false",
     "-c", "core.autocrlf=false", *args], cwd=ROOT)
git = lambda *args: rawgit(*args).decode("utf-8").strip()
assert sys.argv[1:] in (["--check"], ["--write"])
assert not git("status", "--porcelain")
assert git("rev-parse", "HEAD") == REVIEWED and git("rev-parse", "origin/main") == BASE
acceptance_path, plan_path = F / "b208-acceptance.json", F / "b208-corrected-custody.json"
acceptance, plan = load(acceptance_path), load(plan_path)
assert plan["acceptanceSha256"] == sha(acceptance_path.read_bytes())
assert acceptance["snapshot"] == acceptance["integratedSnapshot"] == REVIEWED
assert acceptance["reviewsAccepted"] == ["correctness", "consistency", "comprehensibility"]
assert acceptance["actionableOpenFindings"] == acceptance["pendingReportClarifications"] == []
assert len(acceptance["articleVerdicts"]) == 21 and len(acceptance["execution"]["reviewIntervals"]) == 8
ledger_path = ROOT / "docs" / "n1-sources" / "batch-208-progress.json"
reconciliation_path = ROOT / "docs" / "n1-sources" / "batch-208-review-reconciliation.json"
ledger = load(ledger_path)
assert ledger["baseCommit"] == ledger["base"] == ledger["selectionBase"] == BASE
assert not ledger["runtimePublished"] and not ledger["published"] and len(ledger["members"]) == 6
assert not reconciliation_path.exists()
manifest_raw = rawgit("show", REVIEWED + ":manifest.json")
assert (ROOT / "manifest.json").read_bytes() == manifest_raw
assert sha(manifest_raw) == acceptance["manifestSha256"]
manifest = json.loads(manifest_raw)
runtime = git("diff", "--name-only", BASE, REVIEWED, "--", "kanji", "words", "articles", "strokes").splitlines()
statuses = Counter(line.split("\t")[0] for line in git("diff", "--name-status", BASE, REVIEWED, "--", *runtime).splitlines())
assert len(runtime) == 27 and statuses == {"A": 18, "M": 9}
for row in acceptance["articleVerdicts"]:
    assert manifest["files"][row["article"]] == row["runtimeSha256"]
    assert sha(rawgit("show", REVIEWED + ":" + row["article"]).replace(b"\r\n", b"\n")) == row["runtimeSha256"]
destination = ROOT / "docs" / "n1-reviews" / "batch-208-closure"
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


assert plan["packetFiles"] == 306 and len(plan["files"]) >= 1258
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
            add(f"reports/{facet}-{stage}-delivery.json", F / chosen["delivery"], chosen["deliverySha256"])
        for number, item in enumerate(record["reports"], 1):
            name = f"reports/{facet}-{stage}-report-{number}.md"
            add(name, path.parent / f"report-{number}.md", item["sha256"])
            reports.append({
                "facet": facet, "stage": stage, "snapshot": record["snapshot"], "report": name,
                "responseModels": record["observedResponseModels"], "sha256": item["sha256"],
                "receipt": receipt_name, "receiptSha256": chosen["sha256"],
            })
        if stage == "confirmation-final":
            confirmations.append({
                "facet": facet, "snapshot": REVIEWED,
                "actualResponseAndUsageModel": acceptance["actualResponseAndUsageModels"][facet],
                "responseRecords": acceptance["responseCounts"][facet][stage],
                "usageRecords": acceptance["usageCounts"][facet][stage],
                "receipt": "../n1-reviews/batch-208-closure/" + receipt_name,
                "receiptSha256": chosen["sha256"], "scope": acceptance["verdictScopes"][facet],
            })
assert len(confirmations) == 3
add("reports/consistency-adjudication-read-audit.json", F / "b208-c2-adjudication-read-audit.json")
for name in ("b208-initial-custody.json", "b208-corrected-custody.json", "b208-review-routing-final.json"):
    add("evidence/" + name, F / name)
for pattern in ("b208*.py", "b208*.kt"):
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
assert len(delivered) == 1065 and len(remaining) == 163 and levels == {1: 1059, 2: 6}
assert set(ledger["members"]) <= {row["kanji"] for row in remaining}
previous = rawgit("show", BASE + ":docs/n1-reviews/batch-207-publication/provenance.json")
assert json.loads(previous)["sourceAccounting"] == {
    "delivered": 1065, "n1Additions": 1059, "n2Placements": 6, "remaining": 163,
    "overallN1TaskComplete": False,
}
artifacts["author/b208-baseline-accounting.json"] = encode({
    "baseCommit": BASE, "selectionBase": BASE, "sourceIndexSha256": sha(source_raw),
    "previousPublicationReceiptSha256": sha(previous), "sourceRows": len(index),
    "frozenAdditions": len(pending), "delivered": len(delivered), "levels": dict(levels),
    "undelivered": len(remaining), "remainingGrades": dict(Counter(str(r["metadata"]["grade"]) for r in remaining)),
    "remainingSourceRows": [{"sourceRow": row["sourceRow"], "kanji": row["kanji"]} for row in remaining],
    "method": "Accepted-base Git blobs, frozen source membership and the prior immutable publication receipt; six candidates are not yet counted as delivered.",
})
post = {"merged": False, "upstream": BASE}
artifacts["author/b208-integration-evidence.json"] = encode({
    "reviewedSnapshot": REVIEWED, "learnerReviewedSnapshot": REVIEWED,
    "integratedSnapshot": REVIEWED, "baseCommit": BASE, "selectionBase": BASE,
    "reviewedPaths": runtime, "postReviewIntegration": post, "contentVersion": manifest["contentVersion"],
    "manifestSha256": sha(manifest_raw), "runtimeDelta": dict(statuses),
    "reviewedBlobSha256": {name: sha(rawgit("show", REVIEWED + ":" + name)) for name in runtime},
    "hashBoundary": "Raw Git bytes and normalized runtime hashes are checked separately.",
    "limits": "Same reviewed/integrated snapshot;27 changed runtime paths. Main is still the accepted base. Closure preserves the manifest and runtime bytes; local proofs are not public delivery.",
})
reconciliation = {
    "schemaVersion": 1, "batch": 208, "governingIssue": 60,
    "status": "Original-reviewer confirmations complete; public delivery remains separate.",
    "initialSnapshot": INITIAL, "reviewedSnapshot": REVIEWED, "integratedSnapshot": REVIEWED,
    "baseCommit": BASE, "selectionBase": BASE, "articleVerdicts": acceptance["articleVerdicts"],
    "findings": acceptance["findings"], "reviewCorrections": acceptance["reviewCorrections"],
    "optionalDispositions": acceptance["optionalDispositions"], "writerDiagnostics": acceptance["writerDiagnostics"],
    "confirmations": confirmations, "execution": acceptance["execution"],
    "closureAcceptance": "../n1-reviews/batch-208-closure/acceptance.json", "limits": acceptance["limits"],
}
artifacts["review-reconciliation.json"] = encode(reconciliation)
lines = [
    "# B208 review closure", "",
    f"**Snapshot:** initial `{INITIAL}`; final reviewed `{REVIEWED}`; accepted base `{BASE}`. No uncommitted learner edits.",
    "",
    "**Scope:** 巴・巽・庄・弘・彦・彬, six new word articles, eight retained kanji deltas and the retained 俊足 explanation:21 article scopes. Eighteen frozen reading dispositions comprise six selected keys and12 source-only rows;13 reciprocal support pairs remain. Three blind initial facets shared the19-article sample/source access; the two added retained scopes were confirmed explicitly.",
    "",
    "**Verdicts:** CLEAN within each assigned facet and retained-passage scope, not exhaustive certification. Eight bodies carry initial verdicts; thirteen changed bodies receive the stated correction-stage confirmations.",
    "",
    "| Article | Correctness | Consistency / quiz safety | Comprehensibility | Scoped coverage |",
    "|---|---|---|---|---|",
]
for row in acceptance["articleVerdicts"]:
    label = row["article"] + (" (retained delta)" if row["scope"].startswith("retained") else "")
    lines.append(f"| `{label}` | CLEAN | CLEAN | CLEAN | CLEAN |")
lines += ["", "| Facet | Actual response/usage model | Stage | Responses | Usage records |", "|---|---|---|---|---|"]
for facet, counts in acceptance["responseCounts"].items():
    for stage, count in counts.items():
        lines.append(f"| {facet} | {acceptance['actualResponseAndUsageModels'][facet]} | {stage} | {count} | {acceptance['usageCounts'][facet][stage]} |")
response_total = sum(sum(counts.values()) for counts in acceptance["responseCounts"].values())
usage_total = sum(sum(counts.values()) for counts in acceptance["usageCounts"].values())
lines += [
    "",
    f"Eight serial review segments contain{response_total} response and{usage_total} usage records. The initial GPT segment has56/54; the counts are not forced equal. One call per response, no overlapping calls or review intervals; App idle handoffs are not physical process-exit claims.",
    "",
    "**Findings:**",
]
for row in acceptance["findings"]:
    lines.append(f"\n- **{row['id']} — {row['severity']}; {row['facet']}; {row['disposition']}; `{row['article']}:{row['initialLines'][0]}`:** "
                 + row["claim"] + " Remedy: " + row["change"] + " Evidence: " + row["evidence"] + " Confidence: " + row["confidence"] + ".")
for title, key in (("Review corrections; original reports preserved", "reviewCorrections"),
                   ("Writer diagnostics", "writerDiagnostics")):
    lines += ["", f"**{title}:**"]
    for row in acceptance[key]:
        lines.append(f"\n- **{row['id']} — {row['disposition']}:** {row['evidence']}")
lines += ["", "**Optional:**"]
for row in acceptance["optionalDispositions"]:
    lines.append(f"\n- **{row['source']}; {row['topic']} — {row['disposition']}:** {row['action']}")
lines += ["", "**Limits:**"]
lines.extend("\n- " + value for value in acceptance["limits"])
lines += [
    "",
    "**Accounting:**1,065/1,228 additions delivered at the accepted base =1,059 N1 +six preserved N2;163 name-use rows absent. Six reviewed candidates are not yet delivered. Only verified publication advances these counts.",
    "",
    "The1258-file initial custody remains intact alongside both corrections and the original conflicting glyph reports. Independent observations, byte custody, local native witnesses, public delivery and device acceptance are distinct.",
    "",
]
artifacts["reconciliation.md"] = "\n".join(lines).encode()
review_identity = (
    "Blind Claude correctness, GPT consistency/quiz safety and Gemini comprehensibility; "
    "three verified exposed response/usage families across eight serial stages and original-reviewer confirmations. "
    "Ten initial supported defect themes and an introduced glyph regression are resolved; "
    "the original contrary glyph finding is withdrawn on primary/actual-font evidence. "
    "Twenty-one bounded article scopes, eight carried unchanged bodies; source/read/image limitations and nonzero legacy lint remain explicit. "
    "No exhaustive or device/font certification."
)
artifacts["provenance.json"] = encode({
    "schemaVersion": 1, "batch": 208, "governingIssue": 60, "baseCommit": BASE, "selectionBase": BASE,
    "initialSnapshot": INITIAL, "learnerReviewedSnapshot": REVIEWED, "reviewedSnapshot": REVIEWED,
    "integratedSnapshot": REVIEWED, "contentVersion": manifest["contentVersion"], "runtimePublished": False,
    "reviewIdentity": review_identity, "reports": reports, "responseCounts": acceptance["responseCounts"],
    "usageCounts": acceptance["usageCounts"], "serialReview": acceptance["execution"],
    "reconciliation": "reconciliation.md", "reconciliationSha256": sha(artifacts["reconciliation.md"]),
    "origins": origins, "evidence": {name: sha(raw) for name, raw in artifacts.items() if name.startswith("evidence/")},
    "limits": "Byte custody is not another review. Private events, hidden reasoning and full proprietary pages are excluded; generated payloads are represented by hashes/source bindings.",
})
artifacts["capture-inventory.json"] = encode({
    "snapshot": REVIEWED, "integratedSnapshot": REVIEWED,
    "files": {name: {"sha256": sha(raw), "bytes": len(raw)} for name, raw in artifacts.items()},
    "limits": "Byte custody, excluding this self-describing inventory; not comprehension or publication.",
})
ledger.update(
    status="review closed; publication pending", initialSnapshot=INITIAL, learnerReviewedSnapshot=REVIEWED,
    reviewedSnapshot=REVIEWED, integratedSnapshot=REVIEWED, reviewClosed=ledger["members"], postReviewIntegration=post,
    review={"closure": "../n1-reviews/batch-208-closure/provenance.json",
            "acceptance": "Three verified independent families, serial original-reviewer confirmations and separate facet/coverage verdicts; see acceptance.json."},
    accounting={"frozenPendingRecords": 1228, "publishedPendingRecordsWithCards": 1065,
                "publishedN1Additions": 1059, "n2Placements": 6, "undelivered": 163,
                "notStarted": 157, "reviewedAwaitingPublicationAtClosure": 6, "overallN1TaskComplete": False},
)
ledger["draftOnlyAccounting"]["scope"] = "Historical draft inventory. Current delivery is determined by runtimePublished, publication and accounting."
ledger["sources"]["reviewCorrection"]["state"] = "Historical first correction; confirmed changes are retained, while its mistaken closed-loop glyph edit is superseded by glyphCorrection and the final reconciliation."
glyph = ledger["sources"]["glyphCorrection"]
glyph["state"] = "Original-reviewer confirmations complete at905d3f665706; public delivery remains separate."
glyph["confirmationFinding"]["disposition"] = "resolved"
glyph["initialFindingReassessment"]["reviewerReconciliation"] = "Original C3 explicitly WITHDRAWN at the final snapshot after inspecting the official glyph and same-font images. Its original report is unchanged."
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
