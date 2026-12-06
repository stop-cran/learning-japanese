"""Archive B206 acceptance while preserving the reviewed learner bytes."""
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
BASE = "12d2748770667f2a39a975d090d441b1b11e4733"
SELECTION = "20e595c19eafc868c33585278e17019ec2756234"
INITIAL = "27f0c05ca057d1db4e4dd7b48db6dc40bda6da3e"
REVIEWED = "b53d172f397de43874395f39146358922d5bb5d0"
INTEGRATED = "426eef6f49fae0aafc96bca9f917b791cf03119d"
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
acceptance_path = F / "b206-acceptance.json"
assert sha(acceptance_path.read_bytes()) == "6f028c3c722256c3f9734bde194aea3ccd5549208691c438b6b98ae3872903fc"
acceptance = load(acceptance_path)
assert acceptance["snapshot"] == REVIEWED and acceptance["integratedSnapshot"] == INTEGRATED
assert acceptance["actionableOpenFindings"] == acceptance["pendingReportClarifications"] == []
assert acceptance["reviewsAccepted"] == ["correctness", "consistency", "comprehensibility"]
assert len(acceptance["articleVerdicts"]) == 12
ledger_path = ROOT / "docs" / "n1-sources" / "batch-206-progress.json"
reconciliation_path = ROOT / "docs" / "n1-sources" / "batch-206-review-reconciliation.json"
assert not reconciliation_path.exists()
ledger = load(ledger_path)
assert ledger["baseCommit"] == ledger["base"] == BASE and ledger["selectionBase"] == SELECTION
assert not ledger["runtimePublished"] and not ledger["published"]
manifest_raw = (ROOT / "manifest.json").read_bytes()
assert manifest_raw == rawgit("show", REVIEWED + ":manifest.json") == rawgit("show", INTEGRATED + ":manifest.json")
assert sha(manifest_raw) == acceptance["manifestSha256"]
manifest = json.loads(manifest_raw)
assert manifest["contentVersion"] == acceptance["contentVersion"] == "6a780488f52bc7e8"
runtime = git("diff", "--name-only", BASE, REVIEWED, "--", "kanji", "words", "articles", "strokes").splitlines()
assert len(runtime) == 17 and not git("diff", "--name-only", REVIEWED, INTEGRATED, "--", *runtime)
statuses = Counter(line.split("\t")[0] for line in git(
    "diff", "--name-status", BASE, REVIEWED, "--", *runtime).splitlines())
assert statuses == {"A": 14, "M": 3}
for row in acceptance["articleVerdicts"]:
    assert manifest["files"][row["article"]] == row["runtimeSha256"]
    assert sha(rawgit("show", REVIEWED + ":" + row["article"]).replace(b"\r\n", b"\n")) == row["runtimeSha256"]
destination = ROOT / "docs" / "n1-reviews" / "batch-206-closure"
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


plan_path = F / "b206-corrected-custody.json"
assert sha(plan_path.read_bytes()) == "b1b9726b74360ed59088050795688966abb8642a8f45c5b39890b44172038bd5"
plan = load(plan_path)
assert plan["packetFiles"] == 295 and len(plan["files"]) == 581
for target, row in plan["files"].items():
    add(target, F / row["source"], row["sha256"])
artifacts["evidence/raw-input-map.json"] = encode(plan["rawInputMap"])
artifacts["evidence/excluded-generated-binaries.json"] = encode(plan["excludedGeneratedBinaries"])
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
            add(name, path.parent / f"{facet}-report-{number}.md", item["sha256"])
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
                "receipt": "../n1-reviews/batch-206-closure/" + receipt_name,
                "receiptSha256": chosen["sha256"], "scope": acceptance["verdictScopes"][facet],
            })
for name in ("b206-author-custody.json", "b206-corrected-custody.json", "b206-review-routing-final.json"):
    add("evidence/" + name, F / name)
