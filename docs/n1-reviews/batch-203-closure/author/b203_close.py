"""Archive B203's accepted review/evidence without changing reviewed runtime bytes."""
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
BASE = "32498175e80dfa17a5c3846d5a3c058bcd053bcd"
INITIAL = "4dceeea9541e674633d5a7419694160651a6a6b7"
LEARNER = "fa83f731a870bb959707f7cd64e4b54c7b8a69bf"
FINAL = "d4454ffa0fe3c8132d6715cc60cba7795e955569"
VERSION = "b088cf159de0befb"
sha = lambda raw: hashlib.sha256(raw).hexdigest()
encode = lambda data: (json.dumps(data, ensure_ascii=False, indent=2) + "\n").encode()
load = lambda path: json.loads(path.read_bytes())
rawgit = lambda *args: subprocess.check_output(
    ["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false", *args], cwd=ROOT)
git = lambda *args: rawgit(*args).decode("utf-8").strip()
assert sys.argv[1:] in (["--check"], ["--write"])
assert git("rev-parse", "HEAD") == FINAL and not git("status", "--porcelain")
assert git("rev-parse", "HEAD^") == LEARNER
assert git("rev-parse", LEARNER + "^") == INITIAL
assert git("rev-parse", INITIAL + "^") == git("rev-parse", "origin/main") == BASE
acceptance = load(F / "b203-acceptance.json")
assert acceptance["snapshot"] == FINAL and acceptance["learnerReviewedSnapshot"] == LEARNER
assert acceptance["reviewsAccepted"] == ["correctness", "consistency", "comprehensibility"]
assert acceptance["actionableOpenFindings"] == acceptance["pendingReportClarifications"] == []
assert len(acceptance["articleVerdicts"]) == 14
ledger_path = ROOT / "docs" / "n1-sources" / "batch-203-progress.json"
ledger = load(ledger_path)
assert ledger["baseCommit"] == ledger["base"] == ledger["selectionBase"] == BASE
assert not ledger["runtimePublished"] and not ledger["published"]
manifest_raw = (ROOT / "manifest.json").read_bytes()
assert json.loads(manifest_raw)["contentVersion"] == VERSION
assert manifest_raw == rawgit("show", LEARNER + ":manifest.json")
destination = ROOT / "docs" / "n1-reviews" / "batch-203-closure"
assert not destination.exists()
artifacts = {
    ".gitattributes": b"reports/** -text\nevidence/** -text\nauthor/** -text\n",
    "acceptance.json": (F / "b203-acceptance.json").read_bytes(),
    "reconciliation.md": (F / "b203_reconciliation.md").read_bytes().replace(b"\r\n", b"\n"),
}
origins = {}


def add(name, path, expected=None):
    payload = path.read_bytes()
    assert expected is None or sha(payload) == expected, str(path)
    assert name not in artifacts or artifacts[name] == payload, name
    artifacts[name] = payload
    origins[name] = {"original": path.relative_to(F).as_posix(), "sha256": sha(payload)}


def packet(source, target):
    directory = F / source
    inventory = load(directory / "inventory.json")
    for name, row in inventory.items():
        add(target + "/" + name, directory / name, row["sha256"])
    add(target + "/inventory.json", directory / "inventory.json")


def tree(source, target):
    directory = F / source
    paths = sorted(path for path in directory.rglob("*") if path.is_file()
                   and "__pycache__" not in path.parts)
    assert paths, source
    allowed = {".json", ".txt", ".log", ".py", ".kt", ".md", ".png", ".diff", ".xml", ".tsv"}
    assert all(path.suffix in allowed for path in paths), source
    for path in paths:
        add(target + "/" + path.relative_to(directory).as_posix(), path)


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

for source, target in (
    ("b203-packet-4dceeea9541e", "initial-common"),
    ("b203-mechanical-4dceeea9541e", "initial-mechanical"),
    ("b203-packet-fa83f731a870", "revised-common"),
    ("b203-confirmation-fa83f731a870", "confirmation"),
    ("b203-code-followup-d4454ffa0fe3", "code-followup"),
):
    packet(source, "evidence/" + target)

