"""Bind B207's writer reconciliation to the six completed review segments."""
import hashlib
import json
import re
import subprocess
from collections import Counter
from datetime import datetime
from pathlib import Path

F, ROOT = Path(__file__).parent, Path.cwd()
INITIAL = "832e38bf973109d7bbac23b803214bafc272ffe8"
REVIEWED = "f25e5cbbf4d61761a391f33ba0ed352b0312e817"
BASE = "b9228b49c381aa1ddbd9478e49e4d9996cbe5420"
sha = lambda raw: hashlib.sha256(raw).hexdigest()
load = lambda path: json.loads(path.read_bytes())
git = lambda *args: subprocess.check_output(
    ["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false", *args], cwd=ROOT)
assert git("rev-parse", "HEAD").decode().strip() == REVIEWED
assert git("rev-parse", "origin/main").decode().strip() == BASE
assert not git("status", "--porcelain")
manifest_raw = git("show", REVIEWED + ":manifest.json")
manifest = json.loads(manifest_raw)
assert manifest["contentVersion"] == "3a812523c47529f3"
models = {"correctness": "claude-opus-5.5", "consistency": "gpt-6.2-sol",
          "comprehensibility": "gemini-4-neon"}
families = {"correctness": "Anthropic", "consistency": "OpenAI", "comprehensibility": "Google"}
receipts, responses, usages, intervals, comparisons, image_requests = {}, {}, {}, [], {}, {}
packet = F / "b207-packet-832e38bf9731"
for facet, model in models.items():
    receipts[facet], responses[facet], usages[facet], image_requests[facet] = {}, {}, {}, {}
    for stage in ("initial", "confirmation"):
        path = F / "b207-review-runs" / facet / stage / "receipt.json"
        payload, record = path.read_bytes(), load(path)
        expected = INITIAL if stage == "initial" else REVIEWED
        assert record["snapshot"] == expected and record["facet"] == facet
        assert record["requestedModel"] == record["selectedModel"] == model
        assert record["maxCallsPerResponse"] == 1
        assert record["overlappingCalls"] == record["batchWrapperCalls"] == []
        log = (F.parent.parent / record["sessionId"] / "events.jsonl").read_bytes()
        offset = record["priorEventPrefixBytes"]
        segment = log[offset:offset + record["eventBytes"]]
        assert sha(segment) == record["eventSha256"]
        assert sha(log[:record["cumulativeEventPrefixBytes"]]) == record["cumulativeEventPrefixSha256"]
        events = [json.loads(line) for line in segment.splitlines() if line.strip()]
        actual = dict(Counter(e["data"].get("model") for e in events if e["type"] == "assistant.message"))
        usage = dict(Counter(e["data"]["usage"].get("model") for e in events if e["type"] == "session.usage_record"))
        assert actual == record["observedResponseModels"] and usage == record["observedUsageModels"]
        assert set(actual) == set(usage) == {model} and actual[model] == usage[model] > 0
        starts = [e["timestamp"] for e in events if e["type"] == "assistant.turn_start"]
        ends = [e["timestamp"] for e in events if e["type"] == "assistant.turn_end"]
        assert starts and ends
        intervals.append({"facet": facet, "stage": stage, "sessionId": record["sessionId"],
                          "start": min(starts), "end": max(ends)})
        refs = {"path": path.relative_to(F).as_posix(), "sha256": sha(payload)}
        if record["commonMissing"]:
            assert facet == "correctness"
            supplement_path = path.parent / "shell-delivery.json"
            supplement = load(supplement_path)
            assert supplement["receiptSha256"] == sha(payload)
            assert not supplement["commonMissingAfterShellSupplement"]
            refs.update(delivery=supplement_path.relative_to(F).as_posix(),
                        deliverySha256=sha(supplement_path.read_bytes()))
        for number, row in enumerate(record["reports"], 1):
            assert sha((path.parent / f"report-{number}.md").read_bytes()) == row["sha256"]
        assert record["reports"]
        receipts[facet][stage] = refs
        responses[facet][stage], usages[facet][stage] = actual[model], usage[model]
        image_requests[facet][stage] = [row for row in record["views"] if row.get("imageRequest")]
        if stage == "initial":
            covered = {}
            for row in record["views"]:
                if row["source"].startswith("common/comparison-") and not row.get("imageRequest"):
                    covered.setdefault(row["source"].split("/", 1)[1], set()).update(
                        range(row["first"], row["first"] + row["matched"]))
            delivered = set()
            for file in packet.glob("comparison-*.txt"):
                text = file.read_text("utf-8")
                for match in re.finditer(r"(?ms)^FILE ([^\n]+)\n(.*?)(?=^FILE |\Z)", text):
                    first = text[:match.start()].count("\n") + 1
                    last = first + len(match.group(0).rstrip("\n").splitlines()) - 1
                    if set(range(first, last + 1)) <= covered.get(file.name, set()):
                        delivered.add(match.group(1))
            if facet == "correctness":
                delivered.update(supplement["completeComparisonArticlesByExactReturnedText"])
            comparisons[facet] = sorted(delivered)