for pattern in ("b206*.py", "b206*.kt"):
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
assert len(delivered) == 1055 and len(remaining) == 173 and levels == {1: 1049, 2: 6}
assert set(ledger["members"]) <= {row["kanji"] for row in remaining}
previous = rawgit("show", BASE + ":docs/n1-reviews/batch-205-publication/provenance.json")
assert json.loads(previous)["sourceAccounting"] == {
    "delivered": 1055, "n1Additions": 1049, "n2Placements": 6,
    "remaining": 173, "overallN1TaskComplete": False,
}
artifacts["author/b206-baseline-accounting.json"] = encode({
    "baseCommit": BASE, "selectionBase": SELECTION, "sourceIndexSha256": sha(source_raw),
    "previousPublicationReceiptSha256": sha(previous), "sourceRows": len(index),
    "frozenAdditions": len(pending), "delivered": len(delivered), "levels": dict(levels),
    "undelivered": len(remaining),
    "remainingGrades": dict(Counter(str(row["metadata"]["grade"]) for row in remaining)),
    "remainingSourceRows": [{"sourceRow": row["sourceRow"], "kanji": row["kanji"]} for row in remaining],
    "method": "Actual accepted-base Git blobs reconciled with frozen rows and the prior immutable publication receipt. Five local candidates are not counted as delivered.",
})
post = {"merged": False, "upstream": BASE}
artifacts["author/b206-integration-evidence.json"] = encode({
    "reviewedSnapshot": REVIEWED, "learnerReviewedSnapshot": REVIEWED,
    "integratedSnapshot": INTEGRATED, "baseCommit": BASE, "selectionBase": SELECTION,
    "reviewedPaths": runtime, "postReviewIntegration": post,
    "manifestSha256": sha(manifest_raw), "contentVersion": manifest["contentVersion"],
    "reviewedBlobSha256": {name: sha(rawgit("show", REVIEWED + ":" + name)) for name in runtime},
    "hashBoundary": "Raw Git bytes and normalized manifest runtime hashes are checked separately.",
    "runtimeDelta": dict(statuses),
    "limits": "Main remains the accepted base. The signed successor only fixes the ledger's retained Spring exact-edit record; all17 runtime paths and manifest equal the learner-reviewed snapshot. Selection remains the earlier actual selection base. Local archive/package verification is not public delivery.",
})
reconciliation = {
    "schemaVersion": 1, "batch": 206, "governingIssue": 60,
    "status": "Original-reviewer confirmations complete; public delivery is tracked separately.",
    "initialSnapshot": INITIAL, "reviewedSnapshot": REVIEWED, "integratedSnapshot": INTEGRATED,
    "baseCommit": BASE, "selectionBase": SELECTION,
    "articleVerdicts": acceptance["articleVerdicts"], "findings": acceptance["findings"],
    "reviewCorrections": acceptance["reviewCorrections"], "optionalDispositions": acceptance["optionalDispositions"],
    "writerDiagnostics": acceptance["writerDiagnostics"], "confirmations": confirmations,
    "execution": acceptance["execution"],
    "closureAcceptance": "../n1-reviews/batch-206-closure/acceptance.json",
    "limits": acceptance["limits"],
}
artifacts["review-reconciliation.json"] = encode(reconciliation)
lines = [
    "# B206 review closure", "",
    f"**Snapshot:** initial `{INITIAL}`; corrected learner `{REVIEWED}`; docs-only successor `{INTEGRATED}`. Accepted base `{BASE}`; selection base `{SELECTION}`.",
    "",
    "**Scope:** 奎・嬉・孟・宏・宥, four new word articles, retained deltas of 春・壮・うれしい;14 frozen reading dispositions, five selected keys and seven reciprocal pairs. Correctness, consistency/quiz safety and comprehensibility were assigned separately to three blind reviewers of the same initial12-article sample; each also assessed scoped coverage.",
    "",
    "**Verdicts:** CLEAN within the assigned scopes, not exhaustive certification. Three changed articles received bounded confirmations; the other nine carry initial verdicts under exact unchanged bytes. 宏壮's unchanged body carries its original visual review.",
    "",
    "| Article | Correctness | Consistency / quiz safety | Comprehensibility | Scoped coverage |",
    "|---|---|---|---|---|",
]
for row in acceptance["articleVerdicts"]:
    label = row["article"] + (" (delta)" if row["scope"].startswith("retained") else "")
    lines.append(f"| `{label}` | CLEAN | CLEAN | CLEAN | CLEAN |")
