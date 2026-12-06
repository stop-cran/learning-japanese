"""Archive B202's accepted evidence without changing any reviewed runtime bytes."""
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
INITIAL = "92667b1f6e4b3459db0bc38f0417984b0c548886"
FINAL = "02e92033219e8703616b1aa7d8e0fde3e32565da"
BASE = "8c9644c276fef74938f5bfc3c056181ee19c94db"
SELECTION = "301651e1f6b8dc9adce43fab0da206a3ec9a9089"
MERGE = "05cdf19879e2052db88e39f8b7adf9883aad35f4"
VERSION = "d120cecf5f4d0fdc"
sha = lambda raw: hashlib.sha256(raw).hexdigest()
encode = lambda data: (json.dumps(data, ensure_ascii=False, indent=2) + "\n").encode()
load = lambda path: json.loads(path.read_bytes())
rawgit = lambda *args: subprocess.check_output(
    ["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false", *args], cwd=ROOT)
git = lambda *args: rawgit(*args).decode("utf-8").strip()
assert sys.argv[1:] in (["--check"], ["--write"])
assert git("rev-parse", "HEAD") == FINAL and not git("status", "--porcelain")
assert git("rev-parse", "HEAD^") == INITIAL and git("rev-parse", "origin/main") == BASE
assert git("rev-parse", MERGE + "^2") == BASE
git("merge-base", "--is-ancestor", MERGE, INITIAL)
acceptance = load(F / "b202-acceptance.json")
assert acceptance["snapshot"] == FINAL and acceptance["initialSnapshot"] == INITIAL
assert acceptance["reviewsAccepted"] == ["correctness", "consistency", "comprehensibility"]
assert acceptance["actionableOpenFindings"] == acceptance["pendingReportClarifications"] == []
assert len(acceptance["articleVerdicts"]) == 23
ledger_path = ROOT / "docs" / "n1-sources" / "batch-202-progress.json"
ledger = load(ledger_path)
assert ledger["baseCommit"] == ledger["base"] == BASE and ledger["selectionBase"] == SELECTION
assert not ledger["runtimePublished"] and not ledger["published"]
assert ledger["integration"]["merged"] and ledger["integration"]["upstream"] == BASE
assert ledger["integration"]["localParent"] == git("rev-parse", MERGE + "^1")
manifest_raw = (ROOT / "manifest.json").read_bytes()
assert json.loads(manifest_raw)["contentVersion"] == VERSION
destination = ROOT / "docs" / "n1-reviews" / "batch-202-closure"
assert not destination.exists()
artifacts = {
    ".gitattributes": b"reports/** -text\nevidence/** -text\nauthor/** -text\n",
    "acceptance.json": (F / "b202-acceptance.json").read_bytes(),
    "reconciliation.md": (F / "b202_reconciliation.md").read_bytes().replace(b"\r\n", b"\n"),
}
origins = {}


def add(name, path, digest=None):
    payload = path.read_bytes()
    assert digest is None or sha(payload) == digest, str(path)
    assert name not in artifacts or artifacts[name] == payload, name
    artifacts[name] = payload
    origins[name] = {"original": str(path.relative_to(F)), "sha256": sha(payload)}


def packet(source, target):
    directory = F / source
    inventory = load(directory / "inventory.json")
    for name, row in inventory.items():
        add(target + "/" + name, directory / name, row["sha256"])
    add(target + "/inventory.json", directory / "inventory.json")


def tree(source, target):
    directory = F / source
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
        record = load(path)
        receipt_name = f"reports/{facet}-{stage}-receipt.json"
        add(receipt_name, path, chosen["sha256"])
        add(f"reports/{facet}-{stage}-supplement.json",
            F / chosen["supplement"], chosen["supplementSha256"])
        for number, item in enumerate(record["reports"], 1):
            name = f"reports/{facet}-{stage}-report-{number}.md"
            add(name, path.parent / f"{facet}-report-{number}.md", item["sha256"])
            reports.append({
                "facet": facet, "stage": stage, "snapshot": record["snapshot"],
                "responseModel": record["requestedModel"], "report": name,
                "sha256": item["sha256"], "receipt": receipt_name,
                "receiptSha256": chosen["sha256"],
            })
