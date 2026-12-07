"""Bind the writer's reconciliation to the actual eight completed review segments."""
from pathlib import Path
from collections import Counter
from datetime import datetime
import hashlib
import json
import subprocess

F, ROOT = Path(__file__).parent, Path.cwd()
INITIAL = "fa197b9370bb546a22e550997e9005304c63e038"
FIRST = "1c4b43ec20bf4cf672aff57f9086c703fcd7511e"
FINAL = "905d3f665706fcb7c2172ce1d04af9e6022f32f0"
BASE = "b92566a40be1f223926e4826bd22bdc2ac0b3c2a"
sha = lambda raw: hashlib.sha256(raw).hexdigest()
load = lambda path: json.loads(path.read_bytes())
git = lambda *args: subprocess.check_output(
    ["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false", *args], cwd=ROOT)
assert git("rev-parse", "HEAD").decode().strip() == FINAL
assert git("rev-parse", "origin/main").decode().strip() == BASE and not git("status", "--porcelain")
manifest_raw = git("show", FINAL + ":manifest.json")
manifest = json.loads(manifest_raw)
assert manifest["contentVersion"] == "0e65ad074e7a7033"
models = {"correctness": "claude-opus-5.5", "consistency": "gpt-6.2-sol", "comprehensibility": "gemini-4-neon"}
families = {"correctness": "Anthropic", "consistency": "OpenAI", "comprehensibility": "Google"}
stages = {
    "correctness": ("initial", "confirmation-v1", "confirmation-final"),
    "consistency": ("initial", "adjudication", "confirmation-final"),
    "comprehensibility": ("initial", "confirmation-final"),
}
receipts, responses, usages, intervals, image_requests = {}, {}, {}, [], {}
for facet, names in stages.items():
    receipts[facet], responses[facet], usages[facet], image_requests[facet] = {}, {}, {}, {}
    for stage in names:
        path = F / "b208-review-runs" / facet / stage / "receipt.json"
        record = load(path)
        expected = FINAL if stage == "confirmation-final" else FIRST if stage == "confirmation-v1" else INITIAL
        assert record["snapshot"] == expected and record["facet"] == facet
        assert record["maxCallsPerResponse"] == 1 and not record["overlappingCalls"] and not record["batchWrapperCalls"]
        assert record["singleVerifiedFamily"] and record["families"] == [families[facet]]
        log = (F.parent.parent / record["sessionId"] / "events.jsonl").read_bytes()
        offset = record["priorEventPrefixBytes"]
        segment = log[offset:offset + record["eventBytes"]]
        assert sha(segment) == record["eventSha256"]
        assert sha(log[:record["cumulativeEventPrefixBytes"]]) == record["cumulativeEventPrefixSha256"]
        events = [json.loads(line) for line in segment.splitlines() if line.strip()]
        actual = dict(Counter(e["data"].get("model") for e in events if e["type"] == "assistant.message"))
        usage = dict(Counter(e["data"]["usage"].get("model") for e in events if e["type"] == "session.usage_record"))
        assert actual == record["observedResponseModels"] and usage == record["observedUsageModels"]
        assert set(actual) == set(usage) == {models[facet]}
        assert actual[models[facet]] > 0 and usage[models[facet]] > 0
        starts = [e["timestamp"] for e in events if e["type"] == "assistant.turn_start"]
        ends = [e["timestamp"] for e in events if e["type"] == "assistant.turn_end"]
        assert starts and ends
        intervals.append({"facet": facet, "stage": stage, "sessionId": record["sessionId"],
                          "start": min(starts), "end": max(ends)})
        refs = {"path": path.relative_to(F).as_posix(), "sha256": sha(path.read_bytes())}
        if stage in ("initial", "confirmation-final") and record["commonMissing"]:
            supplement_path = path.parent / "shell-delivery.json"
            supplement = load(supplement_path)
            assert supplement["receiptSha256"] == refs["sha256"]
            assert not supplement["commonMissingAfterShellSupplement"]
            refs.update(delivery=supplement_path.relative_to(F).as_posix(),
                        deliverySha256=sha(supplement_path.read_bytes()))
        assert record["reports"]
        for number, item in enumerate(record["reports"], 1):
            assert sha((path.parent / f"report-{number}.md").read_bytes()) == item["sha256"]
        receipts[facet][stage] = refs
        responses[facet][stage], usages[facet][stage] = actual[models[facet]], usage[models[facet]]
        image_requests[facet][stage] = [row for row in record["views"] if row.get("imageRequest")]
