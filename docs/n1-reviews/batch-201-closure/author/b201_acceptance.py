"""Bind B201 adjudication to the completed reviews and their immutable receipts."""
import hashlib
import json
import subprocess
from datetime import datetime
from pathlib import Path

F = Path(__file__).parent
sha = lambda raw: hashlib.sha256(raw).hexdigest()
load = lambda path: json.loads(path.read_bytes())
initial = "39c357fdff8467546d66eb18c2460b8c25e2408a"
final = "8097368be793bcc5cae0c26b7385e04311cdb265"
base = "20a0dc460f0ec0c8fcc42fc3c99fa2508023edc3"
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == final
assert not subprocess.check_output(["git", "status", "--porcelain"]).strip()
facets = {
    "correctness": {
        "model": "claude-opus-5.5", "initial": 23, "confirmation": 18,
        "initialUsage": 23, "confirmationUsage": 18,
        "initialSupplement": "9b8dc269c570",
        "confirmationSupplement": "3ba56142751cc2c44002c0763170bbd11e279b759c57f3552cc2dcee364b0806",
    },
    "consistency": {
        "model": "gpt-6.1-sol", "initial": 127, "confirmation": 45,
        "initialUsage": 125, "confirmationUsage": 45,
        "initialSupplement": "447d95aa0900dadb8e56b3c8d7b5867c48ba84f4ee6dcc8b7a0ecb43d03cac7d",
        "confirmationSupplement": "43bb656d1daebc7f117fb444523763c5bfbfd03a2e58a581c48541638606643a",
    },
    "comprehensibility": {
        "model": "gemini-4-neon", "initial": 45, "confirmation": 18,
        "initialUsage": 45, "confirmationUsage": 18,
        "initialSupplement": "6419143759beb744c1d8de4cf788cce67e479182d325eea2742cb4505385f6d0",
        "confirmationSupplement": "9578aa04f3fd83c441a5db714be50ca499b3f20166fa5197ad98c91260d80f98",
    },
}
receipts, counts, usage_counts, turns, calls = {}, {}, {}, [], []
for facet, config in facets.items():
    receipts[facet], counts[facet], usage_counts[facet] = {}, {}, {}
    for stage, folder, snapshot in (
        ("initial", "b201-review-runs", initial),
        ("confirmation", "b201-confirmation-runs", final),
    ):
        path, = (F / folder).glob(facet + "-*-receipt.json")
        record = load(path)
        assert record["snapshot"] == snapshot and record["facet"] == facet
        assert record["requestedModel"] == record["selectedModel"] == config["model"]
        assert record["observedResponseModels"] == {config["model"]: config[stage]}
        initial_deviation = (facet, stage) == ("correctness", "initial")
        assert record["maxCallsPerResponse"] == (3 if initial_deviation else 1)
        assert len(record["overlappingCalls"]) == (4 if initial_deviation else 0)
        supplemental, = [
            item for item in (F / folder).glob(facet + "-supplement-*.json")
            if sha(item.read_bytes()).startswith(config[stage + "Supplement"])
        ]
        supplement = load(supplemental)
        assert supplement["originalReceiptSha256"] == sha(path.read_bytes())
        assert supplement["snapshot"] == snapshot
        assert supplement["responseModels"] == record["observedResponseModels"]
        assert supplement["usageModels"] == {config["model"]: config[stage + "Usage"]}
        assert not supplement["remainingRequiredCommonGaps"]
        assert len(record["reports"]) == (2 if (facet, stage) == ("correctness", "confirmation") else 1)
        for number, report in enumerate(record["reports"], 1):
            report_path = path.parent / f"{facet}-report-{number}.md"
            assert sha(report_path.read_bytes()) == report["sha256"]
        receipts[facet][stage] = {
            "path": path.relative_to(F).as_posix(), "sha256": sha(path.read_bytes()),
            "supplement": supplemental.relative_to(F).as_posix(),
            "supplementSha256": sha(supplemental.read_bytes()),
        }
        counts[facet][stage] = config[stage]
        usage_counts[facet][stage] = config[stage + "Usage"]
        for row in supplement["activeTurnIntervals"]:
            turns.append((datetime.fromisoformat(row["start"]),
                          datetime.fromisoformat(row["end"]), record["sessionId"]))
        for row in record["timings"]:
            calls.append((datetime.fromisoformat(row["start"]),
                          datetime.fromisoformat(row["end"]), record["sessionId"]))
        if facet == "comprehensibility":
            dossier = "b201-render-dossier-labels" if stage == "initial" else "b201-render-dossier-review-final"
            prefix = "dossier/" if stage == "initial" else "semantic/"
            binding = load(F / dossier / "inventory.json")
            expected_images = {prefix + row["file"]: row["sha256"] for row in binding["records"]}
            actual_images = {row["source"]: row["sha256"]
                             for row in record["views"] if row.get("image")}
            assert len(expected_images) == (26 if stage == "initial" else 7)
            assert actual_images == expected_images