lines += ["", "| Facet | Actual response/usage model | Initial | Source addendum | Qualification addendum | Fix confirmation |",
          "|---|---|---|---|---|---|"]
for facet, counts in acceptance["responseCounts"].items():
    values = " | ".join(str(counts.get(stage, "-")) for stage in (
        "initial", "source-addendum", "qualification-addendum", "confirmation"))
    lines.append(f"| {facet} | {acceptance['actualResponseAndUsageModels'][facet]} | {values} |")
lines += ["", "Response and usage counts match. Eight observed review segments are serial, with one direct tool call per response and no overlapping calls or parallel wrappers. Launch and exposed response/usage labels agree; no hidden backend identity is inferred.",
          "", "**Findings:**"]
for finding in acceptance["findings"]:
    lines.append(f"\n- **{finding['id']} — {finding['severity']}, {finding['facet']}, {finding['disposition']}:** "
                 + finding["claim"] + " " + finding["change"] + " " + finding["evidence"]
                 + (" " + finding["deduplication"] if "deduplication" in finding else ""))
lines += ["", "**Review corrections (original reports preserved):**"]
for row in acceptance["reviewCorrections"]:
    lines.append(f"\n- **{row['id']} — {row['disposition']}:** {row['evidence']}")
lines += ["", "**Writer diagnostics:**"]
for row in acceptance["writerDiagnostics"]:
    lines.append(f"\n- **{row['id']} — {row['disposition']}:** {row['evidence']}")
lines += ["", "The initial correctness receipt is view-only and misses the snapshot's14 lines. Its preserved supplement and an independent exact-string comparison confirm the complete snapshot in the successful shell result. This is not a fabricated fresh view. The failed reverse binder created no directory because its assertion precedes OUT.mkdir; code and diagnostic evidence are retained.",
          "", "**Optional:**"]
for row in acceptance["optionalDispositions"]:
    lines.append(f"\n- **{row['source']}, {row['topic']} — {row['disposition']}:** {row['action']}")
lines += ["", "**Limits:**"]
for limit in acceptance["limits"]:
    lines.append("\n- " + limit)
lines += ["", "**Accounting:**1,055/1,228 frozen additions delivered at the accepted base;173 absent. These five reviewed local candidates remain unpublished at closure. Publication receipts, not this document, advance those counts.",
          "", "The named reports, delivery/model receipts, raw-input map, source bindings, failed attempts and bounded acceptance remain independently inspectable. Hash equality establishes custody, not comprehension.", ""]
artifacts["reconciliation.md"] = "\n".join(lines).encode()
review_identity = (
    "Blind Claude correctness, GPT consistency/quiz safety and Gemini comprehensibility; exposed response/usage families verified across eight serial review segments and original-reviewer confirmations. "
    "C1's corrected coverage/source claims and narrower diff-only confirmation remain explicit. Initial12 PNG results (five unchanged encoded lengths, seven differing) and six fresh confirmation images are separately recorded. Bounded verdicts, not exhaustive or device certification."
)
artifacts["provenance.json"] = encode({
    "schemaVersion": 1, "batch": 206, "governingIssue": 60,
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
        "closure": "../n1-reviews/batch-206-closure/provenance.json",
        "acceptance": "Three verified independent response/usage families, serial original-reviewer confirmations, separate facet/coverage verdicts and preserved evidence limitations; see acceptance.json.",
    },
    accounting={
        "frozenPendingRecords": 1228, "publishedPendingRecordsWithCards": 1055,
        "publishedN1Additions": 1049, "n2Placements": 6, "undelivered": 173,
        "notStarted": 168, "reviewedAwaitingPublicationAtClosure": 5, "overallN1TaskComplete": False,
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
