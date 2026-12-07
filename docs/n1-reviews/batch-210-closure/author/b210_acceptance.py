"""Bind accepted B210 facets to disjoint recorded review segments and exact bytes."""
from collections import Counter
from datetime import datetime
from pathlib import Path
import hashlib
import json
import subprocess

F, ROOT = Path(__file__).parent, Path.cwd()
INITIAL = "bb68643ca658ebbc8b895b06778a4246c76bdfed"
EXPANDED = "8e681945b0c762b3504be9428eb998f1834bc587"
FINAL = "6069b8c188750c489b7bec8af4f23fe496ca6add"
BASE = "1fe8f3b5f6728febec851b7ea5b4ea8ce3ddd359"
SELECTION = "5bb77c76a45629d2f11dc3ac1ba9dcf2b7f90873"
sha = lambda raw: hashlib.sha256(raw).hexdigest()
encode = lambda value: (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode()
load = lambda path: json.loads(path.read_bytes())
git = lambda *args: subprocess.check_output(
    ["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false", *args], cwd=ROOT)
assert git("rev-parse", "HEAD").decode().strip() == FINAL
assert git("rev-parse", "origin/main").decode().strip() == BASE
assert not git("status", "--porcelain")
assert git("diff", "--name-only", EXPANDED, FINAL).decode().splitlines() == ["manifest.json", "words/押印.md"]
manifest_raw = git("show", FINAL + ":manifest.json")
manifest = json.loads(manifest_raw)
assert manifest["contentVersion"] == "2e8745c882b1be2a"
assert sha(manifest_raw) == "507545ebb377cde13a890dd99df193b99f58a937d00ece669915794ca9b11880"
models = {"correctness": "claude-opus-5.5", "consistency": "gpt-6.2-sol", "comprehensibility": "gemini-4-neon"}
families = {"correctness": "Anthropic", "consistency": "OpenAI", "comprehensibility": "Google"}
stages = {
    "correctness": ("initial", "policy-source-followup", "policy-reconciliation",
                    "policy-resolution", "expanded", "confirmation-final"),
    "consistency": ("initial", "expanded", "confirmation-final"),
    "comprehensibility": ("initial", "expanded", "confirmation-final"),
}
receipts, responses, usages, intervals = {}, {}, {}, []
for facet, names in stages.items():
    receipts[facet], responses[facet], usages[facet] = {}, {}, {}
    for stage in names:
        path = F / "b210-review-runs" / facet / stage / "receipt.json"
        record = load(path)
        expected = FINAL if stage == "confirmation-final" else EXPANDED if stage == "expanded" else INITIAL
        assert record["snapshot"] == expected and record["facet"] == facet
        assert record["maxCallsPerResponse"] == 1
        assert not record["overlappingCalls"] and not record["batchWrapperCalls"]
        assert record["singleVerifiedFamily"] and record["families"] == [families[facet]]
        log = (F.parent.parent / record["sessionId"] / "events.jsonl").read_bytes()
        segment = log[record["priorEventPrefixBytes"]:record["cumulativeEventPrefixBytes"]]
        assert len(segment) == record["eventBytes"] and sha(segment) == record["eventSha256"]
        assert sha(log[:record["cumulativeEventPrefixBytes"]]) == record["cumulativeEventPrefixSha256"]
        events = [json.loads(line) for line in segment.splitlines() if line.strip()]
        actual = dict(Counter(e["data"].get("model") for e in events if e["type"] == "assistant.message"))
        usage = dict(Counter(e["data"]["usage"].get("model") for e in events if e["type"] == "session.usage_record"))
        assert actual == record["observedResponseModels"] and usage == record["observedUsageModels"]
        assert set(actual) == set(usage) == {models[facet]}
        starts = [e["timestamp"] for e in events if e["type"] == "assistant.turn_start"]
        ends = [e["timestamp"] for e in events if e["type"] == "assistant.turn_end"]
        assert starts and ends and record["reports"]
        intervals.append({"facet": facet, "stage": stage, "sessionId": record["sessionId"],
                          "start": min(starts), "end": max(ends)})
        for number, item in enumerate(record["reports"], 1):
            report = (path.parent / f"report-{number}.md").read_bytes()
            assert sha(report) == item["sha256"]
        receipts[facet][stage] = {"path": path.relative_to(F).as_posix(), "sha256": sha(path.read_bytes())}
        responses[facet][stage], usages[facet][stage] = actual[models[facet]], usage[models[facet]]
intervals.sort(key=lambda row: row["start"])
assert len(intervals) == 12
for earlier, later in zip(intervals, intervals[1:]):
    assert datetime.fromisoformat(earlier["end"]) <= datetime.fromisoformat(later["start"]), (earlier, later)
assert sum(map(sum, (row.values() for row in responses.values()))) == 296
assert sum(map(sum, (row.values() for row in usages.values()))) == 294
bindings = load(F / "b210-final-confirmation-6069b8c18875/runtime-bindings.json")
assert bindings["snapshot"] == FINAL and bindings["manifestSha256"] == sha(manifest_raw)
ledger = load(ROOT / "docs/n1-sources/batch-210-progress.json")
retained = {row["article"] for row in ledger["changedReusedPassages"]}
assert len(retained) == 10 and ledger["baseCommit"] == BASE and ledger["selectionBase"] == SELECTION
verdicts = []
for article, row in bindings["runtimePaths"].items():
    raw = git("show", FINAL + ":" + article)
    assert sha(raw) == row["rawGitSha256"]
    assert sha(raw.replace(b"\r\n", b"\n")) == manifest["files"][article] == row["runtimeSha256"]
    if not article.endswith(".md"):
        continue
    assert row["frontMatterIdentical"]
    assert row["identicalToExpandedSnapshot"] == (article != "words/押印.md")
    verdicts.append({
        "article": article, "runtimeSha256": manifest["files"][article],
        "correctness": "CLEAN", "consistencyQuizSafety": "CLEAN",
        "comprehensibility": "CLEAN", "scopedCoverage": "CLEAN",
        "scope": "retained delta and batch interactions" if article in retained else "complete new article",
        "reviewBasis": "Original C1/C2/C3 expanded reviews plus narrow final confirmation of 押印. Unchanged bodies carry prior qualified evidence, not fresh whole-sample reads.",
    })
assert len(verdicts) == 21 and len(bindings["runtimePaths"]) == 26
assert git("show", FINAL + ":words/押印.md") == git("show", EXPANDED + ":words/押印.md").replace(b"do not teach", b"do not assume")
freeze = load(F / "b210-final-copy-freeze.json")
assert freeze["snapshot"] == FINAL and freeze["manifestSha256"] == sha(manifest_raw)
for row in freeze["checks"].values():
    assert row["exitCode"] == 0 and sha((F / row["path"]).read_bytes()) == row["sha256"]
expanded = load(F / "b210-review-freeze-v3.json")
assert expanded["snapshot"] == EXPANDED and expanded["tests"]["count"] == 526 and expanded["tests"]["result"] == "OK"
coverage = load(F / "b210-final-read-coverage.json")
assert coverage["snapshot"] == FINAL
assert len(coverage["facets"]["comprehensibility"]["imageRequests"]) == 2
assert len(ledger["readingDispositions"]) == 20 and len(ledger["requiredReciprocalPairs"]) == 18


def finding(id, severity, facet, article, lines, claim, change, evidence):
    return {"id": id, "severity": severity, "facet": facet, "article": article,
            "initialLines": lines, "claim": claim, "change": change, "evidence": evidence,
            "confidence": "High within the stated source/runtime scope", "disposition": "resolved"}


findings = [
    finding("C2-F1", "Moderate", "Word Type", "words/押捺.md", [4, 9, 29, 37],
            "The affixing-a-seal clue fits 押印 and 捺印, but their missing identities made genuine synonym responses Wrong.",
            "Add the two real peer articles, directional Type alternatives and direct Meaning guards. A なつ-specific 捺 cue handles the separate 押なつ spelling without excluding the synonymous lexemes.",
            "Complete1180530/1180480/1459700 and headed publisher entries; real-core red/green and62-case final Type matrices. The three peers accept each other and 押す; the general 押す push clue remains asymmetric. All three original facets reviewed the expanded peer articles."),
    finding("C2-F2", "Moderate", "Kanji Meaning", "kanji/敦.md", [3, 15, 23, 49],
            "敦 and 崇 share esteem/reverence senses without a direct guard; exclusions through other cards are not transitive.",
            "Add the direct 敦–崇 guard and a sourced comparison; retain the shared sense rather than manufacture a distinction.",
            "Initial reviewer source-derived counterexample, independently reproduced on real core:384 collisions became0 across both endpoint and neutral-target pool orders. Current46-pair matrix and original C2 confirmation preserve the distinction between source inference and execution."),
    finding("C2-F3", "Minor", "Word Type", "words/速い.md", [2, 8, 26],
            "The article teaches rare 捷い in the same speed sense, while the broad Type clue lacks a spelling cue.",
            "Add a Type-only 速 cue and explain the spelling choice without altering the retained identity, reading, N5 level or the lexical speed overlap.",
            "Real Type rows show the cue and retain Wrong for 捷い/疾い/早い; this is prompt specificity, not a grader change or a claim that those spellings lack the documented sense."),
    finding("C3-F1", "Minor", "comprehensibility", "words/押す.md", [45],
            "The N5 article's new note introduced unfamiliar 押捺 without inline kana.",
            "Supply おうなつ, おういん and なついん for all three seal compounds in the revised note.",
            "Original C3 expanded text/diff and desktop/mobile confirmation; directional quiz meaning remains unchanged."),
    finding("C3-F2", "Minor", "comprehensibility", "kanji/義.md", [53],
            "The component note claims an exhaustive list while the new phrase introduces 正 and 名.",
            "Use the explicitly nonexhaustive 'Other kanji in these examples include'.",
            "Original C3 expanded diff and desktop/mobile/table-right-edge confirmation."),
    finding("C3-F3", "Minor", "comprehensibility", "words/押印.md", [35],
            "The new article's 'do not teach' addresses an author instead of the learner.",
            "Replace teach with assume; restore original LF bytes in a separate signed commit.",
            "All three bounded final confirmations, exact raw one-word diff and C3's two fresh final images. The example still supports coexistence of signing and stamping, not a legal rule."),
]
acceptance = {
    "schemaVersion": 1, "batch": 210, "initialSnapshot": INITIAL, "expandedSnapshot": EXPANDED,
    "learnerReviewedSnapshot": FINAL, "snapshot": FINAL, "integratedSnapshot": FINAL,
    "baseCommit": BASE, "selectionBase": SELECTION, "manifestSha256": sha(manifest_raw),
    "contentVersion": manifest["contentVersion"], "reviewsAccepted": list(models),
    "actionableOpenFindings": [], "pendingReportClarifications": [],
    "articleVerdicts": verdicts, "receipts": receipts, "actualResponseAndUsageModels": models,
    "modelFamilies": families, "responseCounts": responses, "usageCounts": usages,
    "learnerConfirmationStages": {facet: "confirmation-final" for facet in models},
    "reviewIdentity": "B210-original-app-facets-6069b8c18875",
    "codeIntegrationVerdict": "Not applicable; no validator or app code changed.",
    "execution": {
        "reviewIntervals": intervals, "overlappingReviewIntervals": [],
        "maxDirectCallsPerResponse": 1, "overlappingToolCalls": [], "parallelWrapperCalls": [],
        "handoffs": "App idle observed before the next reviewer; not a physical process-exit assertion.",
        "provenanceLimit": "Response and usage labels independently checked against event segments. Initial C2 has65 response and63 usage records; neither is invented to equalize the counts. No hidden dispatch identity is inferred.",
        "overlappingHistoricalReceipt": "The preserved29-record C1 policy receipt combines source-followup18 and policy-reconciliation11; only their disjoint segments enter totals.",
        "processDeviation": "C2 expanded used the forbidden primary checkout for seven read-only pinned-object Git calls. The retained evidence is qualified, not relabeled. The final prompt corrected this and the final Git calls used only the authorized writer worktree.",
        "deliveryLimit": "Direct-view counters omit shell reads. Supplementary coverage distinguishes complete returned texts, line-folded full families, partial tails, file hashing and pixel requests. Byte delivery is not comprehension.",
    },
    "findings": findings,
    "reviewCorrections": [
        {"id": "C1-support-policy", "disposition": "resolved",
         "evidence": "Actual B156 support ordering, B160 news2/spec2 extension and B162 shared-reading/sense reuse mechanism were reviewed after blind initial reads. 敏捷 has no qualifying tagged unflagged 捷 competitor; 敦厚 reuses a true existing identity. 斐然 retains the 生き甲斐/ateji-allocation caveat. 於 is CLEAN under the writer's exact whole spelling/reading/sense interpretation, explicitly not an owner waiver; shorter rare-marked entries remain unpromoted and the model stays kana. Reopen if the owner rules otherwise."},
        {"id": "C2-initial-manifest-handoff", "disposition": "resolved",
         "evidence": "The initial kickoff hash omitted three digits; C2 independently recovered the exact committed hash. The candidate was unchanged."},
        {"id": "C1-expanded-source-coverage", "disposition": "resolved",
         "evidence": "The full diff supplied both new peer bodies; three selected families and two fresh headed publisher entries were checked. Earlier18-body/source reads carry, rather than a new21-file corpus reread. Dedicated returned-text receipt preserves actual extents."},
        {"id": "C2-expanded-folded-families", "disposition": "resolved",
         "evidence": "Seven newly added families were returned complete but line-folded. The failed multiline matcher is preserved and a separate exact folding comparison confirms them.117 matching families carry from the initial review;124 packet families include120 committed and four extras. Not all172 comparisons were read."},
        {"id": "C2-final-file-count", "disposition": "resolved by explicit execution qualification",
         "evidence": coverage["facets"]["consistency"]["reportQualification"]},
    ],
    "optionalDispositions": [
        {"source": "C1", "topic": "Additional 捷い reading; 斐然 mention example; first-person 正義 rhetoric", "disposition": "optional",
         "action": "Unapplied. Preserve the qualified source-only reading boundary, clearly labeled mention rather than second usage attestation, and rhetorical context."},
        {"source": "C1 expanded/final", "topic": "Postwar seal terminology and untagged supplementary 捺印", "disposition": "optional",
         "action": "No history/frequency addition. 捺 retains tagged 押捺 as primary support; supplementary 捺印 repairs a demonstrated valid-answer rejection, not a general vocabulary expansion or substitute support policy."},
        {"source": "C2 initial", "topic": "An attested 斐然たる example", "disposition": "optional",
         "action": "Unapplied; the current として clause and explicit mention remain accurately labeled. No invented collocation."},
    ],
    "writerDiagnostics": [
        {"id": "C2-expanded-probes", "disposition": "resolved",
         "evidence": "The original Windows decoder failure and raw-Git/normalized-manifest comparison failure are preserved. Explicit UTF-8 and tracing the generator's CRLF normalization for retained 名 established the correct byte boundary."},
        {"id": "final-word-LF", "disposition": "resolved",
         "evidence": "The one-word edit introduced39 CRLF endings in201516ef. A separate signed6069b8c1 commit restores the original LF blob with only teach->assume changed; normalized runtime content and manifest version did not change during the repair. No history rewritten."},
        {"id": "public-source-report", "disposition": "resolved with labeled derivative",
         "evidence": "Two identical source-addendum occurrences contain one complete proprietary definition. Preserve both originals locally and their checksums; publish the labeled omission derivative, not silently edited originals."},
    ],
    "verdictScopes": {
        "correctness": "Initial18 complete bodies and selected full families/publisher evidence; source-policy followups; expanded complete diff including two new peers, selected complete entries and two fresh publisher fetches. Final full 押印 and exact diff only; other20 carry. No full comparison, pixel, native or device review.",
        "consistency": "Initial18 bodies and117 complete families, expanded diff/new 印/押印/捺印,117 matched carried families plus seven complete folded additions, relevant full comparison bodies and bounded native/mechanical records. Final six complete packet bodies plus inventory and a2000-character binding tail, independent exact Git/manifest checks, one mobile image. No full-corpus reread or fresh native run.",
        "comprehensibility": "Initial18 complete bodies and47 distinct images. Expanded complete ten-scope diff plus25 fresh images;11 unchanged scopes carry29 initial images. Final complete 押印/diff plus two fresh images; nine scopes carry23 expanded images and11 carry29 initial images. GFM/local Edge, not native Android.",
    },
    "limits": [
        "CLEAN is a bounded assigned-facet verdict, not exhaustive linguistic, corpus, learner or importer certification. Retained scopes cover changes and direct interactions, not inherited teaching. Disjoint facets are not a model benchmark.",
        "Policy fit uses exact whole spelling/reading/sense evidence, not a waiver, frequency ranking or promotion of shorter rare-marked 於 forms. The separate 生き甲斐/ateji caveat and all original addenda remain explicit.",
        "Review model labels, exact text delivery, semantic review, pixel inspection and physical-process exit are distinct. All original reports remain, with the labeled public derivative and execution coverage qualifications.",
        "The integrated8e snapshot ran526 tests and real-core Kanji/Type matrices; final6069 changes one English word and manifest hashes only. Code/front-matter equality carries these results, not a claimed rerun.",
        "Kanji/Type use real core. Word selectors use exact extracted source with an11-field card and six-value WordDirection stand-in. Reverse Kanji is a source port; reverse Word is a219335-family source join, not native reverse execution. Finite probes do not cover every pool, importer/UI or device.",
        "Final local archive/audit/package/corrected-word lint checks are fresh. Canonical validate and manifest commands predate signing on the same normalized content. Legacy lint remains15 errors/35 warnings at8e; unchanged 'simply' in 押/押す still fails whole-file readability. No valid data was removed to silence diagnostics.",
        "C3 final pixels cover only two new 押印 captures. Nine other scopes carry23 expanded captures and11 carry29 initial captures. The expanded report disclosed the runtime's rolling image window. No Android/physical-font/phone acceptance.",
        "All11388 current runtime hashes and four local indexed packages were verified; public per-commit signatures, exact-SHA CI, GitHub ZIP and served packages are separate future gates.",
        "Accepted delivery remains1076/1228 (1070 N1 plus six preserved N2),152 absent. Five reviewed candidates are not delivered until publication acceptance; the overall mission remains incomplete.",
        "Private events, hidden reasoning, credentials, generated binaries and full proprietary publisher payloads are not published. Custody hashes establish byte consistency, not another independent review.",
    ],
}
target = F / "b210-acceptance.json"
assert not target.exists()
target.write_bytes(encode(acceptance))
routing = {
    "snapshot": FINAL, "reviewConcurrency": 1, "reviewerToolConcurrency": 1,
    "initialRouting": "b210-review-routing.json",
    "originalSessions": {row["facet"]: row["sessionId"] for row in intervals},
    "actualResponseAndUsageModels": models, "receipts": receipts, "execution": acceptance["execution"],
    "status": "Original reviewers idle; final bounded confirmations accepted, not published.",
}
(F / "b210-review-routing-final.json").write_bytes(encode(routing))
print(json.dumps({"snapshot": FINAL, "articles": len(verdicts), "reviewSegments": len(intervals),
                  "responses": responses, "usages": usages, "findings": len(findings),
                  "sha256": sha(target.read_bytes())}))
