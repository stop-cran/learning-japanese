"""Refresh generated B201 source projections from inspected evidence and card headers."""
import copy
import hashlib
import json
import subprocess
import sys
from pathlib import Path

import yaml

ROOT, F = Path.cwd(), Path(__file__).parent
SOURCE = ROOT / "docs" / "n1-sources"
SNAPSHOT = "39c357fdff8467546d66eb18c2460b8c25e2408a"
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == SNAPSHOT
sha = lambda raw: hashlib.sha256(raw).hexdigest()
load = lambda name: json.loads((SOURCE / name).read_bytes())
ledger = load("batch-201-progress.json")
selection = load("batch-201-jmdict-selection.json")
external = load("batch-201-external-evidence.json")
assert "reviewCorrections" not in external and len(selection["entryIds"]) == 71
ground = F / "b201-review-grounding"
inventory = json.loads((ground / "inventory.json").read_bytes())
for name, record in inventory["files"].items():
    assert sha((ground / name).read_bytes()) == record["sha256"], name
cases = json.loads((F / "b201-review-guard-cases.json").read_bytes())
rulings = json.loads((F / "b201-review-source-rulings.json").read_bytes())


def metadata(name):
    return yaml.safe_load((ROOT / name).read_text("utf-8").split("---", 2)[1])


for row in cases["wordQuizAudit"]["directExclusions"]:
    assert metadata(f"words/{row['word']}.md")["quiz_exclusions"] == row["exclude"]
ledger["wordQuizAudit"]["directExclusions"] = cases["wordQuizAudit"]["directExclusions"]
for a, b in cases["newKanjiPairs"]:
    row, = [row for row in ledger["kanjiQuizAudit"]["directExclusions"] if row["kanji"] == a]
    assert b not in row["exclude"]
    row["exclude"].append(b)
for row in ledger["kanjiQuizAudit"]["directExclusions"]:
    assert metadata(f"kanji/{row['kanji']}.md")["quiz_exclusions"] == row["exclude"]
soul = metadata("kanji/魂.md")
assert soul["distractors"] == rulings["curation"]["after"]
ledger["quizAudit"]["魂"]["distractors"] = soul["distractors"]
ledger["quizAudit"]["魂"]["labels"] = [
    metadata(f"kanji/{char}.md")["title"] for char in soul["distractors"]
]
ledger["wordQuizAudit"]["evidence"] = (
    "Direct guards use complete counterpart articles, complete applicable families and actual labels. "
    "The review delta has focused Python RED/GREEN and extracted-JVM RED/GREEN evidence; "
    "final all-target vector/projection checks and independent confirmations are bound separately."
)
ledger["wordQuizAudit"]["scopeNotes"][0] = (
    "Forty-three direct guards use displayed titles and applicable senses, not transitive closure. "
    "The initial forty-case record remains historical evidence; review corrections add three direct "
    "word edges. Final all-target checks and independent confirmations remain required."
)
ledger["wordQuizAudit"]["scopeNotes"].extend([
    "The earlier 霊魂/悪霊 non-pair ruling is withdrawn: the broader soul/spiritual-entity label fits the evil-spirit prompt. 魂/悪霊 requires its own direct guard for the same reverse-role reason.",
    "沸騰/発酵 guards ambiguous English fermentation: figurative agitation versus biological fermentation. It does not equate the Japanese processes or teach boiling as fermentation.",
])
old_ids = set(selection["entryIds"])
selection["entryIds"] = sorted(old_ids | set(inventory["entryIds"]))
assert len(selection["entryIds"]) == 76
selection["requestedForms"].update(inventory["forms"])
inspection = selection["inspection"]
inspection["knownCompleteFamiliesRead"] = sorted(
    set(inspection["knownCompleteFamiliesRead"]) | set(inventory["entryIds"])
)
inspection["completeFamiliesRead"] = len(selection["entryIds"])
inspection["completeAuthorFamiliesInspectedAcrossPackets"] = len(inspection["knownCompleteFamiliesRead"])
inspection["method"] += (
    " Review-delta grounding adds ten fully inspected families in one complete part, "
    "five new to the recorded author set, and seven complete exact-base counterpart articles. "
    "Fresh headed dictionary checks distinguish the English fermentation sense from biological 発酵."
)
inspection["limits"] = "Author source inspection; initial independent findings received, final corrected-snapshot confirmations pending."
sys.path.insert(0, str(ROOT / "tools"))
from extract_n1_jmdict import extract, pinned_hash

