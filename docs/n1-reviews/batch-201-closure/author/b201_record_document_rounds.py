"""Record bounded author scoring without claiming independent acceptance."""
import hashlib
import json
from pathlib import Path

F = Path(__file__).parent
version = "41929426ecf19223"
readability = json.loads((F / f"b201-readability-{version}.json").read_bytes())
assert len(readability["articles"]) == 23 and not any(row["exit"] for row in readability["articles"])
native = json.loads((F / "b201-native-guards" / "red-incremental-labels" / "report.json").read_bytes())
assert native["redTotalSummarizedFailures"] == 56 and native["greenTotalSummarizedFailures"] == 0
delta = json.loads((F / "b201-final-author-delta.json").read_bytes())
assert all(not row.get("currentModeledTier", {}).get("added") for row in delta["existingTargets"].values())
assert set(delta["existingTargets"]) == {"高騰", "沸騰", "魂"}
record = {
    "baseCommit": "20a0dc460f0ec0c8fcc42fc3c99fa2508023edc3",
    "snapshot": None, "contentVersion": version, "uncommittedChangesIncluded": True,
    "audience": "English-speaking Japanese learners using standalone kanji cards, word articles and context-free quiz options.",
    "scope": "Five new kanji and eight new word articles, with the recorded edits in ten retained articles. No whole-corpus linguistic certification.",
    "scoreTiming": "Retrospective scores over preserved initial, curation and label-corrected drafts. The edits and evidence preceded this scorecard; these are not claimed contemporaneous scoring decisions.",
    "dimensionOrder": [
        "Correctness", "Purpose and positioning", "Readability", "Structure",
        "Time to first success", "Completeness", "Scannability and visuals",
        "Economy", "Maintainability", "Consistency and accessibility",
    ],
    "targetAverage": 4.5, "targetMinimum": 4,
    "rounds": [
        {
            "round": 0, "draft": "8ddeb8fe0bfbc7e1",
            "scores": [2.5, 4.5, 3, 4.5, 4.5, 4.5, 3, 4.5, 4.5, 3],
            "decision": "Preserve initial draft: supported reading leakage, missing direct word guards, unclear wording and uncompleted visual evidence prevent author acceptance.",
        },
        {
            "round": 1, "draft": "7d79a87f7ed74b58", "dimension": "Correctness",
            "edit": "Replace 麻's curated 摩 option with the visually relevant Starter card 木.",
            "scores": [3, 4.5, 3, 4.5, 4.5, 4.5, 3, 4.5, 4.5, 3],
            "decision": "Keep: two focused failures become green; supported reading pools no longer offer the excluded お reading. Separate label hypotheses remain open.",
            "evidence": ["b201-curation-red.txt", "b201-curation-labels-green.txt", "b201-padding-probe.json"],
        },
        {
            "round": 2, "draft": version, "dimension": "Correctness and readability",
            "edit": "Add thirteen supported direct word guards, point 麗's note to its reading table, use explicit willpower in 魂, and replace 麻酔's undefined magic-sleep warning with the two exact spelling dispositions.",
            "scores": [4.5, 4.5, 4.5, 4.5, 4.5, 4.5, 3, 4.5, 4.5, 3],
            "decision": "Keep: thirty-nine focused Python failing subtests become green; native replay of the actual previous draft gives 56 summarized failures versus zero. Preserve the earlier 27 native cases and all original evidence.",
            "evidence": ["b201-author-label-rulings.json", "b201-label-guards-red.txt",
                         "b201-label-guards-green.txt",
                         "b201-native-guards/red-incremental-labels/report.json",
                         "b201-native-guards/green-labels/report.json"],
        },
        {
            "round": 3, "draft": version, "dimension": "Scannability and consistency",
            "edit": "Verification only; no fabricated layout repair.",
            "scores": [4.5] * 10,
            "decision": "Retain: all 23 readability checks pass. Initial 23 paired articles/12 table edges were inspected; five changed pairs and their edge sheet were freshly inspected after correction. The other eighteen raw bodies and rendered GFM bodies are identical.",
            "evidence": [f"b201-readability-{version}.json", "b201-render-labels/results.json",
                         "b201-scroll-labels/results.json", "b201-final-author-delta.json"],
        },
    ],
    "dimensionEvidence": [
        "Frozen metadata, complete applicable families, sense-local source restrictions, direct option guards and exact-base diagnostics are retained. Independent linguistic review remains required.",
        "Titles and first paragraphs identify usable senses; source-only readings are explained as recognition rather than ordinary quiz production.",
        "Whole-article readability passes; unfamiliar examples have kana and translations. The corrected notes no longer rely on a wrong location or an undefined historical label.",
        "Canonical kanji and word section order is preserved; reading rows precede usage notes.",
        "Every new word has a usable sentence and English translation; variants and kana allocation have explicit limits.",
        "All thirteen frozen readings are retained. Eight selected rows have linked verified examples; five source-only rows give qualifications rather than silently dropping readings.",
        "Headings and tables remain readable at 1280 and 390 CSS pixels; all twelve rightmost table columns are reachable by the recorded horizontal-wheel operation.",
        "No unnecessary new constituents or duplicate identity for 上がる, 御霊 or きれい. Source-only alternatives remain bounded.",
        "Pinned inputs, stable identities, generated strokes and manifest, and preserved original captures distinguish source facts from later corrections.",
        "Links and headings pass current validation; rows retain their own kana and qualifications. Browser evidence is not native accessibility acceptance.",
    ],
    "finalLabelInspection": {
        "originalLabelsRead": 2889, "originalReversePairsRead": 903,
        "finalLabels": 2911, "finalReversePairs": 900,
        "addedUnionLabelsRead": 23, "removedUnionLabel": "熱する",
        "newTargetsGainModeledOrOutsideTierLabels": False,
        "newSampledLabelsAlreadyInInspectedTiers": {
            "沸騰": ["小便", "猶予"], "高騰": ["陳列"], "魂": ["帆"],
        },
        "result": "No additional overlap established. New union labels arise from the nine added old-counterpart target scopes, not a new modeled label for a B201 word. The displayed four new samples denote urination, deferment, display and a boat sail, not the respective target senses.",
        "limits": "Finite draws and a cutoff approximation, not exhaustive future pools or every unrelated secondary sense.",
    },
    "render": delta["renderInspection"],
    "stopped": "Author target met after two retained teaching revisions and one verification-only round.",
    "remainingGates": [
        "Signed candidate and exact committed packages", "Three serial blind independent facets and reconciliation",
        "Exact public CI/delivery verification and durable receipt",
    ],
    "limits": [
        "Author scoring only, not independent review or publication approval.",
        "No native-speaker, installed Android, phone, font, touch-discoverability or accessibility acceptance.",
        "Raw legacy lint remains 13 errors/33 warnings; exact-base comparison explains eight new obsolete-schema errors and two verified aliases, with old five errors/31 warnings unchanged.",
        "Seven latent reading cases remain explicit. No arbitrary-pool safety claim.",
    ],
}
last = 0
for row in record["rounds"]:
    row["average"] = round(sum(row["scores"]) / 10, 3)
    assert row["average"] > last
    last = row["average"]
record["evidenceHashes"] = {
    name: hashlib.sha256((F / name).read_bytes()).hexdigest()
    for name in sorted({name for row in record["rounds"] for name in row.get("evidence", [])})
}
out = F / "b201-document-rounds.json"
assert not out.exists()
out.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8")
print(json.dumps({"averages": [row["average"] for row in record["rounds"]],
                  "finalMinimum": min(record["rounds"][-1]["scores"]),
                  "retainedTeachingRevisions": 2, "independentReviewPending": True}))
