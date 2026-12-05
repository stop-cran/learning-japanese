"""Bind the completed review-delta checks without overwriting initial evidence."""
import hashlib
import json
import re
import subprocess
from pathlib import Path

F, ROOT = Path(__file__).parent, Path.cwd()
SOURCE = ROOT / "docs" / "n1-sources"
INITIAL = "39c357fdff8467546d66eb18c2460b8c25e2408a"
VERSION = "53b2f55f4b9cc825"
sha = lambda raw: hashlib.sha256(raw).hexdigest()
load = lambda name: json.loads((F / name).read_bytes())
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == INITIAL
manifest = json.loads((ROOT / "manifest.json").read_bytes())
assert manifest["contentVersion"] == VERSION
capture = load("b201-author-draft-review-final.json")
assert len(capture["files"]) == 35
for name, digest in capture["files"].items():
    assert sha((ROOT / name).read_bytes()) == digest, name
freeze = load("b201-review-freeze.json")
for name, digest in freeze["evidenceSha256"].items():
    assert sha((F / name).read_bytes()) == digest, name
for packet in freeze["packets"].values():
    folder = Path(packet["directory"])
    assert sha((folder / "inventory.json").read_bytes()) == packet["inventorySha256"]
    inventory = json.loads((folder / "inventory.json").read_bytes())
    assert len(inventory) == packet["payloadCount"]
    for name, row in inventory.items():
        assert sha((folder / name).read_bytes()) == row["sha256"], name

before = load("b201-review-kanji-meaning-proof-caption-before.json")
kanji = load("b201-review-kanji-meaning-proof.json")
changes = {k: [before.get(k), kanji.get(k)]
           for k in before.keys() | kanji.keys() if before.get(k) != kanji.get(k)}
assert changes == {"counterfactual": [
    "Current draft with only the ten new kanji's exclusions removed; never a published tree.",
    "Current draft with only the five new kanji's exclusions removed; never a published tree.",
]}
assert len(kanji["pairs"]) == 20 and len(kanji["partialChecks"]) == 60
assert len(kanji["fullPoolChecks"]) == 22
caption = {
    "beforeSha256": sha((F / "b201-review-kanji-meaning-proof-caption-before.json").read_bytes()),
    "afterSha256": sha((F / "b201-review-kanji-meaning-proof.json").read_bytes()),
    "changedFields": changes,
    "method": "Preserved the first final-run record, corrected the inherited caption in the wrapper, reran the model, and compared every decoded field. Only the caption differs; the original calculation already used five members.",
}
caption_path = F / "b201-review-kanji-caption-correction.json"
assert not caption_path.exists()

word = load("b201-review-meaning-regressions.json")
follow = load("b201-review-meaning-followup.json")
reading = load("b201-review-word-reading-proof.json")
assert word["contentVersion"] == follow["contentVersion"] == reading["contentVersion"] == VERSION
assert len(word["pairs"]) == 43 and len(word["targets"]) == len(word["partialPoolChecks"]) == 86
assert word["sampledBeforeAndAfterDraws"] == 17200
assert len(follow["thirdTargetGuardChecks"]) == 43 and follow["thirdTargetBeforeAfterDraws"] == 8600
assert len(follow["baselineComparisons"]) == 27 and follow["baselineBeforeAfterDraws"] == 5400
assert len(follow["allBaselineWordHeadersUnchanged"]) == 5778
assert len(reading["newTargets"]) == 8 and reading["reverseAttestedChecks"] == reading["problems"] == []
native = load("b201-native-guards/review-final/report.json")
assert native["contentVersion"] == VERSION
assert native["manifestSha256"] == sha((ROOT / "manifest.json").read_bytes())
assert native["allWordHashes"] == {p: d for p, d in manifest["files"].items()
                                  if p.startswith("words/") and p.endswith(".md")}
stdout = (F / "b201-native-guards/review-final/stdout.tsv").read_bytes()
assert sha(stdout) == native["stdoutSha256"]
assert stdout.decode().splitlines()[-1] == "result\t5786\t43\t34\t2752\t1088\t0"
gates = load("b201-gates-review-final/results.json")
assert gates["lint"] == 1 and all(code == 0 for name, code in gates.items() if name != "lint")
assert (F / "b201-review-53b2-validate.txt").read_text("utf-8-sig").strip() == "0 error(s)"
for filename, count in (("b201-review-53b2-unittest.txt", 492), ("b201-review-53b2-regression.txt", 4)):
    text = (F / filename).read_text("utf-8-sig")
    assert re.search(rf"Ran {count} tests in [\d.]+s", text) and re.search(r"^OK$", text, re.M)