intervals.sort(key=lambda row: row["start"])
assert len(intervals) == 6
for before, after in zip(intervals, intervals[1:]):
    assert datetime.fromisoformat(before["end"]) <= datetime.fromisoformat(after["start"]), (before, after)
assert len(image_requests["comprehensibility"]["initial"]) == 14
assert len(image_requests["comprehensibility"]["confirmation"]) == 5
archive = load(F / "b207-manifest-f25e5cbbf4d6.json")
assert archive["snapshot"] == REVIEWED and archive["verifiedRuntimeHashes"] == 11339
assert (archive["addedRuntimePaths"], archive["modifiedRuntimePaths"], archive["removedRuntimePaths"]) == (16, 6, 0)
assert all(row["exitCode"] == 0 for row in load(F / "b207-freeze-gates-v2" / "results.json").values())
binding = load(F / "b207-confirmation-f25e5cbbf4d6" / "article-bindings.json")
assert len(binding) == 17 and sum(not row["unchanged"] for row in binding) == 2
retained = {"kanji/分.md", "kanji/別.md", "kanji/壁.md", "kanji/水.md", "words/岩.md", "words/峰.md"}
verdicts = []
for row in binding:
    article = row["article"]
    raw = git("show", REVIEWED + ":" + article)
    assert sha(raw) == row["currentRawSha256"]
    assert sha(raw.replace(b"\r\n", b"\n")) == manifest["files"][article]
    if row["unchanged"]:
        assert raw == git("show", INITIAL + ":" + article)
    verdicts.append({
        "article": article, "runtimeSha256": manifest["files"][article],
        "correctness": "CLEAN", "consistencyQuizSafety": "CLEAN",
        "comprehensibility": "CLEAN", "scopedCoverage": "CLEAN",
        "scope": "retained delta and batch interactions" if article in retained else "complete new article",
        "reviewBasis": (
            "Initial verdicts carried under exact unchanged Git bytes, not fresh rereads."
            if row["unchanged"] else
            "All three original reviewers read both complete corrected articles and the actual diff, each confirming its own facet and scoped coverage."
        ),
    })