intervals.sort(key=lambda row: row["start"])
assert len(intervals) == 8
for before, after in zip(intervals, intervals[1:]):
    assert datetime.fromisoformat(before["end"]) <= datetime.fromisoformat(after["start"]), (before, after)
assert responses["consistency"]["initial"] == 56 and usages["consistency"]["initial"] == 54
c3_final = load(F / "b208-review-runs" / "comprehensibility" / "confirmation-final" / "receipt.json")
assert len(c3_final["completeTextFiles"]) == 17 and not c3_final["partialTextFiles"]
assert len(image_requests["comprehensibility"]["confirmation-final"]) == 23
archive = load(F / "b208-manifest-905d3f665706.json")
assert archive["verifiedRuntimeHashes"] == 11357
assert (archive["addedRuntimePaths"], archive["modifiedRuntimePaths"], archive["removedRuntimePaths"]) == (18, 9, 0)
assert all(row["exitCode"] == 0 for row in load(F / "b208-freeze-gates-glyph-v1" / "results.json").values())
binding = load(F / "b208-confirmation-905d3f665706" / "article-bindings.json")
assert len(binding) == 21 and sum(row["changed"] for row in binding.values()) == 13
retained = {f"kanji/{c}.md" for c in "位俊包報屋広文質"} | {"words/俊足.md"}
verdicts = []
for article, row in binding.items():
    raw = git("show", FINAL + ":" + article)
    assert sha(raw) == row["currentSha256"]
    assert sha(raw.replace(b"\r\n", b"\n")) == manifest["files"][article]
    if not row["changed"]:
        assert raw == git("show", INITIAL + ":" + article)
    verdicts.append({
        "article": article, "runtimeSha256": manifest["files"][article],
        "correctness": "CLEAN", "consistencyQuizSafety": "CLEAN",
        "comprehensibility": "CLEAN", "scopedCoverage": "CLEAN",
        "scope": "retained delta and batch interactions" if article in retained else "complete new article",
        "reviewBasis": (
            "Eight unchanged bodies carry initial scoped verdicts, not fresh rereads."
            if not row["changed"] else
            "Original reviewers confirmed their assigned facets. C1 read first-correction bodies at1c4b43ec and the two glyph passages at905d3f665706; C2/C3 reviewed the consolidated corrected bodies."
        ),
    })

def finding(id, severity, facet, article, lines, claim, change, evidence, confidence="High"):
    return {"id": id, "severity": severity, "facet": facet, "article": article,
            "initialLines": lines, "claim": claim, "change": change, "evidence": evidence,
            "confidence": confidence, "disposition": "resolved"}


