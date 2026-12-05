"""Bind B200 adjudication to completed initial reviews and same-reviewer confirmations."""
import hashlib
import json
import subprocess
from datetime import datetime
from pathlib import Path

F = Path(__file__).parent
sha = lambda raw: hashlib.sha256(raw).hexdigest()
load = lambda path: json.loads(path.read_bytes())
initial = "98790369cb1f6a32d6b6d3f6b303dcd237744721"
final = "d303aac85af3c4d2481f60c7b2f8ac346e4b14e9"
base = "07b940e6fa74080a213b242ed3933f0698a1aae4"
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == final
assert not subprocess.check_output(["git", "status", "--porcelain"]).strip()
facets = {
    "correctness": {
        "model": "claude-opus-5.5", "initial": 29, "confirmation": 14,
        "initialSupplement": "72af60dc80fcf87e0097120b176dc25d7ebf5539776d6a94d54c586b5970335f",
        "confirmationSupplement": "cbd1520c7fee3366a4f0252caad174d87a324d13bf0cc41945affd88c33fb1e5",
    },
    "consistency": {
        "model": "gpt-6.2-sol", "initial": 50, "confirmation": 23,
        "initialSupplement": "5bdf76713edfdde99d37afc159597cf1638204e875104e3ab282016bd42bc10d",
        "confirmationSupplement": "24fec224fd2c83ee0aaf8624165a3f35d9eb1154c09d1edbbf4bedb46cfad2fa",
    },
    "comprehensibility": {
        "model": "gemini-4-neon", "initial": 66, "confirmation": 16,
        "initialSupplement": "679de288fe48cee7a7f48eba33cc2ca321c795d579fd2771527fa4d30d8a1331",
        "confirmationSupplement": "6305a07cc4ea08945f1829d50b031f7ab20df1a1615398ca255845b13e09f884",
    },
}
receipts, counts, turns, calls = {}, {}, [], []
for facet, config in facets.items():
    receipts[facet], counts[facet] = {}, {}
    for stage, folder, snapshot in (
        ("initial", "b200-review-runs", initial),
        ("confirmation", "b200-confirmation-runs", final),
    ):
        path, = (F / folder).glob(facet + "-*-receipt.json")
        record = load(path)
        assert record["snapshot"] == snapshot and record["facet"] == facet
        assert record["requestedModel"] == record["selectedModel"] == config["model"]
        assert record["observedResponseModels"] == {config["model"]: config[stage]}
        assert record["maxCallsPerResponse"] == 1 and not record["overlappingCalls"]
        supplemental, = [
            item for item in (F / folder).glob(facet + "-supplement-*.json")
            if sha(item.read_bytes()) == config[stage + "Supplement"]
        ]
        supplement = load(supplemental)
        assert supplement["originalReceiptSha256"] == sha(path.read_bytes())
        assert supplement["snapshot"] == snapshot
        assert supplement["responseModels"] == supplement["usageModels"] == record["observedResponseModels"]
        assert not supplement["remainingRequiredCommonGaps"]
        expected_reports = 2 if (facet, stage) == ("consistency", "confirmation") else 1
        assert len(record["reports"]) == expected_reports
        for number, report in enumerate(record["reports"], 1):
            report_path = path.parent / f"{facet}-report-{number}.md"
            assert sha(report_path.read_bytes()) == report["sha256"]
        receipts[facet][stage] = {
            "path": path.relative_to(F).as_posix(), "sha256": sha(path.read_bytes()),
            "supplement": supplemental.relative_to(F).as_posix(),
            "supplementSha256": sha(supplemental.read_bytes()),
        }
        counts[facet][stage] = config[stage]
        for row in supplement["activeTurnIntervals"]:
            turns.append((datetime.fromisoformat(row["start"]),
                          datetime.fromisoformat(row["end"]), record["sessionId"]))
        for row in record["timings"]:
            calls.append((datetime.fromisoformat(row["start"]),
                          datetime.fromisoformat(row["end"]), record["sessionId"]))
        if (facet, stage) == ("consistency", "confirmation"):
            for name in ("供給.md", "families.xml"):
                payload = F / "b200-supply-confirm-d303aac85af3" / name
                assert any(row["source"] == "supply/" + name and row["first"] == 1
                           and row["matched"] == len(payload.read_text("utf-8").splitlines())
                           for row in record["views"])
                assert record["sourceSha256"]["supply/" + name] == sha(payload.read_bytes())
        if (facet, stage) == ("comprehensibility", "confirmation"):
            binding = load(F / "b200-confirm-d303aac85af3/render-binding-01.txt")
            expected_images = {"render/" + row["screenshot"]: row["screenshotSha256"]
                               for row in binding["captures"]}
            actual_images = {row["source"]: row["sha256"]
                             for row in record["views"] if row.get("image")}
            assert len(expected_images) == 8 and actual_images == expected_images

for intervals in (turns, calls):
    active = []
    for start, end, session in sorted(intervals):
        assert end >= start
        active = [row for row in active if row[1] > start]
        assert all(row[2] == session for row in active), ("Cross-reviewer overlap", session)
        active.append((start, end, session))