labels = load("b201-review-label-delta.json")
assert labels["same2911LabelsAndIdentifiers"] and labels["currentTargetCount"] == 35
assert set(labels["existingTargetChanges"]) == {"沸騰"}
evil, = [r for r in follow["baselineComparisons"] if r["target"] == "悪霊"]
ferment, = [r for r in follow["baselineComparisons"] if r["target"] == "発酵"]
assert [evil["baselineModeledTierCount"], evil["currentModeledTierCount"]] == [1849, 1854]
assert {r["word"] for r in evil["addedModeledLabels"]} == {"沸騰", "真髄", "骨髄", "高騰", "麻酔"}
assert not evil["removedModeledLabels"]
assert not any(ferment[k] for k in ("addedModeledLabels", "removedModeledLabels", "newSampledLabels"))
for row in load("b201-render-review-final/results.json")["captures"]:
    assert sha((F / "b201-render-review-final" / row["screenshot"]).read_bytes()) == row["screenshotSha256"]
for row in load("b201-scroll-review-final/results.json")["records"]:
    assert sha((ROOT / row["article"]).read_bytes()) == row["rawArticleSha256"]
    assert row["returnedToStart"] and all(cell["fits"] for cell in row["after"]["lastColumn"])
for row in load("b201-render-dossier-review-final/inventory.json")["records"]:
    assert sha((F / "b201-render-dossier-review-final" / row["file"]).read_bytes()) == row["sha256"]
    for item in row["inputs"]:
        assert sha((F / item["file"]).read_bytes()) == item["sha256"]