raw_map = {}
for source, target, count in (
    ("b203-mechanical-4dceeea9541e/proof-bindings-01.txt", "raw-initial", 71),
    ("b203-confirmation-fa83f731a870/proof-bindings-01.txt", "raw-current", 80),
):
    inputs = load(F / source)["inputs"]
    assert len(inputs) == count
    for index, (name, expected) in enumerate(inputs.items(), 1):
        path = F.joinpath(*name.split("/"))
        archive_name = f"evidence/{target}/{index:03d}-{path.name}"
        add(archive_name, path, expected)
        raw_map.setdefault(name, []).append(archive_name)
artifacts["evidence/raw-input-map.json"] = encode(raw_map)

expected_exits = {"audit": 0, "quiz_safety": 0, "reading_exposure": 0,
                  "reading_options": 1, "lint": 1, "meta_scan": 0,
                  "word_quiz": 0, "budget": 0, "grammar": 0}
assert load(F / "b203-gates-review-final" / "results.json") == expected_exits
for source in (
    "b203-gates-author-final", "b203-gates-review-final",
    "b203-review-gates-v1", "b203-review-gates-v2",
    "b203-typing-audit-red", "b203-typing-audit-red-2", "b203-typing-audit-green",
    "b203-typing-audit-edge-red", "b203-typing-audit-edge-green",
    "b203-typing-metadata-red", "b203-audit-edge-validation",
    "b203-audit-edge-final-checks",
    "b203-labels-author-final", "b203-readability-author-final", "b203-readability-review-v1",
):
    tree(source, "evidence/" + source.removeprefix("b203-"))

for source, version, captures, right, tiles in (
    ("b203-author-final-render", "31b7c75578fc1f07", 28, 0, 0),
    ("b203-author-final-right", "31b7c75578fc1f07", 0, 9, 2),
    ("b203-review-v1-render", VERSION, 8, 0, 0),
    ("b203-review-v1-right", VERSION, 0, 2, 4),
):
    result = load(F / source / "results.json")
    assert result["contentVersion"] == version
    assert len(result.get("captures", [])) == captures
    assert len(result.get("rightEdgeCaptures", [])) == right
    assert len(result.get("tiles", [])) == tiles
    tree(source, "evidence/" + source.removeprefix("b203-"))
tree("b203-document-round-0", "author/round-0")
for name in (
    "b203-author-final-diagnostics.json", "b203-review-document-scores.json",
    "b203-review-visual-observations.json", "b203-review-packet-verification.json",
    "b203-correctness-process-exception.json", "b203-consistency-snapshot-exposure.json",
    "b203-file-count-denominators-4dceeea9.json", "b203-confirm-archive-crlf-diagnosis.json",
    "b203-manifest-4dceeea9541e.json", "b203-manifest-fa83f731a870.json",
    "b203-native-review-current-runs.json", "b203-review-meaning-regressions.json",
):
    add("evidence/" + name, F / name)
for source in ("b203-author-final-preview", "b203-review-v1-preview"):
    add("evidence/" + source + "-inventory.json", F / source / "inventory.json")
for path in sorted(F.glob("b203*.py")):
    add("author/" + path.name, path)

native_binding = load(F / "b201-native-source-binding.json")
native_directory = Path(native_binding["sourceDirectory"])
for row in native_binding["sourceFiles"]:
    add("evidence/native-callers/" + row["file"], native_directory / row["file"], row["sha256"])
for name, expected in native_binding["retrievalReceipts"].items():
    add("evidence/native-callers/" + name, native_directory / name, expected)
for source in ("b203-native-guards", "b203-native-reading", "b203-native-meaning",
               "b203-review-native"):
    directory = F / source
    for path in sorted(directory.rglob("report.json")):
        result = load(path)
        for key, leaf in (("wordInputSha256", "words.bin"), ("inputSha256", "kanji.bin"),
                          ("binaryInputSha256", "inputs.bin"), ("pairsSha256", "pairs.tsv"),
                          ("inputHashesSha256", "input-hashes.json"),
                          ("stdoutSha256", "stdout.tsv"), ("stderrSha256", "stderr.txt")):
            if key in result:
                candidate = path.parent / leaf
                assert candidate.exists(), (path, leaf)
                assert sha(candidate.read_bytes()) == result[key], candidate
        for leaf in ("report.json", "pairs.tsv", "input-hashes.json", "stdout.tsv", "stderr.txt"):
            item = path.parent / leaf
            if item.exists():
                add("evidence/native-runs/" + source.removeprefix("b203-")
                    + "/" + item.relative_to(directory).as_posix(), item)
    for index, path in enumerate(sorted(directory.rglob("*.kt")), 1):
        add(f"evidence/native-harness/{source}-{index:02}.kt", path)
