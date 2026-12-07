"""Bind reconciled B209 findings to completed original-reviewer evidence."""
from collections import Counter
from datetime import datetime
from pathlib import Path
import hashlib
import json
import subprocess

F, ROOT = Path(__file__).parent, Path.cwd()
INITIAL = "b844f9b66ce9a01855f5dd07a466ca3d22f22e1e"
LEARNER = "f58b959706e0b96ab087a58c9a4fdfcde6e56e03"
FINAL = "a1aa440db479c2d22fb742971b93ef4ebd2d895d"
BASE = "48921d4f1b586fd53e14c2e9c91a31f3487a2a3f"
sha = lambda raw: hashlib.sha256(raw).hexdigest()
encode = lambda value: (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode()
load = lambda path: json.loads(path.read_bytes())
git = lambda *args: subprocess.check_output(
    ["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false", *args], cwd=ROOT)
assert git("rev-parse", "HEAD").decode().strip() == FINAL
assert git("rev-parse", "origin/main").decode().strip() == BASE
assert not git("status", "--porcelain")
manifest_raw = git("show", FINAL + ":manifest.json")
assert manifest_raw == git("show", LEARNER + ":manifest.json")
manifest = json.loads(manifest_raw)
assert manifest["contentVersion"] == "dd8ea675258e6a6f"
models = {"correctness": "claude-opus-5.5", "consistency": "gpt-6.2-sol", "comprehensibility": "gemini-4-neon"}
families = {"correctness": "Anthropic", "consistency": "OpenAI", "comprehensibility": "Google"}
stages = {
    "correctness": ("initial", "confirmation-final"),
    "consistency": ("initial", "coverage-addendum", "confirmation-v1", "confirmation-final"),
    "comprehensibility": ("initial", "confirmation-final"),
}
learner_stages = {"correctness": "confirmation-final", "consistency": "confirmation-v1",
                  "comprehensibility": "confirmation-final"}
receipts, responses, usages, intervals, image_requests = {}, {}, {}, [], {}
for facet, names in stages.items():
    receipts[facet], responses[facet], usages[facet], image_requests[facet] = {}, {}, {}, {}
    for stage in names:
        path = F / "b209-review-runs" / facet / stage / "receipt.json"
        record = load(path)
        expected = (FINAL if facet == "consistency" and stage == "confirmation-final"
                    else LEARNER if stage.startswith("confirmation") else INITIAL)
        assert record["snapshot"] == expected and record["facet"] == facet
        assert record["maxCallsPerResponse"] == 1
        assert not record["overlappingCalls"] and not record["batchWrapperCalls"]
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
        starts = [e["timestamp"] for e in events if e["type"] == "assistant.turn_start"]
        ends = [e["timestamp"] for e in events if e["type"] == "assistant.turn_end"]
        assert starts and ends
        intervals.append({"facet": facet, "stage": stage, "sessionId": record["sessionId"],
                          "start": min(starts), "end": max(ends)})
        refs = {"path": path.relative_to(F).as_posix(), "sha256": sha(path.read_bytes())}
        if expected == FINAL:
            delivery_path = path.parent / "code-delivery.json"
            delivery = load(delivery_path)
            assert delivery["receiptSha256"] == refs["sha256"]
            assert not delivery["requiredCodeSectionsMissing"]
            refs.update(delivery=delivery_path.relative_to(F).as_posix(),
                        deliverySha256=sha(delivery_path.read_bytes()))
        elif stage == "initial" or stage == learner_stages[facet]:
            assert not record["commonMissing"], (facet, stage, record["commonMissing"])
        assert record["reports"]
        for number, item in enumerate(record["reports"], 1):
            assert sha((path.parent / f"report-{number}.md").read_bytes()) == item["sha256"]
        receipts[facet][stage] = refs
        responses[facet][stage], usages[facet][stage] = actual[models[facet]], usage[models[facet]]
        image_requests[facet][stage] = [row for row in record["views"] if row.get("imageRequest")]
intervals.sort(key=lambda row: row["start"])
assert len(intervals) == 8
for earlier, later in zip(intervals, intervals[1:]):
    assert datetime.fromisoformat(earlier["end"]) <= datetime.fromisoformat(later["start"]), (earlier, later)
assert len(image_requests["comprehensibility"]["confirmation-final"]) == 21
binding = load(F / "b209-strict-list-final-bindings.json")
assert binding["snapshot"] == FINAL and binding["learnerReviewedSnapshot"] == LEARNER
assert binding["manifestSha256"] == sha(manifest_raw) and len(binding["articles"]) == 17
ledger = json.loads(git("show", FINAL + ":docs/n1-sources/batch-209-progress.json"))
retained = {row["article"] for row in ledger["changedReusedPassages"]}
assert len(retained) == 7
verdicts = []
for article, row in binding["articles"].items():
    raw = git("show", FINAL + ":" + article)
    assert sha(raw) == row["rawGitSha256"] and raw == git("show", LEARNER + ":" + article)
    assert sha(raw.replace(b"\r\n", b"\n")) == manifest["files"][article]
    verdicts.append({
        "article": article, "runtimeSha256": manifest["files"][article],
        "correctness": "CLEAN", "consistencyQuizSafety": "CLEAN",
        "comprehensibility": "CLEAN", "scopedCoverage": "CLEAN",
        "scope": "retained delta and batch interactions" if article in retained else "complete new article",
        "reviewBasis": "Original C1/C2/C3 learner confirmations at f58; complete common sample delivered. "
                       "Verdicts carry to a1aa by exact article and manifest equality. Final C2 follow-up is code-only.",
    })
assert load(F / "b209-strict-list-audit.json")["contentVersion"] == manifest["contentVersion"]
assert (F / "b209-strict-list-validate.txt").read_text("utf-8").strip() == "0 error(s)"
for name, count in (("b209-strict-list-green-targeted.txt", 151),
                    ("b209-strict-list-green-full.txt", 526)):
    text = (F / name).read_text("utf-8")
    assert f"Ran {count} tests" in text and "\nOK" in text and "\nFAILED" not in text
native = load(F / "b209-native-strict-list" / "report.json")
assert native["caseCount"] == 36 and native["nativeRejectedRepositoryAcceptances"] == 0
assert (native["repositoryAccepted"], native["nativeAccepted"]) == (14, 15)
for name, digest in native["sourceFiles"].items():
    if name.startswith("tools/"):
        assert sha((ROOT / name).read_bytes()) == digest


def finding(id, severity, facet, article, lines, claim, change, evidence, confidence="High"):
    return {"id": id, "severity": severity, "facet": facet, "article": article,
            "initialLines": lines, "claim": claim, "change": change, "evidence": evidence,
            "confidence": confidence, "disposition": "resolved"}


findings = [
    finding("C1-F1", "Minor", "correctness", "kanji/惇.md", [24, 43],
            "The coupled 惇/惇厚/厚 wording framed 敦厚 as an alternate without identifying the named dictionary headwords.",
            "Name the Daijisen/Nikkoku 敦厚 headwords and the deliberate 惇厚 teaching spelling; do not infer relative frequency.",
            "Complete1614860, carried sources and C1's fresh 敦厚 retrieval at confirmation. C1 resolves the defect and withdraws its stronger more-usual-spelling remedy."),
    finding("C2-F1", "Medium", "kanji meaning", "kanji/惇.md", [3, 14, 15],
            "Retained 衷 and 允 offered actual sincerity senses without direct guards against 惇.",
            "Append the two direct safeguards and explain the shared sense without substitution claims.",
            "Complete retained articles, source adjudication and controlled real-core before/guard/reverted witnesses; final current rows cover both endpoints and neutral targets.",
            "High on reachability and 惇/衷; medium-high on the register-asymmetric 惇/允 semantic overlap."),
    finding("C2-F2", "Medium", "Type policy", "words/忠恕.md", [4, 8, 15, 35],
            "Broad overlapping clues cross-graded 忠恕 and 惇厚 despite an honest sourced distinction; 惇厚's hint also contradicted the accepted alternative.",
            "Narrow 忠恕's practice clue to the Confucian principle, preserve its broader dictionary meaning, and remove both cross-Type declarations and acceptance prose.",
            "Complete1717490/1614860, C1's fresh 忠恕 retrieval, retained direct Meaning safeguards and real-core own/cross spelling/kana probes."),
    finding("C2-F3", "Low", "Type clue consistency", "words/惣菜.md", [8, 36],
            "The displayed 惣-only cue contradicted deliberate credit for おかず.",
            "Cue both 惣 and お, matching the retained partner; keep 総菜 recognition separate from selected spelling acceptance.",
            "Complete1399580/1588930 and the31-input native Type controls; only three final grading changes concern the meal alternatives."),
    finding("C2-F4", "Medium", "code/integration", "tools/audit_n1_batch.py", [113, 137, 790],
            "Shape/YAML equality could approve raw alternative declarations rejected by the native strict string-list grammar.",
            "Check both old/new raw declarations with a shared native-string syntax rule inside the repository subset, retain generic field-set/value equality and all recorded-change constraints, and use that rule in the existing validator declaration checks.",
            "First eight red cases and the f58 intermediate fix are preserved. C2 then found unquoted1e3/apostrophe gaps; eight further red subtests cover new/old/equivalent rewrites and canonical parse. Final151 targeted/526 full passes, canonical and actual-batch audit0, and a36-case real-core comparison distinguish quoted strings and the deliberate quoted-comma subset. Final original-C2 confirmation is preserved."),
    finding("C2-F5", "Low", "Notes gate", "kanji/恕.md", [14, 26, 44],
            "The accurate 如/奴 comparison was outside Notes, violating the retained Notes-placement gate.",
            "Move the existing contrast into Notes without duplicating it or stripping valid structure metadata.",
            "quiz_safety changed to exit0 with24 retained warnings. Separate legacy lint remains exit1 with10 errors/15 warnings; no semantic ambiguity is inferred merely from those warnings."),
    finding("C3-F1", "Minor", "comprehensibility", "kanji/惣.md", [30, 35],
            "Source-only labels appeared without the local definition given on the other new kanji.",
            "Define reference readings versus selected practice before the table.",
            "Original C3 confirms the revised full text and current desktop/mobile captures; no comprehension regression in the eight changed articles."),
]
acceptance = {
    "schemaVersion": 1, "batch": 209, "initialSnapshot": INITIAL,
    "learnerReviewedSnapshot": LEARNER, "snapshot": FINAL, "integratedSnapshot": FINAL,
    "baseCommit": BASE, "selectionBase": BASE, "manifestSha256": sha(manifest_raw),
    "contentVersion": manifest["contentVersion"], "reviewsAccepted": list(models),
    "actionableOpenFindings": [], "pendingReportClarifications": [],
    "articleVerdicts": verdicts, "receipts": receipts, "actualResponseAndUsageModels": models,
    "modelFamilies": families, "responseCounts": responses, "usageCounts": usages,
    "learnerConfirmationStages": learner_stages,
    "reviewIdentity": "B209-original-app-facets-f58b959706e0-code-a1aa440db479",
    "codeIntegrationVerdict": "CLEAN",
    "codeConfirmationScope": "Original C2 code-only confirmation at a1aa of the shared strict string-list subset, reused changes and existing declaration checks. Exact returned code sections/diff are recorded separately from partial context files. C2 executed30 extracted-function checks with metadata/error shims and reran the compiled36-case real-core parser probe without rebuilding it; no suite/import rerun. Learner content carries from f58 by verified equality.",
    "execution": {
        "reviewIntervals": intervals, "overlappingReviewIntervals": [],
        "maxDirectCallsPerResponse": 1, "overlappingToolCalls": [], "parallelWrapperCalls": [],
        "handoffs": "App idle observed before the next reviewer; no physical process-exit assertion.",
        "provenanceLimit": "Response and usage models checked separately against preserved event segments. No hidden dispatch/model identity inferred from launch labels.",
        "deliveryLimit": "Initial and learner-confirmation shared samples were delivered completely. Final C2 has exact returned changed-code/diff and bounded supporting blocks, not all15 complete code files or another17-article read; the supplementary code-delivery record preserves partial returns and a failed extraction attempt. Exact text/image requests do not establish comprehension or pixel exposure.",
    },
    "findings": findings,
    "reviewCorrections": [
        {"id": "C1-spelling-frequency-inference", "disposition": "withdrawn",
         "evidence": "C1 explicitly withdrew more usual spelling as an unsupported frequency inference. The supported headword/teaching distinction is resolved; author partial wording is historical, not an open correctness defect."},
        {"id": "C2-initial-coverage", "disposition": "resolved",
         "evidence": "The original incomplete comparison/allocation verdicts remain preserved. A bounded addendum added58 complete bodies (71 cumulative), checked17 dispositions and selected complete families; f58 confirmation read complete 弁/鋭/鋭い and brought cumulative unique comparison coverage to73, not147."},
        {"id": "C2-kei-residual", "disposition": "resolved",
         "evidence": "The addendum left 慧 versus 弁/鋭 UNVERIFIED pending actual retained senses and pair witnesses. Complete retained bodies and1174890 establish discernment/perceptive sharpness; direct guards and current/controlled real-core rows close that specific residual, not every neighboring perception sense."},
        {"id": "C2-intermediate-parser-claim", "disposition": "resolved",
         "evidence": "The f58 generic projection was not a strict list grammar. Its green118/523 tests did not close the later1e3/apostrophe counterexamples. The intermediate partially-resolved report is retained, with a separate code-only correction/confirmation and raw red/green/native evidence."},
    ],
    "optionalDispositions": [
        {"source": "C1", "topic": "惣 miswritten-form history and お惣菜 recognition", "disposition": "optional",
         "action": "Unapplied; no added rare glyph, new model example or frequency ranking."},
        {"source": "C1 final", "topic": "Alternate 忠恕 headline and 惇 dictionary-label consistency", "disposition": "optional",
         "action": "Unapplied; the current clue is deliberately narrower for Type and the body retains broader usage. No defect established."},
        {"source": "C2", "topic": "A more specific 思惟 clue", "disposition": "optional",
         "action": "Unapplied; the bounded complete comparison review found no established current Type defect; no exclusion or alternative is invented from generic overlap."},
        {"source": "C3", "topic": "Frozen/pinned terminology, おかず wrapping and an inline 惟う reading", "disposition": "optional",
         "action": "Unapplied and nonblocking after the full current sample and21 changed-scope images were confirmed."},
    ],
    "writerDiagnostics": [
        {"id": "withdrawn-tei-donor", "disposition": "resolved",
         "evidence": "悌 is absent from the final runtime. Its genuine bareてい donor exposed retained弟's accepted alternative in sparse pools; full-pool absence and Meaning safeguards did not repair it. The source-backed deferral remains; this is not a reading-engine fix."},
        {"id": "initial-type-row-count", "disposition": "resolved",
         "evidence": "Historical initial Type output changed24 rows but only seven grades; corrected output changes22 rows but only three grades. Whole-row differences are not reported as grading changes."},
        {"id": "render-header-binding", "disposition": "resolved",
         "evidence": "Initial screenshots retained an older displayed version header despite candidate-body binding. All45 current captures show dd8ea675258e6a6f. Writer and C3 each inspected21 changed-scope captures; neither claim a fresh pixel read of the other24."},
    ],
    "verdictScopes": {
        "correctness": "All17 initial and current learner texts, initial main family bundles and carried publisher observations. Fresh initial 惣/惇/思惟 entries; fresh final 敦厚/忠恕. No full comparison, native, render or device certification; families were not reread in confirmation.",
        "consistency": "All17 learner texts and relevant integration/quiz evidence. Initial13 complete comparison bodies, addendum58 further bodies, and final 弁/鋭 (鋭い reread) total73 unique comparisons; not all147 bodies/113 families. f58 learner confirmation is separate from final code-only checks. No current pixels or learner-selector/archive rerun; C2 did rerun the compiled36-case parser probe and execute30 shim-assisted extracted checks.",
        "comprehensibility": "All17 current learner texts, eight-article delta, own prior report, selected Type evidence and added comparisons. Final21 inspected captures: eight desktop, eight mobile, five right edges. Other24 current captures omitted; GFM/local Edge, not Android or physical phone.",
    },
    "limits": [
        "CLEAN is a bounded assigned-facet verdict, not exhaustive linguistic, corpus, learner or full-import certification. Retained articles cover changed passages/direct interactions, not inherited teaching. Disjoint facets are not a model benchmark.",
        "All eight original review segments and reports remain immutable. Model response/usage provenance, exact read delivery, semantic review, pixel inspection and physical-process exit are distinct claims.",
        "Learner confirmations identify f58; a1aa changes only four code/test files and authoring notes. Exact17-article/manifest equality carries learner verdicts; the final C2 code stage is not a new learner review.",
        "Kanji and Type witnesses use real core; Word selectors use exact extracted source with the disclosed six-value stand-in. Finite probes do not cover every pool, importer/database/scheduler/UI or device behavior.",
        "Current native wrappers retain an earlier head label; manifest/contentVersion/full-corpus hashes bind their evidence to corrected learner bytes. The36-case strict-list probe likewise binds execution code by hashes and is not a complete header/ID/import test.",
        "The repository rejects commas inside list items even though the current native parser accepts quoted commas. Generic header projection is unchanged; shared strict checks apply to existing declaration-check call sites, not every possible metadata schema.",
        "Type has5829 words and31 inputs/stage, with three final grade changes for the meal alternatives. Genuine 敦厚/総菜/炯眼 spellings and しゆい/えげん readings remain distinct from selected-model acceptance; Wrong in those finite probes is not bad Japanese.",
        "Reverse Word Reading is a pinned-source screen:5824 retained words, five donors,26 matched families, zero potential targets, not native reverse execution. Reverse Kanji results are a bounded port; three イ cases are name-only, not selected ordinary readings.",
        "quiz_safety exits0 with24 warnings. Legacy lint remains exit1 with10 phonetic/classification errors and15 inherited warnings; no valid metadata was stripped to silence it. Full-suite ZIP/retry output is negative-fixture output.",
        "Writer and C3 current pixel scope is21/45 captures; remaining24 carry only the explicitly stated earlier evidence. GFM/local CSS and Windows Edge are not native Android/font/phone acceptance. Inherited 総 U+2EAF and the separate Android font issue remain open.",
        "Local signed-f58 archive verified11372 runtime hashes (+15/~7/-0) and four reproducible packages with11373 total files. Exact public signatures, current-SHA CI, GitHub ZIP and published-package receipts remain separate publication gates.",
        "Accepted delivery remains1071/1228 additions (1065 N1 plus six retained N2),157 absent until verified publication. The five reviewed candidates are not yet delivered; the overall mission remains incomplete.",
        "Private events/hidden reasoning, credentials, generated binaries and full proprietary publisher payloads are not published. Custody hashes do not establish another independent review.",
    ],
}
target = F / "b209-acceptance.json"
assert not target.exists()
raw = encode(acceptance)
target.write_bytes(raw)
print(json.dumps({"snapshot": FINAL, "learnerSnapshot": LEARNER, "articles": len(verdicts),
                  "reviewSegments": len(intervals), "responses": responses, "usages": usages,
                  "findings": len(findings), "sha256": sha(raw)}))