record = {
    "schemaVersion": 1, "batch": 200, "baseCommit": base,
    "initialSnapshot": initial, "snapshot": final, "contentVersion": "a3286ca81ba7537f",
    "reviewsAccepted": list(facets), "receipts": receipts, "responseCounts": counts,
    "actionableOpenFindings": [], "pendingReportClarifications": [],
    "verdicts": {
        "correctness": {
            "assignedFacet": "CLEAN", "scopedCoverage": "CLEAN",
            "scope": "Initial 26 new and 12 retained article sample plus all four corrected articles and their supplied complete relevant families. Original comparison/source-read limitations remain."
        },
        "consistency": {
            "assignedFacet": "CLEAN", "scopedCoverage": "CLEAN",
            "scope": "Original bounded mapping/reading/quiz sample, all 16 new-word modeled English-label tiers (the 419/173 tiers completed in confirmation), actual 33-case JVM and focused one-edge delta, and the narrow withdrawn supply hypothesis. Not exhaustive old-corpus or arbitrary-pool semantics."
        },
        "comprehensibility": {
            "assignedFacet": "CLEAN", "scopedCoverage": "CLEAN",
            "scope": "Original complete 38 articles, all 38 paired desktop/mobile images and five table-edge sheets; four corrected articles and all eight fresh images."
        },
    },
    "findings": [
        {
            "id": "kushi-spurring-label", "report": "consistency initial F1",
            "severity": "moderate", "disposition": "resolved",
            "evidence": "Direct 駆使/激励 edge, complete entries1244850/1253760 and exact English label. Actual33-case RED has64 partial co-presences plus2 full-pool hits, represented as6 failure records; final GREEN0. Focused Python delta adds no new modeled or sampled labels."
        },
        {
            "id": "kiga-famine-overlap", "report": "consistency initial F2",
            "severity": "minor", "disposition": "resolved",
            "evidence": "Explicit contextual famine translation while distinguishing hunger/starvation from shortage, supported by complete1224090/1591080 and the actual 飢饉 card. Title and direct guard preserved."
        },
        {
            "id": "ga-table-caveat", "report": "comprehensibility initial F1",
            "severity": "minor", "disposition": "resolved",
            "evidence": "The caveat explicitly names う.える in 餓える, matching the supplied Kanjipedia outside-table record without implying invalidity or rarity."
        },
        {
            "id": "hinpan-sense-wording", "report": "comprehensibility initial F2",
            "severity": "minor", "disposition": "resolved",
            "evidence": "Sense replaces semantic reading; complete1491050 and both fresh viewport captures support the narrow clarification."
        },
        {
            "id": "hanpu-supply-hypothesis", "report": "consistency confirmation reports1/2",
            "disposition": "withdrawn",
            "evidence": "Complete exact-base 供給 card and pinned1233630 distinguish making a resource available from the dissemination 頒布 names. Providing the same booklets is a broader scene paraphrase, not an established interchangeable quiz label. No exclusion or prose edit; no prohibition on printed-material objects inferred."
        },
        {
            "id": "koma-component-wording", "report": "correctness initial F1 and confirmation",
            "disposition": "optional", "originalSeverity": "low",
            "evidence": "拘 shares exact句, while釣 has勺. The unchanged statement that only駒 combines馬 and句 is true. More precise comparison wording remains optional rather than an unresolved defect."
        },
        {
            "id": "remaining-polish", "disposition": "optional",
            "reports": ["correctness optional notes", "comprehensibility optional notes"],
            "evidence": "Old-form區 phonetic already explained; no requirement to add須's extra Kanjipedia reading. Pipeline terminology and inherited hard wrapping remain nonblocking within the assigned learner scope."
        },
    ],
    "execution": {
        "allInitialAndConfirmationMaxCallsPerResponse": 1,
        "crossReviewerToolOverlap": False, "crossReviewerActiveTurnOverlap": False,
        "responseAndUsageModelsAgree": True, "separateDispatchModelExposed": False,
        "sourceDelivery": "View-only receipts remain intact. Exact shell/spooled-output supplements close their reported delivery gaps; the consistency shell preview alone is never credited.",
        "limits": "Model fields and delivered source extents are not proof of comprehension or linguistic correctness. Initial reviewers were blind; same-reviewer follow-ups retained their own reports and source context."
    },
    "coverageClarifications": [
        "The initial correctness reviewer read only the first15 lines of its own report during confirmation because the full report remained in its context; no full reread is claimed.",
        "Original101-pair Python proof, final33-case JVM matrix and17-target actual one-header delta are distinct. No current102-pair Python rerun is claimed.",
        "The initial two large English-label tiers were UNVERIFIED, not retroactively called complete. Their confirmation reads and the withdrawn supply hypothesis are retained.",
        "Initial author counts of272 distinct families and228 baseline articles are historical author inspections, not reviewer coverage or the size of the supplied comparison corpus.",
    ],
    "limits": [
        "CLEAN means no actionable defect established within the inspected scope, not exhaustive correctness.",
        "Raw legacy lint remains22 errors/30 warnings. No raw pass is inferred from baseline/schema reconciliation.",
        "Five latent reading-exposure cases and the extra顧/み name-only one-holder case remain; supported production/Starter-padded/non-name one-holder counts are zero in the bounded models.",
        "No native-speaker, Android handset/native-font, touch, accessibility, Room/Compose or production-import certification.",
        "Old APKs ignore guards/curation; source ports, finite JVM draws and exact hashes do not certify arbitrary custom pools or every secondary sense.",
        "Original failed helper attempts, initial/intermediate proofs and limited source observations are preserved. Public signatures, CI, ZIP and indexed-package verification remain separate pending publication gates.",
    ],
    "runtimePublished": False,
}
out = F / "b200-acceptance.json"
assert not out.exists()
out.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"snapshot": final, "acceptedFacets": list(facets),
                  "responseCounts": counts, "crossReviewerOverlap": False,
                  "actionableOpenFindings": 0, "runtimePublished": False}))