acceptance = {
    "schemaVersion": 1, "batch": 207, "initialSnapshot": INITIAL, "snapshot": REVIEWED,
    "integratedSnapshot": REVIEWED, "baseCommit": BASE, "selectionBase": BASE,
    "manifestSha256": sha(manifest_raw), "contentVersion": manifest["contentVersion"],
    "reviewsAccepted": list(models), "actionableOpenFindings": [], "pendingReportClarifications": [],
    "articleVerdicts": verdicts, "receipts": receipts, "actualResponseAndUsageModels": models,
    "modelFamilies": families, "responseCounts": responses, "usageCounts": usages,
    "execution": {
        "reviewIntervals": intervals, "overlappingReviewIntervals": [],
        "maxDirectCallsPerResponse": 1, "overlappingToolCalls": [], "parallelWrapperCalls": [],
        "handoffs": "The App reported each original child idle before the next active review turn; this does not assert physical CLI process exit.",
        "provenanceLimit": "Requested, selected, exposed response and runtime-usage labels agree. No hidden provider dispatch identity is inferred.",
    },
    "auditedComparisonBodyDelivery": comparisons,
    "comparisonDeliveryLimit": "Exact source text and direct-view ranges are a delivery lower bound, not comprehension; other read methods are not inferred.",
    "findings": [
        {
            "id": "C1-F1+C2-F1", "severity": "Minor", "facet": "correctness and scoped coverage",
            "article": "words/巌壁.md", "lines": [33], "disposition": "resolved",
            "claim": "The explicit 岸壁 comparison gave its true harbor sense without the relevant overlapping shoreline/cliff-wall sense.",
            "change": "State both senses and partial overlap; retain spelling/context guidance without a frequency claim, new card or grading change.",
            "evidence": "Full pinned JMdict1217050 senses1/2 and1839140; all three original reviewers confirm their assigned facets.",
            "deduplication": "Claude and GPT independently found the same omission. Different facet labels do not make two defects.",
            "confidence": "High in the source fact and localized omission.",
        },
        {
            "id": "C1-F2+C3-F1", "severity": "Minor", "facet": "correctness and comprehensibility",
            "article": "kanji/嵩.md", "initialLines": [48], "disposition": "resolved",
            "claim": "The note inferred a grow-worse meaning through accumulating debt and referred to an unshown source gloss with an unclear antecedent.",
            "change": "Remove the note; do not add rare examples, expand frozen readings or claim the KANJIDIC gloss's provenance is known.",
            "evidence": "1372880's かさむ is neutral accumulation;2016200/2185610 support different こうじる/こうずる verbs. The card no longer teaches the removed gloss. All original reviewers confirm the correction.",
            "deduplication": "Claude supplied the lexical-evidence concern; Gemini supplied the complementary dangling-reference concern in the same note. One edited defect, not a model ranking or two independent corrections.",
            "confidence": "High in the dangling reference and neutral primary sense; the original attribution criticism was medium-confidence and the KANJIDIC gloss's origin remains unestablished.",
        },
    ],
    "reviewCorrections": [
        {"id": "C1-source-scope", "disposition": "resolved",
         "evidence": "The reviewer clarified that plausible meant not independently fetched, not a consequential unresolved claim. Its source-attributed CLEAN judgments used adequate carried observations; its confirmation freshly fetched the Mozi fragment. The other Shinjigen/Daijisen claims remain carried for that reviewer, with a separate fresh writer recheck."},
        {"id": "C1-comparison-paths", "disposition": "resolved",
         "evidence": "Uninspected 岩/峰 comparisons meant the kanji articles. The retained words/岩.md and words/峰.md were read in full and assessed only in their changed-passage scope."},
        {"id": "C2-lint-scope", "disposition": "resolved",
         "evidence": "The reviewer corrected the initial binding's exit0 interpretation: it was the single-article Ada readability lint for 嶺, not legacy n1_batch_tool lint. Original invocation/output inspected; legacy exit1,10 errors/29 warnings and the unchanged 分わ.け omission remain explicit. No scoped verdict changed."},
        {"id": "C3-image-arithmetic", "disposition": "resolved",
         "evidence": "The initial14 inspected images were eight mobile full captures plus six edges. The omitted30 were17 desktop full, nine mobile full and four edges. The original nine-word/eleven-mobile phrases were corrected to six words and13 mobile captures including edges. Original report unchanged; no omitted image was retroactively claimed inspected."},
    ],
    "optionalDispositions": [
        {"source": "C1+C3", "topic": "Explicit 尭 phonetic labeling or a phonetic field", "disposition": "optional", "action": "Unapplied; the sourced older-form account remains, and optional metadata absence is not a denial of a phonetic."},
        {"source": "C1", "topic": "峰's unrestricted 嶺 spelling note", "disposition": "optional", "action": "The reviewer says the existing hedge is accurate; unchanged."},
        {"source": "C2", "topic": "Non-queued ね/がけ recognition notes", "disposition": "optional", "action": "Unapplied; source-only extras remain in the safety evidence, without expanding the frozen inventory."},
        {"source": "C2", "topic": "嵩む amount emphasis or broader meaning guards", "disposition": "optional", "action": "Unapplied; no ambiguous supported draw was established. Do not add guards from shared English substrings alone."},
        {"source": "C2", "topic": "尭尭 recognition versus Type wording", "disposition": "optional", "action": "Unapplied; literary recognition is a usage qualification, not a claimed exemption from SRS Type."},
        {"source": "C3", "topic": "Modern 領 reading beside the phonetic account", "disposition": "optional", "action": "Unapplied; avoid implying that a present-day component reading predicts all compound readings."},
        {"source": "C3", "topic": "Plain-English expansion of search-only", "disposition": "optional", "action": "Unapplied; the following sentence already supplies the practical spelling caution."},
    ],
    "writerDiagnostics": [
        {"id": "unpublished-iwao-word", "disposition": "resolved", "evidence": "Earlier native Word Reading offered validいわ against the proposed 巌/いわお word in64/64 trials. The standalone word was removed before initial review; いわお remains source-only on the kanji. Historical draft and failed witness are retained."},
        {"id": "undersized-reading-harness", "disposition": "resolved", "evidence": "The first harness incorrectly required at least two options in the deliberately undersized 岩 pool. The source-bound successor distinguishes legitimate one-option pools from protected-reading errors; original diagnostics are retained."},
        {"id": "custom-agent-registry", "disposition": "resolved", "evidence": "The App did not resolve the repository accuracy-agent name. No reviewer started on that failed construction. An ordinary App child used the identical public role rubric under normal permissions; this was not a denied-access workaround."},
        {"id": "correctness-shell-aliases", "disposition": "resolved", "evidence": "Two initial PowerShell alias-binding errors received tool-level success but no read credit. Later successful output delivered the five complete comparison bodies; exact-text supplements preserve both errors and actual delivery."},
        {"id": "confirmation-family-extractor", "disposition": "resolved", "evidence": "The first confirmation builder selected only139 non-primary entries and raised KeyError1839140 before creating an output directory. V2 includes the separate eight-primary chunk and asserts147 unique entries. The failed generator and diagnostic remain."},
        {"id": "author-readability-limit", "disposition": "optional", "evidence": "Earlier author scoring stopped at4.4 with dimension7=3 after two unsuccessful, uninstalled formatting trials. That is not a passing score or an independent/post-correction score; source-safe prose and the original review reports remain authoritative within their bounded scopes."},
    ],
    "verdictScopes": {
        "correctness": "All17 initial article bodies, all147 supplied families and five complete comparison articles. Retained scope is changed passages/interactions only. No initial images or fresh publisher fetches; correction confirmation reads both complete corrected articles and five relevant families, and freshly fetches the Mozi fragment. Other publisher claims remain explicitly carried.",
        "consistency": "All17 initial bodies; retained deltas, allocation, reciprocity, source/manifest integration, actual native mechanisms and bounded quiz evidence. Dictionary/comparison coverage is enumerated in the full report, not a whole147-family/97-comparison claim. Confirmation freshly checks signed bytes and all17 headers, reads both corrected articles, five families, original lint invocation/outputs, supplied native results and18 Type rows; three mobile images inspected.",
        "comprehensibility": "All17 initial bodies with retained-delta scope, eight primary families and carried publisher observations; no139 other-family or97-comparison full-read claim. Fourteen initial mobile images and all five fresh correction captures were reported inspected. Both complete corrected bodies and actual diff read;15 other article verdicts carry unchanged bytes.",
    },
    "limits": [
        "CLEAN means no actionable defect established in the assigned bounded scope, not exhaustive linguistic certification. Facets differ although the initial sample and source access are identical; no general model benchmark follows.",
        "Fresh writer publisher checks are not retroactive independent-reviewer fetches. Original carried-source and comparison-coverage limits remain; the unestablished KANJIDIC grow-worse provenance is outside the teaching after removal.",
        "Recorded14 initial and five confirmation Gemini image requests support the stated scope but are not pixel-exposure or comprehension proof. Its corrected omissions and actual legibility observations are preserved. Browser/GFM evidence is not Android, phone-font or accessibility acceptance.",
        "Five targeted JVM suites were rerun on exactly the corrected worktree bytes before the signed correction commit. The manifest and all consumed source hashes bind them to the commit; this is not a later whole-app build.",
        "Actual core drives kanji selectors and Type parsing/grading. Word selectors use exact source fragments, a WordDirection compile stand-in and Python serialization. Finite cases do not prove arbitrary-pool, scheduler, importer/Room/UI/device or semantic completeness.",
        "Native reading records3008 kanji draws with0 candidate exposures and226 expected unsafe-control exposures; word Reading records2176 draws with0 new-word violations and136 pre-existing 峰/ね exposures. Do not call the latter wholly clean. Meaning covers direct symmetric non-transitive guards and separate counterfactual/guarded counts.",
        "All5818 words were parsed in each Type stage and18 supplied inputs kept their grades with and without six hints. Hints are display cues, not accepted-alternative or reading-option changes; prompt uniqueness is not exhaustively checked.",
        "Legacy reading_options and n1_batch_tool lint remain exit1 diagnostics. The former overapproximates fallback after preferred slots; the latter has10 errors/29 warnings including a genuine unchanged 分わ.け omission. Neither is silently relabeled green.",
        "Original515-unit run and reverse evidence are carried, not rerun for two prose changes. Reverse kanji is a retained port; reverse word is a full pinned-dictionary screen of six unchanged donor keys, not native exhaustive reverse execution.",
        "Exact corrected local Git archive verifies11339 runtime hashes,16 additions/six modifications/no removals; indexed packages and budgets pass locally. Public exact-SHA CI, GitHub ZIP/signatures and uploaded-package delivery are still separate pending gates.",
        "Accepted accounting remains1060/1228 additions,168 absent until verified publication. Existing Android issue147/font limits and the retained 峰 issue70 are not claimed fixed; the overall N1 mission remains open.",
        "Original reports, failures, narrowed scopes and corrections remain archived. Private events, hidden reasoning, credentials, generated binaries and full publisher pages are excluded.",
    ],
}
target = F / "b207-acceptance.json"
assert not target.exists()
raw = (json.dumps(acceptance, ensure_ascii=False, indent=2) + "\n").encode()
target.write_bytes(raw)
print(json.dumps({"snapshot": REVIEWED, "articles": len(verdicts), "responseCounts": responses,
                  "usageCounts": usages, "serialSegments": len(intervals),
                  "auditedComparisonBodies": {k: len(v) for k, v in comparisons.items()},
                  "actionableOpenFindings": [], "sha256": sha(raw)}))