add("evidence/native-harness/word-meaning-Replay.kt", F / "b200-native-guards" / "compiler" / "Replay.kt")
for name in ("b203_native_meaning.kt", "b203-native-QuizBuilder.kt"):
    add("evidence/native-harness/" + name, F / name)

for source, field, count in (
    ("b203-native-guards/review-current/report.json", "allWordHashes", 5795),
    ("b203-native-reading/review-current/report.json", "allKanjiHashes", 2033),
    ("b203-native-meaning/review-current/report.json", "allKanjiHashes", 2033),
):
    result = load(F / source)
    assert result["contentVersion"] == VERSION and result["manifestSha256"] == sha(manifest_raw)
    assert result["exitCode"] == 0 and len(result[field]) == count
    for name, expected in result[field].items():
        assert sha(ROOT.joinpath(*name.split("/")).read_bytes().replace(b"\r\n", b"\n")) == expected, name
proof = load(F / "b203-manifest-fa83f731a870.json")
assert proof["snapshot"] == LEARNER and proof["verifiedRuntimeHashes"] == 11272
assert (proof["additions"], proof["modifications"], proof["removals"]) == (14, 5, 0)

source_path = "docs/n1-sources/source-index.json"
source_raw = rawgit("show", BASE + ":" + source_path)
assert source_raw == rawgit("show", FINAL + ":" + source_path)
index = json.loads(source_raw)
pending = [row for row in index if row["statusAtFreeze"] == "pending"]
archive = tarfile.open(fileobj=io.BytesIO(rawgit("archive", "--format=tar", BASE, "kanji")))
base_cards = {item.name: archive.extractfile(item).read()
              for item in archive.getmembers() if item.isfile() and item.name.endswith(".md")}
delivered = [row for row in pending if row["article"] in base_cards]
remaining = [row for row in pending if row["article"] not in base_cards]
levels = Counter(int(re.search(rb"(?m)^jlpt: ([1-5])\r?$", base_cards[row["article"]]).group(1))
                 for row in delivered)
assert len(index) == 1232 and len(pending) == 1228
assert len(delivered) == 1038 and len(remaining) == 190 and levels == {1: 1032, 2: 6}
assert set(ledger["members"]) <= {row["kanji"] for row in remaining}
previous_receipt = rawgit("show", BASE + ":docs/n1-reviews/batch-202-publication/provenance.json")
assert json.loads(previous_receipt)["sourceAccounting"] == {
    "delivered": 1038, "n1Additions": 1032, "n2Placements": 6,
    "remaining": 190, "overallN1TaskComplete": False,
}
artifacts["author/b203-baseline-accounting.json"] = encode({
    "baseCommit": BASE, "sourceIndexSha256": sha(source_raw),
    "previousPublicationReceiptSha256": sha(previous_receipt),
    "sourceRows": len(index), "frozenAdditions": len(pending),
    "delivered": len(delivered), "levels": dict(levels), "undelivered": len(remaining),
    "remainingGrades": dict(Counter(str(row["metadata"]["grade"]) for row in remaining)),
    "remainingSourceRows": [{"sourceRow": row["sourceRow"], "kanji": row["kanji"]} for row in remaining],
    "method": "Frozen source rows versus actual accepted-base Git blobs, reconciled with the exact previous publication receipt; local candidates are excluded.",
})
runtime = git("diff", "--name-only", BASE, FINAL, "--",
              "kanji", "words", "strokes", "articles", "manifest.json").splitlines()