for item in acceptance["additionalCompleteReports"]:
    name = f"reports/{item['facet']}-{item['stage']}-full-report.md"
    add(name, F / item["path"], item["sha256"])
    reports.append({**item, "report": name})

for source, target in (
    ("b202-packet-92667b1f6e4b", "initial-packet"),
    ("b202-mechanical-92667b1f6e4b", "initial-mechanical"),
    ("b202-confirm-02e92033219e", "confirmation"),
    ("b202-confirm-mechanical-02e92033219e", "current-mechanical"),
):
    packet(source, "evidence/" + target)
for source, target, expected_count in (
    ("b202-mechanical-92667b1f6e4b/proof-bindings-01.txt", "raw-initial", 75),
    ("b202-confirm-mechanical-02e92033219e/bindings-01.txt", "raw-current", 36),
):
    inputs = load(F / source)["inputs"]
    assert len(inputs) == expected_count
    for name, digest in inputs.items():
        add("evidence/" + target + "/" + name, F / name, digest)

expected_exits = {"audit": 0, "quiz_safety": 0, "reading_exposure": 0,
                  "reading_options": 1, "lint": 1, "meta_scan": 0,
                  "word_quiz": 0, "budget": 0, "grammar": 0}
assert load(F / "b202-confirm-gates-candidate" / "results.json") == expected_exits
for source in (
    "b202-confirm-check-recovery", "b202-final-validation",
    "b202-gates-integrated", "b202-confirm-gates-candidate",
    "b202-labels-integrated-corrected", "b202-reader-type-c253e",
):
    tree(source, "evidence/" + source)
for source, count, version in (
    ("b202-render-integrated", 46, "2a7f0bb8ad5cb0e3"),
    ("b202-scroll-integrated", 17, "2a7f0bb8ad5cb0e3"),
    ("b202-confirm-render-final", 46, VERSION),
    ("b202-confirm-scroll-final", 17, VERSION),
):
    result = load(F / source / "results.json")
    rows = result.get("captures", result.get("records"))
    assert result["contentVersion"] == version and len(rows) == count
    for row in rows:
        assert sha((F / source / row["screenshot"]).read_bytes()) == row["screenshotSha256"]
        if "scroll" in source:
            assert row["returnedToStart"] and all(cell["fits"] for cell in row["after"]["lastColumn"])
    tree(source, "evidence/" + source)
tiles = load(F / "b202-render-integrated-tiles" / "inventory.json")
for row in tiles["tiles"]:
    assert sha((F / "b202-render-integrated-tiles" / row["tile"]).read_bytes()) == row["sha256"]
    assert sha((F / "b202-render-integrated" / row["source"]).read_bytes()) == row["sourceSha256"]
tree("b202-render-integrated-tiles", "evidence/b202-render-integrated-tiles")
for stage in range(4):
    tree(f"b202-document-round-{stage}", f"author/round-{stage}")
for name in (
    "b202-author-inspection.json", "b202-review-routing.json", "b202-review-research.json",
    "b202-readability-confirmation.json", "b202-review-packet-verification.json",
    "b202-publication-lineage-red.txt", "b202-publication-lineage-green.txt",
):
    add("evidence/" + name, F / name)
for name in ("b202-preview", "b202-confirm-preview"):
    add("evidence/" + name + "-inventory.json", F / name / "inventory.json")
for path in sorted(F.glob("b202*.py")):
    add("author/" + path.name, path)

native_binding = load(F / "b201-native-source-binding.json")
native_directory = Path(native_binding["sourceDirectory"])
for row in native_binding["sourceFiles"]:
    add("evidence/native-callers/" + Path(row["file"]).name,
        native_directory / row["file"], row["sha256"])