findings = [
    finding("C1-F1", "Minor", "correctness and scoped coverage", "words/文質彬彬.md", [16, 26, 40],
            "The substance interpretation was called essential despite the cited simplicity sense; the coupled 彬 explanation also omitted it.",
            "Teach refinement/substance and refinement/plain simplicity in both articles without presenting either as exclusive.",
            "Complete1622220 sense2 and freshly inspected Nikkoku/four-character dictionary sections; C1 first confirmation resolves it and the other facets confirm the consistent teaching."),
    finding("C2-F1", "Medium", "quiz safety", "words/巽位.md", [4, 8, 25, 29],
            "The Type prompt also fit 辰巳 or 巽 readたつみ.",
            "Specify the traditional on-reading compound and explain ソン + イ; no invented alternate card.",
            "2842460/1581580 and the final31-input Type witness distinguish the genuine reading-class prompt from merely observing Wrong."),
    finding("C2-F2", "Minor", "quiz consistency", "words/庄屋.md", [4, 9, 16, 30, 32],
            "The headman title omitted the taught regional distinction and left it to a spelling cue.",
            "Add especially Kansai and retain Start with庄 only for the alternate spelling issue.",
            "1349360/1752170; final Type controls retain the primary answer and do not deny legitimate 名主/荘屋 usage."),
    finding("C2-F3", "Medium", "kanji meaning", "kanji/彬.md", [3, 15, 24],
            "The literal refined overlap with retained粋 was unguarded.",
            "Add only the direct 彬/粋 guard.",
            "1372410/2848938, complete retained teaching and actual native symmetric endpoint/neutral-target witnesses; transitive neighbors do not establish this pair."),
    finding("C2-F4", "Minor", "kanji meaning", "kanji/庄.md", [3, 14, 22, 35],
            "Retained館 teaches theやかた manor branch, making the unguarded manor label defensible.",
            "Add only the direct 庄/館 guard.",
            "Full retained館 body and actual endpoint/neutral-target native witnesses; initial reduced-pool failure is retained.",
            "Moderate in the narrower literary/rural overlap; high in the witnessed guard effect"),
    finding("C2-F5", "Minor", "kanji meaning", "kanji/弘.md", [3, 15, 24],
            "The spreading/distribution branch of布 overlaps the literal spread-widely label.",
            "Add only the direct 弘/布 guard.",
            "Retained布/頒布 and1482000, with native tests of both endpoints and distractor co-occurrence.",
            "Moderate-high in the semantic overlap; high in the witnessed guard effect"),
    finding("C2-F6", "Medium", "Type quiz safety", "words/俊彦.md", [4, 9, 30, 34],
            "An ending-character cue did not justify rejecting俊足's documented gifted-person sense for the gifted-man prompt.",
            "Use gifted or accomplished man, retain rarity in teaching, remove the cue and accept exact俊足 only one-way; explain both articles and the駿足 restriction.",
            "Complete1340940/1882280, bounded publisher adjudication and original C2 adjudication/final confirmation. Actual grade changes are only俊足→Alternative andしゅんそく→KanaOnly matched俊足. Reverse runner and駿足 controls stayWrong.",
            "High after source adjudication; initially unresolved applicability, not initially a proved defect"),
    finding("C2-F7", "Minor", "word meaning and prompt scope", "words/広報.md", [4, 9, 15, 22, 37, 44],
            "The municipal bulletin branch overlaps the retained posted-notice label; the initial evidence left this undecided.",
            "Use public-relations work, keep bulletin teaching and the弘報 spelling cue, link the掲示 distinction and add only the direct choice guard.",
            "Complete1250620/1593040 and original C2 adjudication; guarded pairs witnessed in both directions. No広報/掲示 Type alternative.",
            "High after bounded source/label adjudication; initial context overlap alone was insufficient"),
    finding("C3-F2", "Minor", "comprehensibility", "kanji/巽.md", [46],
            "Not safe meaning contrasts was quiz-author jargon and the linked comparison characters had no English glosses.",
            "Explain the wind/yield/reverence overlaps in learner-facing language without implying word-level interchangeability.",
            "Current complete passage and mobile/table-edge rendering; original reviewer confirmation."),
    finding("C3-F3", "Minor", "comprehensibility", "kanji/彦.md", [37],
            "Nikkoku was undefined in彦 and文質彬彬, disconnected from the cited dictionary name.",
            "Expand Nihon Kokugo Daijiten in both articles.",
            "Complete revised bodies and original reviewer confirmation; one shared terminology defect across two passages."),
    finding("C1-F2", "Minor", "correctness; correction regression", "kanji/巴.md", [44],
            "The first correction at1c4b43ec introduced a closed巳 interior claim for modern Japanese包; retained包 had the same coupled mnemonic issue.",
            "Restore the qualified usual-modern-Japanese己-like comparison, say起 also contains己, and correct the retained mnemonic with a precise official-table citation.",
            "Official2010 Joyo PDF p140 glyph inspected by writer and reviewers, corroborating native stroke geometry, and the same-font preview. C1 final confirmation raises confidence and resolves the introduced regression."),
]
acceptance = {
    "schemaVersion": 1, "batch": 208, "initialSnapshot": INITIAL, "firstCorrectionSnapshot": FIRST,
    "snapshot": FINAL, "integratedSnapshot": FINAL, "baseCommit": BASE, "selectionBase": BASE,
    "manifestSha256": sha(manifest_raw), "contentVersion": manifest["contentVersion"],
    "reviewsAccepted": list(models), "actionableOpenFindings": [], "pendingReportClarifications": [],
    "articleVerdicts": verdicts, "receipts": receipts, "actualResponseAndUsageModels": models,
    "modelFamilies": families, "responseCounts": responses, "usageCounts": usages,
    "execution": {
        "reviewIntervals": intervals, "overlappingReviewIntervals": [],
        "maxDirectCallsPerResponse": 1, "overlappingToolCalls": [], "parallelWrapperCalls": [],
        "handoffs": "App idle was observed before each next reviewer; idle CLI processes are not claimed physically terminated.",
        "provenanceLimit": "Response and usage families are verified separately. C2 initial has56 responses and54 usage records; no missing usage identity or hidden provider model is invented.",
        "deliveryLimit": "Exact direct-view and successful-shell delivery are lower bounds, not comprehension. C1's first confirmation omissions remain recorded and were closed later, not retroactively credited. The C2 adjudication was a distinct four-family task, not a reread of the initial shared packet.",
    },
    "findings": findings,
    "reviewCorrections": [
        {"id": "C3-F1", "disposition": "withdrawn",
         "evidence": "The original claim that the supplied Japanese包 image showed a closed巳 loop was mistaken. The initial己 comparison was supported. Original report, the mistaken first edit and old score penalty remain preserved with an additive erratum, not rewritten as a successful correction."},
        {"id": "C1-font-fallback-hypothesis", "disposition": "withdrawn",
         "evidence": "CDP identifies Yu Gothic in this local preview and the enlarged same-font image is open. C1 explicitly supersedes its fallback hypothesis; no Android or other-device font behavior follows."},
        {"id": "C1-five-carried-source-limits", "disposition": "resolved",
         "evidence": "C1's first confirmation freshly checked the山彦やまひこ attestation,弘/巴 formations,字通's differing彦 classification and弘報 rewriting link. The広報 side remains carried. Final confirmation read the12-family packet and omitted binding records; initial consequential limits are not hidden by the old CLEAN table."},
        {"id": "C3-final-text-arithmetic", "disposition": "resolved",
         "evidence": "Both final report artifacts say14 packet files while listing17. The exact direct-view receipt verifies all17 complete texts and23 image requests. This additive writer correction preserves both originals and changes no scoped verdict or image claim."},
    ],
    "optionalDispositions": [
        {"source": "C1", "topic": "広報する example and older/less-common弘報 wording", "disposition": "optional", "action": "Unapplied; no unsupported frequency claim or new model collocation is added."},
        {"source": "C1", "topic": "俊彦 rarity and untagged support", "disposition": "resolved", "action": "Sense-level rarity remains explicit; spelling/reading tags are not transferred. The recorded bounded support justification is not a frequency ranking."},
        {"source": "C2", "topic": "Authentic usage expansion and tomoe terminology polish", "disposition": "optional", "action": "Unapplied unless needed for an evidenced defect; no example or finding quota."},
        {"source": "C3", "topic": "Jitsū romanization, shorter source terminology and repeated bullet register labels", "disposition": "optional", "action": "Unapplied; required dictionary-name clarity was fixed without broad polish."},
        {"source": "C3 final", "topic": "Inlineしゅんげん after the俊彦 link on俊足", "disposition": "optional", "action": "Unapplied; the linked article supplies its reading. No scoped defect or additional edit is required."},
    ],
    "writerDiagnostics": [
        {"id": "unsafe-initial-meaning-pairs", "disposition": "resolved", "evidence": "The original reduced kanji witness recorded1152 failures for three omitted pairs; the word witness recorded768 for広報/掲示. Final direct-guard witnesses are clean within their exact scope. This is content repair, not an engine fix."},
        {"id": "withdrawn-yamabiko-word", "disposition": "resolved", "evidence": "The abandoned山彦 draft produced172 protectedやまひこ exposures in256 draws. The card is absent from the final runtime and retained山 is unchanged; the source-only attestation remains. This is not a reading-engine fix."},
        {"id": "review-induced-glyph-regression", "disposition": "resolved", "evidence": "Primary glyph and actual-font inspection overturned the proposed巳 edit. New包 scope is confined to the coupled mnemonic/citation; original reports and wrong intermediate candidate remain archived."},
    ],
    "verdictScopes": {
        "correctness": "All19 initial bodies, full supplied144-family packet and specified fresh publisher entries; no broad comparison/mechanical/image certification. First confirmation reads12 corrected bodies and resolves source limits but omits metadata records. Final reads the two glyph bodies,12 complete review families, missing metadata and five images;19 other bodies carry applicable prior verdicts.",
        "consistency": "All19 initial bodies and catalog metadata,29 full comparison bodies, selected complete families and actual source/harness paths; not all148 senses. Four-family adjudication followed by all13 corrected bodies and31 Type rows, targeted raw guard rows/hash checks and six source/article images. Eight initial bodies carry unchanged scoped verdicts; no fresh JVM execution by the reviewer.",
        "comprehensibility": "All19 initial bodies, six primary families, carried publisher observations and25 mobile/edge images; no initial desktop or full comparison certification. Final17 complete text files, including13 corrected bodies, plus23 inspected images (13 mobile full, seven edges, three source/probe);13 changed desktop and23 unchanged-body captures omitted. Exact coverage is preserved, not inferred from writer captures.",
    },
    "limits": [
        "CLEAN is scoped to the assigned facet and introduced retained passages, not exhaustive language, corpus or learner certification. Shared initial samples do not make disjoint facets a model benchmark.",
        "All eight review segments and their original reports are retained. Response/usage counts are separate; a launch label alone is not family verification. Exact returned text and image requests are not comprehension or pixel-exposure proof.",
        "C1's first confirmation omitted assigned records; later direct reads close the gap without rewriting that stage. C2's successful shell returns have an exact-text delivery supplement. Initial C3 read250 of1047 inventory lines plus a directory listing, not the whole inventory.",
        "Final native witnesses were run on dirty1c4b43ec, bound to CV0e65ad074e7a7033 and the exact full corpus, then matched to signed905d3f665706. They are not post-commit or whole-app runs.",
        "Real core drives kanji selectors and Type. Word selectors replay exact source fragments and11 fields with a six-value direction stand-in, not importer/Room/scheduler/UI. Finite cases do not establish arbitrary pools or exhaustive Type uniqueness.",
        "Final recorded reading draws:6464 kanji and1536 word, zero tracked failures. Meaning:65 kanji and25 word pairs, direct symmetric guards, partial/full and guard-removed controls. Guarded small pools may have three options; union-of-seeds output is not a single draw.",
        "All5824 words parse for31 Type cases. Only俊彦→俊足 Alternative and俊彦→しゅんそく KanaOnly matched俊足 change grading;29 grades remain. Four display hints do not alter grading. Actual native feedback wording for alternative credit and physical-device fit remain unverified.",
        "Supplemental non-frozen readings and reverse behavior retain their bounded port/source-join evidence, not new exhaustive native reverse execution. Full-pin source joins do not cover outside-pin attestations or recertify retained峰/ね.",
        "Legacy lint remains exit1 with13 errors/33 warnings: four pre-existing missing rows, six old structure-prefix assumptions and three old phonetic-key errors. Other diagnostic passes do not erase these limitations.",
        "Writer render custody covers56 images: six freshly inspected at the glyph round and50 carried for19 identical bodies. GFM/local CSS, official-source crops and font probes are not Android, phone or accessibility acceptance.",
        "The official PDF download/pin and page location are writer custody; reviewers' actual glyph observations are separate. No Chinese-font fallback was observed locally, and no device font repair was made.",
        "Signed local archive verifies11357 runtime hashes,18 additions/nine modifications/no removals; package and budget gates pass. Public exact-SHA CI, GitHub signatures/ZIP and uploaded packages remain separate gates.",
        "Accepted accounting is still1065/1228 additions,163 absent until verified publication. The six reviewed candidates are not yet delivered. Android issue147 and the overall N1 mission remain open.",
        "Private events/hidden reasoning, credentials, generated binaries, full proprietary publisher pages and the proprietary glyph image are not published. Evidence hashes establish custody, not independent review.",
    ],
}
target = F / "b208-acceptance.json"
assert not target.exists()
raw = (json.dumps(acceptance, ensure_ascii=False, indent=2) + "\n").encode()
target.write_bytes(raw)
print(json.dumps({"snapshot": FINAL, "articles": len(verdicts), "reviewSegments": len(intervals),
                  "responseCounts": responses, "usageCounts": usages, "findings": len(findings),
                  "sha256": sha(raw)}))