assert len(runtime) == 20
assert not git("diff", "--name-only", LEARNER, FINAL, "--", *runtime)
artifacts["author/b203-integration-evidence.json"] = encode({
    "reviewedSnapshot": FINAL, "learnerReviewedSnapshot": LEARNER,
    "integratedSnapshot": FINAL, "baseCommit": BASE, "selectionBase": BASE,
    "reviewedPaths": runtime, "postReviewIntegration": {"merged": False, "upstream": BASE},
    "limits": "Main still equals the accepted selection base. No authoring or post-review merge occurred; the final code-only commit changes no runtime bytes.",
})
artifacts["provenance.json"] = encode({
    "schemaVersion": 1, "batch": 203, "governingIssue": 60,
    "baseCommit": BASE, "selectionBase": BASE, "initialSnapshot": INITIAL,
    "learnerReviewedSnapshot": LEARNER, "reviewedSnapshot": FINAL,
    "contentVersion": VERSION, "runtimePublished": False,
    "reviewIdentity": "Blind Claude correctness, GPT consistency/quiz safety and Gemini comprehensibility; verified response/usage families, original-reviewer learner confirmations and an original GPT code follow-up, with separate scoped coverage. Initial correctness overlap and its serial corrective confirmation remain explicit.",
    "reports": reports, "responseCounts": acceptance["responseCounts"],
    "usageCounts": acceptance["usageCounts"], "serialReview": acceptance["execution"],
    "reconciliation": "reconciliation.md", "reconciliationSha256": sha(artifacts["reconciliation.md"]),
    "origins": origins,
    "evidence": {name: sha(raw) for name, raw in artifacts.items() if name.startswith("evidence/")},
    "limits": "Reports and raw evidence retain exact bytes. Raw-input-map.json names short archive aliases for long original paths. No private event transcript, compiler/JRE/JAR/binary payload or full proprietary publisher page is archived. Hashes establish custody, not linguistic, visual or device certification.",
})
artifacts["capture-inventory.json"] = encode({
    "snapshot": FINAL, "files": {name: {"sha256": sha(raw), "bytes": len(raw)}
                                for name, raw in artifacts.items()},
    "limits": "Retained bytes, excluding this self-describing inventory; not another review.",
})
ledger.update(
    status="review closed; publication pending", initialSnapshot=INITIAL,
    learnerReviewedSnapshot=LEARNER, reviewedSnapshot=FINAL, integratedSnapshot=FINAL,
    reviewClosed=ledger["members"], postReviewIntegration={"merged": False, "upstream": BASE},
    review={
        "closure": "../n1-reviews/batch-203-closure/provenance.json",
        "acceptance": "Three verified independent model families, original-reviewer confirmations and code follow-up. acceptance.json keeps separate article/facet/coverage verdicts and precise limits; original findings and process deviations remain preserved.",
    },
    accounting={
        "frozenPendingRecords": 1228, "publishedPendingRecordsWithCards": 1038,
        "publishedN1Additions": 1032, "n2Placements": 6, "undelivered": 190,
        "notStarted": 185, "reviewedAwaitingPublicationAtClosure": 5,
        "overallN1TaskComplete": False,
    },
)
ledger["draftOnlyAccounting"]["scope"] = (
    "Historical pre-publication draft inventory at the reviewed snapshot. "
    "Current delivery is determined by runtimePublished, publication and accounting.")
ledger["limits"] = acceptance["limits"]
assert (ROOT / "manifest.json").read_bytes() == manifest_raw
longest = max(len(str(destination.joinpath(*name.split("/")))) for name in artifacts)
assert longest < 260, longest
if sys.argv[1] == "--write":
    for name, raw in artifacts.items():
        path = destination.joinpath(*name.split("/"))
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(raw)
        assert path.read_bytes() == raw
    ledger_path.write_bytes(encode(ledger))
print(json.dumps({
    "mode": sys.argv[1], "artifacts": len(artifacts), "reports": len(reports),
    "archivedBytes": sum(map(len, artifacts.values())), "longestAbsolutePath": longest,
    "reviewedSnapshot": FINAL, "deliveredBeforePublication": len(delivered),
    "remainingBeforePublication": len(remaining), "runtimePublished": False,
}))