artifact_names = [
    "b201-author-draft-review-final.json", "b201-review-53b2-validate.txt",
    "b201-review-53b2-regression.txt", "b201-review-53b2-unittest.txt",
    "b201-gates-review-final/results.json", "b201-review-local-proofs.json",
    "b201-meta-delta-53b2f55f4b9cc825.json", "b201-review-meaning-regressions.json",
    "b201-review-meaning-followup.json", "b201-review-unguarded-meaning.json",
    "b201-review-kanji-meaning-proof.json", "b201-review-reverse-kanji.json",
    "b201-review-word-reading-proof.json", "b201-native-guards/review-final/report.json",
    "b201-native-guards/review-final/stdout.tsv", "b201-native-source-binding.json",
    "b201-review-label-delta.json", "b201-labels-review-final/inventory.json",
    "b201-review-label-readable/inventory.json", "b201-review-53b2-readability.txt",
    "b201-review-readable-rounds.json", "b201-preview-review-final/inventory.json",
    "b201-render-review-final/results.json", "b201-scroll-review-final/results.json",
    "b201-render-dossier-review-final/inventory.json", "b201-meaning-proof-recovery.json",
]
record = {
    "initialReviewSnapshot": INITIAL, "baseCommit": capture["baseCommit"],
    "contentVersion": VERSION, "manifestSha256": native["manifestSha256"],
    "selectorHeadersDigest": capture["selectorHeadersDigest"],
    "status": "Corrected author checks complete; independent corrected-snapshot confirmations and publication pending.",
    "artifacts": {name: sha((F / name).read_bytes()) for name in artifact_names},
    "validation": {"errors": 0, "focusedRegressionTests": 4, "repositoryTests": 492,
                   "gateExitCodes": gates, "rawLegacyLintErrors": 13, "rawLegacyLintWarnings": 33,
                   "lintDisposition": "Eight new obsolete-schema errors and two verified alias warnings; five baseline errors and 31 baseline warnings remain. Raw lint is not a pass."},
    "wordMeaning": {"directPairs": 43, "directionalPairChecks": 86,
                    "fullBeforeAfterDraws": 17200, "partialBeforeAfterDraws": 17200,
                    "thirdTargetCases": 43, "thirdTargetBeforeAfterDraws": 8600,
                    "actualBaseTargets": 27, "actualBaseBeforeAfterDraws": 5400,
                    "unchangedBaselineWordHeaders": 5778,
                    "unguardedNewWord": "麻酔", "unguardedDraws": 100},
    "native": {"wordCount": 5786, "pairs": 43, "targets": 34,
               "partialDraws": 2752, "fullPoolDraws": 1088, "failures": 0,
               "revision": native["androidRevision"],
               "scope": "Extracted JVM parser/entity/WordQuizBuilder with disclosed stand-ins. Third-target evidence is Python, not this harness. Not installed Android, Room, Compose or device execution."},
    "kanji": {"directPairs": 20, "partialCases": 60, "partialBeforeAfterDraws": 12000,
              "fullPoolTargets": 22, "fullPoolDraws": 2200,
              "soulObservedOptions": ["塊", "醜", "雲"], "captionCorrection": caption},
    "reading": {"newWordTargets": 8, "wordDraws": 800, "wordProblems": 0,
                "wordReverseChecks": 0, "reverseKanjiFallbackPrompts": 10,
                "reverseKanjiReadingChecks": 16, "newReverseCollisions": 0,
                "supportedReadingExposureHits": 0, "starterPaddedHits": 0,
                "oneHolderHits": 0, "latentHypotheticalCases": 7},
    "labelInspection": {
        "unchangedUnionLabels": 2911, "targetVectors": 35, "reverseModeledPairs": 904,
        "freshlyReadFiles": [f"b201-review-label-readable/labels-{i:02d}.txt" for i in range(1, 7)]
                            + ["b201-review-label-readable/vectors-01.txt"],
        "freshDistinctLabels": 1854,
        "method": "Read the entire unfiltered deduplicated label projection and both lossless target vectors. It replaces two repeated copies of the same labels in the ten raw delta shards; the raw shards remain preserved, not separately reread.",
        "existingTargetDelta": "Only 沸騰 changes: fermentation is removed; putting into practice is newly sampled and does not describe boiling or heated excitement. All other 32 initial target vectors are unchanged.",
        "evilSpirit": "Compared with the actual public base, 悪霊 keeps all 1849 old modeled labels and adds only boiling/heated excitement, essence/essential core, bone marrow, sharp rise in prices and anesthesia. These five inspected new labels do not translate an evil spirit. The much larger cutoff delta against the all-new-guards-removed fixture is not 1852 newly introduced baseline choices.",
        "fermentation": "The four 発酵 choices and samples are unchanged from the actual base. The new 沸騰 guard removes the bare English fermentation ambiguity without equating the Japanese words.",
        "limits": "Modeled cutoffs are approximations, not exhaustive reachability. Existing broad 気/精神 English labels and the 発酵/醸造 relationship are baseline content, not newly certified or newly introduced B201 pairs. Label inspection is not 1854 full article/dictionary reviews.",
    },
    "render": {"articles": 23, "changedRawArticles": 8, "changedBodies": 5,
               "unchangedBodies": 18, "freshDesktopMobileCaptures": 10,
               "freshRightEdges": 5, "viewedPairedSheets": 5, "viewedEdgeSheets": 2,
               "readabilityAverage": 4.5, "limits": "Headless Edge/GitHub Markdown with local CSS, not Android or handset acceptance."},
    "preservation": {"initialPacketPayloadsRehashed": 72, "initialMechanicalPayloadsRehashed": 152,
                     "initialProofRecovery": load("b201-meaning-proof-recovery.json"),
                     "initialCorrectnessToolOverlaps": 4,
                     "limits": "The initial raw meaning JSON was overwritten and exactly recovered, not continuously preserved. Original packets/reports were untouched. Later serial confirmations cannot erase the initial correctness concurrency deviation."},
    "limits": "Bounded author evidence, not independent linguistic acceptance, a public delivery receipt, or arbitrary-pool safety. Exact committed archive checks follow the next local signed commit.",
}
record_path = F / "b201-review-author-evidence.json"
assert not record_path.exists()
ledger = json.loads((SOURCE / "batch-201-progress.json").read_bytes())
external = json.loads((SOURCE / "batch-201-external-evidence.json").read_bytes())
selection = json.loads((SOURCE / "batch-201-jmdict-selection.json").read_bytes())
assert "reviewAuthorChecks" not in ledger["sources"]
assert "authorFinalChecks" not in external["reviewCorrections"]
record_bytes = (json.dumps(record, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
ledger["sources"]["reviewAuthorChecks"] = {
    "contentVersion": VERSION, "recordSha256": sha(record_bytes),
    "record": "docs/n1-reviews/batch-201-closure/review-author-evidence.json",
    "status": record["status"], "artifacts": record["artifacts"],
    "scope": "43 word/20 kanji edges, exact-base and third-target checks, current native run, all changed label vectors and five changed rendered bodies. Original evidence and limitations are retained separately.",
}
ledger["wordQuizAudit"]["evidence"] = (
    "Complete applicable families, counterparts and actual labels support the direct guards. "
    "Fresh corrected-input native and Python records, label deltas and exact-base comparisons "
    "are bound in sources.reviewAuthorChecks. Independent confirmations remain pending."
)
ledger["wordQuizAudit"]["scopeNotes"][0] = (
    "Forty-three direct guards use displayed titles and applicable senses, not transitive closure. "
    "The initial forty-case record remains historical evidence; current all-target checks are "
    "separately bound to 53b2f55f4b9cc825 and do not replace independent confirmations."
)
ledger["limits"][0] = "Unpublished corrected author candidate; initial reviews received, original-reviewer confirmations and reconciliation pending."
external["reviewCorrections"]["authorFinalChecks"] = {
    "recordSha256": sha(record_bytes), "contentVersion": VERSION, "status": record["status"],
}
external["reviewCorrections"]["limits"] = (
    "Original review packets/reports and native RED/GREEN records are preserved. The initial raw "
    "meaning proof was overwritten by a nested helper and recovered byte-for-byte; see the bound "
    "author record. Corrected author checks are complete; independent confirmations remain pending."
)
selection["limits"] = "Source-backed corrected candidate; current author model/vector/render checks are complete and separately bound. Independent confirmations and publication remain pending."
for path, value in ((caption_path, caption),):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
record_path.write_bytes(record_bytes)
for name, value in (("batch-201-progress.json", ledger),
                    ("batch-201-external-evidence.json", external),
                    ("batch-201-jmdict-selection.json", selection)):
    (SOURCE / name).write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n",
                               "utf-8", newline="\n")
print(json.dumps({"contentVersion": VERSION, "recordSha256": sha(record_bytes),
                  "initialPayloadsRehashed": 224, "sourceRecordsUpdated": 3,
                  "independentConfirmationPending": True}))