for name, digest in native_binding["retrievalReceipts"].items():
    add("evidence/native-callers/" + name, native_directory / name, digest)
for source in ("b202-native-guards", "b202-native-reading",
               "b202-native-proverb-reading", "b202-review-native-guards"):
    for path in sorted((F / source).glob("*/report.json")):
        result = load(path)
        for key, leaf in (("wordInputSha256", "words.bin"), ("inputSha256", "kanji.bin"),
                          ("pairsSha256", "pairs.tsv"), ("stdoutSha256", "stdout.tsv"),
                          ("stderrSha256", "stderr.txt")):
            if key in result:
                assert sha((path.parent / leaf).read_bytes()) == result[key]
        for leaf in ("report.json", "pairs.tsv", "stdout.tsv", "stderr.txt"):
            item = path.parent / leaf
            if item.exists():
                add("evidence/native-runs/" + source + "/" + path.parent.name + "/" + leaf, item)
for source in ("b202-native-reading", "b202-native-proverb-reading", "b200-native-guards"):
    add("evidence/native-harness/" + source + ".kt", F / source / "compiler" / "Replay.kt")
native = load(F / "b202-review-native-guards" / "confirmation-02e920332" / "report.json")
assert native["observedHead"] == FINAL and native["contentVersion"] == VERSION and native["exitCode"] == 0
assert native["manifestSha256"] == sha(manifest_raw) and len(native["allWordHashes"]) == 5791
for name, digest in native["allWordHashes"].items():
    assert sha(ROOT.joinpath(*name.split("/")).read_bytes().replace(b"\r\n", b"\n")) == digest
assert sha((F / "b200-native-guards" / "compiler" / "Replay.kt").read_bytes()) == native["compiledSourceSha256"]
proof = load(F / "b202-confirm-manifest-02e92033219e.json")
assert proof["snapshot"] == FINAL and proof["verifiedRuntimeHashes"] == 11258
assert not proof["missingOrMismatchedRuntimePaths"]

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
assert len(delivered) == 1033 and len(remaining) == 195 and levels == {1: 1027, 2: 6}
grades = Counter(str(row["metadata"]["grade"]) for row in remaining)
assert set(grades) <= {"9", "10"}
assert set(ledger["members"]) <= {row["kanji"] for row in remaining}
previous_receipt = rawgit("show", BASE + ":docs/n1-reviews/batch-201-publication/provenance.json")
assert json.loads(previous_receipt)["sourceAccounting"] == {
    "delivered": 1033, "n1Additions": 1027, "n2Placements": 6,
    "remaining": 195, "overallN1TaskComplete": False,
}
artifacts["author/b202-baseline-accounting.json"] = encode({
    "baseCommit": BASE, "sourceIndexSha256": sha(source_raw),
    "previousPublicationReceiptSha256": sha(previous_receipt),
    "sourceRows": len(index), "frozenAdditions": len(pending),
    "delivered": len(delivered), "levels": dict(levels), "undelivered": len(remaining),
    "remainingGrades": dict(grades),
    "preservedN2": [row["kanji"] for row in delivered
                    if re.search(rb"(?m)^jlpt: 2\r?$", base_cards[row["article"]])],
    "remainingSourceRows": [{"sourceRow": row["sourceRow"], "kanji": row["kanji"]}
                            for row in remaining],
    "method": "Enumerated the frozen source index against actual base Git blobs and their JLPT fields; matched the last N1 publication receipt. Current draft files are not counted as delivered.",
})
runtime = git("diff", "--name-only", BASE, FINAL, "--",
              "kanji", "words", "strokes", "articles", "manifest.json").splitlines()