packet = extract((F / "n1-inputs" / "JMdict_e.gz").read_bytes(),
                 pinned_hash("continuation-20261201"), selection["entryIds"])
selection["packetSha256"] = sha(packet)
selection["reviewFollowup"] = {
    "initialReviewSnapshot": SNAPSHOT,
    "groundingInventorySha256": sha((ground / "inventory.json").read_bytes()),
    "completeSupplementFamilies": len(inventory["entryIds"]),
    "additionalCanonicalEntryIds": sorted(set(selection["entryIds"]) - old_ids),
    "initialCanonicalFamilies": 71, "currentCanonicalFamilies": 76,
    "completeCounterpartArticles": inventory["articles"],
}
selection["limits"] = "Source-backed corrected draft; final model/vector/render validation and independent confirmations pending."
sources = ledger["sources"]
sources["dictionaryChecks"] = copy.deepcopy(inspection)
existing_hash_representations = {}
for article in inventory["articles"]:
    name, digest = article["path"], article["gitBytesSha256"]
    current_raw = (ROOT / name).read_bytes()
    if name in sources["baselineInspectionHashes"]:
        old = sources["baselineInspectionHashes"][name]
        assert old in (digest, sha(current_raw)), name
        existing_hash_representations[name] = "Git bytes" if old == digest else "working-tree bytes"
    else:
        sources["baselineInspectionHashes"][name] = digest
    key = "baselineKanjiInspected" if name.startswith("kanji/") else "baselineWordsInspected"
    sources[key] = sorted(set(sources[key]) | {Path(name).stem})
sources["baselineCurrentlyRequired"] = sorted(
    set(sources["baselineCurrentlyRequired"]) | {row["path"] for row in inventory["articles"]}
)
sources["baselineInspectionMethod"] += (
    " Seven review-delta counterpart cards were read completely. Newly added hashes bind exact Git "
    "bytes at the unchanged base; previous hash representations are preserved and identified in reviewFollowup."
)
sources["reviewFollowup"] = {
    "groundingInventorySha256": selection["reviewFollowup"]["groundingInventorySha256"],
    "completeCounterpartArticles": inventory["articles"],
    "existingHashRepresentations": existing_hash_representations,
    "newWordPairs": cases["newWordPairs"], "newKanjiPairs": cases["newKanjiPairs"],
    "finalConfirmationPending": True,
}
sources["authorCorrections"].append(
    "Review corrections add three word and three kanji guards, replace the unsafe 魂 curated choices, "
    "and remove authoring jargon from the five new kanji explanations. Source and quiz-reading lists remain unchanged."
)
external["reviewCorrections"] = {
    "rulings": rulings,
    "sourceRulingsSha256": sha((F / "b201-review-source-rulings.json").read_bytes()),
    "groundingInventorySha256": selection["reviewFollowup"]["groundingInventorySha256"],
    "regressionScriptSha256": sha((F / "b201_review_guard_regression.py").read_bytes()),
    "preFixRegressionSha256": sha((F / "b201-review-guard-red.txt").read_bytes()),
    "preFixFailingSubtests": 26,
    "nativeRedReportSha256": sha((F / "b201-native-guards" / "review-red" / "report.json").read_bytes()),
    "nativeRedSummarizedFailures": 44,
    "nativeRedUnsafePartialDraws": 192,
    "nativeRedFullPoolFailures": 32,
    "limits": "Initial review packets/reports and prior RED/GREEN artifacts are unchanged. Final current-input checks and confirmations must be bound after all prose and header corrections.",
}
for name, value in (
    ("batch-201-jmdict-selection.json", selection),
    ("batch-201-progress.json", ledger),
    ("batch-201-external-evidence.json", external),
):
    (SOURCE / name).write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n",
                               "utf-8", newline="\n")
(SOURCE / "batch-201-jmdict.xml").write_bytes(packet)
print(json.dumps({
    "canonicalFamilies": len(selection["entryIds"]),
    "knownAuthorFamilies": inspection["completeAuthorFamiliesInspectedAcrossPackets"],
    "baselineArticles": len(sources["baselineInspectionHashes"]),
    "wordPairs": sum(len(row["exclude"]) for row in ledger["wordQuizAudit"]["directExclusions"]),
    "kanjiPairs": sum(len(row["exclude"]) for row in ledger["kanjiQuizAudit"]["directExclusions"]),
    "sourcePacketSha256": sha(packet),
}, ensure_ascii=False))