for intervals in (turns, calls):
    active = []
    for start, end, session in sorted(intervals):
        assert end >= start
        active = [row for row in active if row[1] > start]
        assert all(row[2] == session for row in active), ("Cross-reviewer overlap", session)
        active.append((start, end, session))

record = {
    "schemaVersion": 1, "batch": 201, "baseCommit": base,
    "initialSnapshot": initial, "snapshot": final, "contentVersion": "53b2f55f4b9cc825",
    "reviewsAccepted": list(facets), "receipts": receipts, "responseCounts": counts,
    "usageCounts": usage_counts, "actionableOpenFindings": [], "pendingReportClarifications": [],
    "verdicts": {
        "correctness": {
            "assignedFacet": "CLEAN", "scopedCoverage": "CLEAN",
            "scope": "Initial 13 new and ten retained articles plus all eight corrected articles, 14 complete applicable families, seven counterparts and supplied headed source evidence. Initial comparison/source limits remain; source addendum expands the first confirmation's explicitly incomplete source reads.",
        },
        "consistency": {
            "assignedFacet": "CLEAN", "scopedCoverage": "CLEAN",
            "scope": "Initial 23 articles, 71 families, 113 baseline cards, 2911 labels and 33 vectors; revised eight articles, 14 families, seven counterparts, 1854-label two-role projection, corrected guards/choices and inspected native/Python projections. No reread of omitted giant raw arrays or recertification of old-corpus semantics.",
        },
        "comprehensibility": {
            "assignedFacet": "CLEAN", "scopedCoverage": "CLEAN",
            "scope": "Initial complete 23 articles, all 23 desktop/mobile pairs and 12 table edges; revised eight articles, five fresh desktop/mobile pairs and all five right edges. No dictionary or quiz-safety takeover.",
        },
    },
    "findings": [
        {
            "id": "tou-financial-spelling", "report": "correctness initial F1",
            "severity": "minor", "disposition": "resolved",
            "evidence": "JMdict1352290 sense6 explicitly permits occasional financial 騰る. Revised 騰 recognizes both 騰がる/あがる and financial 騰る/あがる, allocates the written sounds exactly, and distinguishes のぼる. The reader-facing source-dot prohibition was removed without changing frozen or quiz readings.",
        },
        {
            "id": "futtou-exact-collocation", "report": "correctness initial F2",
            "originalSeverity": "unverified, possible minor", "disposition": "withdrawn",
            "evidence": "Headed Digital Daijisenふっとう sense3 explicitly attests 株価が沸騰する; JMdict1501720 sense3 supplies soaring prices. Original inspection line7 and canonical re-fetch settle the exact example without any word-body rewrite. Frequency/defaultness versus 高騰 remains unmeasured and is not claimed.",
        },
        {
            "id": "reikon-akuryo", "report": "consistency initial F1",
            "severity": "moderate", "disposition": "resolved",
            "evidence": "Direct 霊魂/悪霊 guard protects the broader soul/spiritual-entity label for an evil-spirit target. Full1575820/1557790 and actual counterpart, current native roles/directions and Python third-target evidence support it. Reverse projection removes the original row.",
        },
        {
            "id": "tamashii-oni", "report": "consistency initial F2",
            "severity": "minor", "disposition": "resolved",
            "evidence": "Direct 魂/鬼 guard reflects 鬼's documented dead-person-spirit sense. 魂's curated choices are separately checked 塊/醜/雲, with no excluded choice backfilled. Original exposure was a bounded partial-pool model, not an observed phone or supported-stack defect.",
        },
        {
            "id": "rei-ka", "report": "consistency initial F3",
            "severity": "minor", "disposition": "resolved",
            "evidence": "Direct 麗/佳 guard protects the shared ordinary beauty meaning; existing 美/華 guards are not transitive. Actual 佳 card, headed Daijisen sense and bounded target/third-target models support the narrow repair.",
        },
        {
            "id": "futtou-fermentation-label", "report": "consistency initial F4",
            "originalSeverity": "unverified, potential moderate", "disposition": "resolved",
            "evidence": "Complete1501720/1477450, actual 発酵 and headed Kenkyusha distinguish figurative English fermentation from biological 発酵. The direct 沸騰/発酵 guard conservatively protects an ambiguous displayed English label; Japanese biological synonymy is not substantiated or taught. Both-role/third-target evidence and the exact label-tier removal confirm the correction.",
        },
        {
            "id": "rei-learner-jargon", "report": "comprehensibility initial F1",
            "severity": "moderate", "disposition": "resolved",
            "evidence": "麗 now explains recognition versus practice in plain English and explicitly avoids inferring rarity. Fresh paired and right-edge captures were inspected.",
        },
        {
            "id": "asa-learner-jargon", "report": "comprehensibility initial F2",
            "severity": "moderate", "disposition": "resolved",
            "evidence": "麻 explains long マー/source マア without spec2/batch/frozen-metadata jargon; additional readings remain recognition-only and しびれる is glossed. Fresh paired and right-edge captures were inspected.",
        },
        {
            "id": "tou-lookup-wording", "report": "comprehensibility initial F3",
            "severity": "minor", "disposition": "resolved",
            "evidence": "Written sound allocations and dictionary-search-only spelling are explicit. The reviewer's proposed ban on 騰る/あがる was withdrawn, not implemented; source-backed clarification overlaps the correctness repair rather than representing an independent discovery.",
        },
        {
            "id": "zui-nazuki-gloss", "report": "comprehensibility initial F4",
            "severity": "minor", "disposition": "resolved",
            "evidence": "髄 replaces frozen-list jargon and glosses archaic なずき as brain/skull/head, consistent with2665990; ordinary 脳/のう remains separate.",
        },
        {
            "id": "author-follow-through-guards", "disposition": "resolved",
            "origin": "Writer follow-through, not separate reviewer findings",
            "evidence": "魂/悪霊 needs its own direct word guard; 魂/魅 needs a direct kanji guard and removal from curated distractors. Complete counterparts, exact headed spirit senses and current both-role/third-target evidence were confirmed by the consistency reviewer.",
        },
        {
            "id": "rare-common-word-heading", "report": "correctness optional O1",
            "disposition": "resolved",
            "evidence": "Rare 騰がる is removed from Common words while remaining in recognition guidance.",
        },
        {
            "id": "remaining-polish", "disposition": "optional",
            "reports": ["correctness optional O2/O3", "comprehensibility optional notes"],
            "evidence": "Extra figurative examples, the unverified 魂消る suggestion, inherited 沸 reading-row linkage/酔 entry IDs and source-image wording remain optional. No unsupported example was added to meet a finding quota.",
        },
    ],
    "execution": {
        "initialCorrectnessMaxCallsPerResponse": 3,
        "initialCorrectnessOverlappingCalls": 4,
        "otherInitialAndAllConfirmationMaxCallsPerResponse": 1,
        "otherInitialAndAllConfirmationOverlappingCalls": 0,
        "crossReviewerToolOverlap": False, "crossReviewerActiveTurnOverlap": False,
        "responseAndUsageModelFamiliesAgree": True,
        "responseAndUsageEventCountsAlwaysEqual": False,
        "usageCountLimit": "Initial GPT records contain127 response and125 usage events. The observed model family agrees, but no one-to-one event mapping or complete billing accounting is inferred. All other recorded stage counts agree.",
        "separateDispatchModelExposed": False,
        "sourceDelivery": "Initial view-only receipts and supplements remain intact; confirmation suffixes are bound to their original immutable prefixes. Required deliveries and exact visual-source hashes are verified, not comprehension.",
        "processDeviation": "The original correctness run violated the serial-tool request with four overlaps. Later one-call-per-response confirmations do not erase or retroactively comply with that initial deviation. Reviewer sessions never overlap one another.",
        "limits": "Initial reviewers were blind; same-reviewer follow-ups retained only their own reports. Distinct facets are not a model benchmark. Source delivery and runtime model fields do not prove linguistic correctness.",
    },
    "coverageClarifications": [
        "The first correctness confirmation did not read the additional complete families/counterparts; its preserved addendum supplies those bounded reads and leaves dispositions unchanged. It did not independently verify inventory hashes or fetch external sources.",
        "All eight changed articles are in each confirmation sample. Five bodies changed; three word edits are header-only. The other15 raw articles and18 bodies remain unchanged, not freshly re-reviewed in every facet.",
        "The consistency review inspects compact full-field projections and local label IDs, not the omitted giant raw files. The original25 actual-base rows and71 families remain bound unchanged; two new roles and five canonical families are distinct additions to evidence.",
        "The supplied native RED43 envelope is be0fd66628d1ec5f while its word input equals the initially reviewed word input. Earlier27-case counterfactual,40-case preceding-draft and intermediate43-case GREEN results remain separate.",
        "Initial/final raw lint diagnostics are the same complete line multiset with different ordering, not byte-identical logs. Both originals are archived.",
        "Author inspection totals197 families/125 baseline articles and76 canonical batch families are different quantities, not reviewer-read counts.",
    ],
    "limits": [
        "CLEAN means no actionable defect or consequential unresolved claim established in the inspected scope, not exhaustive correctness.",
        "Raw legacy lint remains13 errors/33 warnings; baseline/schema/alias reconciliation is not a raw pass.",
        "Seven latent reading-pool cases remain. Finite native/Python draws, modeled cutoff tiers and source hashes do not guarantee arbitrary/custom pools or future clients.",
        "Existing broad spirit labels, 発酵/醸造 and inherited 沸く/沸かす observations are not newly certified or introduced B201 defects.1854 label reads are not1854 complete card/dictionary reviews.",
        "The overwritten initial raw meaning JSON was reconstructed byte-exact to its frozen hash; it was not continuously preserved. Original packets/reports were untouched. Caption-only rerun and failed-wrapper/completed-calculation boundaries remain explicit.",
        "No native-speaker, installed Android/handset/native-font/touch/accessibility, Room/Compose or production-import certification. Android#147 follows final N1 coverage.",
        "Public signatures, exact CI, immutable ZIP and anonymous indexed-package verification remain separate pending publication gates.",
    ],
    "runtimePublished": False,
}
out = F / "b201-acceptance.json"
assert not out.exists()
out.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({
    "snapshot": final, "acceptedFacets": list(facets), "responseCounts": counts,
    "usageCounts": usage_counts, "crossReviewerOverlap": False,
    "initialCorrectnessToolOverlaps": 4, "actionableOpenFindings": 0, "runtimePublished": False,
}))