assert len(runtime) == 29
integration_evidence = {
    "reviewedSnapshot": FINAL, "integratedSnapshot": FINAL, "baseCommit": BASE,
    "selectionBase": SELECTION, "reviewedPaths": runtime,
    "authoringIntegration": {**ledger["integration"], "commit": MERGE, "phase": "before-initial-review"},
    "postReviewIntegration": {"merged": False, "upstream": BASE},
    "limits": "The authoring merge predates both reviewed snapshots. No new integration merge occurred after review. The publisher checks the separately named post-review phase; the original integration record remains true and intact.",
}
artifacts["author/b202-integration-evidence.json"] = encode(integration_evidence)
artifacts["review-routing-final.json"] = encode({
    "snapshot": FINAL, "initialRouting": "evidence/b202-review-routing.json",
    "initialRoutingSha256": sha(artifacts["evidence/b202-review-routing.json"]),
    "completedOriginalReviewers": acceptance["receipts"],
    "responseCounts": acceptance["responseCounts"], "usageCounts": acceptance["usageCounts"],
    "execution": acceptance["execution"],
    "limits": "The initial routing record remains historical and unmodified. Acceptance is scoped, not an access approval or native-device certification.",
})
artifacts["provenance.json"] = encode({
    "schemaVersion": 1, "batch": 202, "governingIssue": 60,
    "baseCommit": BASE, "selectionBase": SELECTION,
    "initialSnapshot": INITIAL, "reviewedSnapshot": FINAL,
    "contentVersion": VERSION, "runtimePublished": False,
    "reviewIdentity": "Blind Claude correctness, GPT consistency/quiz safety and Gemini comprehensibility; verified response/usage families, original-reviewer confirmations and separate scoped coverage. First correctness-confirmation tool overlap and its serial corrective addendum are preserved.",
    "reports": reports, "responseCounts": acceptance["responseCounts"],
    "reconciliation": "reconciliation.md", "reconciliationSha256": sha(artifacts["reconciliation.md"]),
    "serialReview": acceptance["execution"], "origins": origins,
    "evidence": {name: sha(raw) for name, raw in artifacts.items() if name.startswith("evidence/")},
    "limits": "Complete reports and bounded evidence are retained. The original raw proof's byte-identical reconstruction is not continuous custody. Earlier author scorecards are historical drafts. No private event transcript, compiler/JRE/JAR/binary payload or full proprietary page is published. Hashes are not linguistic, native-speaker or device certification.",
})
artifacts["capture-inventory.json"] = encode({
    "snapshot": FINAL, "files": {name: {"sha256": sha(raw), "bytes": len(raw)}
                                for name, raw in artifacts.items()},
    "limits": "Retained bytes, excluding this self-describing inventory; not a new linguistic review.",
})
ledger.update(
    status="review closed; publication pending", initialSnapshot=INITIAL,
    reviewedSnapshot=FINAL, integratedSnapshot=FINAL, reviewClosed=ledger["members"],
    postReviewIntegration={"merged": False, "upstream": BASE},
    review={
        "closure": "../n1-reviews/batch-202-closure/provenance.json",
        "acceptance": "Three independent verified model families and original-reviewer confirmations. All article/facet/coverage verdicts and precise limits are in acceptance.json; original findings and process/custody deviations remain preserved.",
    },
    accounting={
        "frozenPendingRecords": 1228, "publishedPendingRecordsWithCards": 1033,
        "publishedN1Additions": 1027, "n2Placements": 6, "undelivered": 195,
        "notStarted": 190, "reviewedAwaitingPublicationAtClosure": 5,
        "overallN1TaskComplete": False,
    },
)
ledger["draftOnlyAccounting"]["scope"] = (
    "Historical pre-publication draft inventory at the reviewed snapshot. "
    "Current delivery is determined by runtimePublished, publication and accounting.")
ledger["limits"] = acceptance["limits"] + [
    "Authoring integration05cdf occurred before initial review; the original integration record is retained. postReviewIntegration separately states that no later merge was needed.",
    "The first correctness confirmation's two overlapping-call groups and the raw meaning-proof overwrite/reconstruction remain explicitly disclosed; later serial confirmation and exact restored bytes do not erase them.",
]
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
