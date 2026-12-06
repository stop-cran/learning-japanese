"""Bind the writer's B206 reconciliation to completed, immutable review segments."""
import hashlib
import json
import subprocess
from collections import Counter
from datetime import datetime
from pathlib import Path

F, ROOT = Path(__file__).parent, Path.cwd()
INITIAL = "27f0c05ca057d1db4e4dd7b48db6dc40bda6da3e"
REVIEWED = "b53d172f397de43874395f39146358922d5bb5d0"
INTEGRATED = "426eef6f49fae0aafc96bca9f917b791cf03119d"
BASE = "12d2748770667f2a39a975d090d441b1b11e4733"
SELECTION = "20e595c19eafc868c33585278e17019ec2756234"
sha = lambda raw: hashlib.sha256(raw).hexdigest()
load = lambda path: json.loads(path.read_bytes())
rawgit = lambda *args: subprocess.check_output(["git", "-c", "core.longpaths=true", *args], cwd=ROOT)
assert rawgit("rev-parse", "HEAD").decode().strip() == INTEGRATED
assert not rawgit("status", "--porcelain").strip()
assert rawgit("diff", "--name-only", REVIEWED, INTEGRATED).decode().splitlines() == [
    "docs/n1-sources/batch-206-progress.json"]
manifest_raw = rawgit("show", REVIEWED + ":manifest.json")
assert manifest_raw == rawgit("show", INTEGRATED + ":manifest.json")
manifest = json.loads(manifest_raw)
assert manifest["contentVersion"] == "6a780488f52bc7e8"
models = {"correctness": "claude-opus-5.5", "consistency": "gpt-6.2-sol", "comprehensibility": "gemini-4-neon"}
families = {"correctness": "Anthropic", "consistency": "OpenAI", "comprehensibility": "Google"}
receipts, responses, usages, intervals = {}, {}, {}, []
for facet, model in models.items():
    stages = {"initial": "b206-review-runs"}
    if facet == "correctness":
        stages.update({"source-addendum": "b206-source-addendum-runs",
                       "qualification-addendum": "b206-qualification-addendum-runs"})
    stages["confirmation"] = "b206-fix-confirmation-runs"
    receipts[facet], responses[facet], usages[facet] = {}, {}, {}
    for stage, folder in stages.items():
        path, = (F / folder).glob(facet + "-*-receipt.json")
        payload = path.read_bytes()
        record = json.loads(payload)
        expected_snapshot = REVIEWED if stage == "confirmation" else INITIAL
        assert record["snapshot"] == expected_snapshot and record["facet"] == facet
        assert record["requestedModel"] == record["selectedModel"] == model
        assert record["maxCallsPerResponse"] == 1
        assert record["overlappingCalls"] == record["batchWrapperCalls"] == []
        log = (F.parent.parent / record["sessionId"] / "events.jsonl").read_bytes()
        offset = record.get("priorEventPrefixBytes", 0)
        if offset:
            assert sha(log[:offset]) == record["priorEventPrefixSha256"]
        segment = log[offset:offset + record["eventBytes"]]
        assert sha(segment) == record["eventSha256"]
        events = [json.loads(line) for line in segment.splitlines() if line.strip()]
        initial_delivery = None
        if record["commonMissing"]:
            assert facet == "correctness" and stage == "initial"
            assert set(record["commonMissing"]) == {"snapshot.txt"}
            initial_delivery = F / "b206-correctness-initial-delivery.json"
            supplement = load(initial_delivery)
            assert supplement["initialReceiptSha256"] == sha(payload)
            match, = [row for row in supplement["shellDeliveryMatches"]
                      if "sources/snapshot.txt" in row["fullTextMatches"]]
            finish, = [event["data"] for event in events
                       if event["type"] == "tool.execution_complete"
                       and event["data"]["toolCallId"] == match["toolCallId"]]
            output = finish["result"]["content"]
            assert finish["success"] and sha(output.encode()) == match["sha256"]
            snapshot_text = (F / "b206-packet-27f0c05ca057/snapshot.txt").read_text("utf-8").strip()
            assert snapshot_text in output.replace("\r\n", "\n")
        actual = dict(Counter(e["data"].get("model") for e in events if e["type"] == "assistant.message"))
        usage = dict(Counter(e["data"]["usage"].get("model") for e in events if e["type"] == "session.usage_record"))
        assert actual == record["observedResponseModels"] and set(actual) == set(usage) == {model}
        assert actual[model] == usage[model] > 0
        starts = [e["timestamp"] for e in events if e["type"] == "assistant.turn_start"]
        ends = [e["timestamp"] for e in events if e["type"] == "assistant.turn_end"]
        assert starts and ends
        intervals.append({"facet": facet, "stage": stage, "sessionId": record["sessionId"],
                          "start": min(starts), "end": max(ends)})
        refs = {"path": path.relative_to(F).as_posix(), "sha256": sha(payload)}
        if initial_delivery:
            refs.update(additionalDelivery=initial_delivery.relative_to(F).as_posix(),
                        additionalDeliverySha256=sha(initial_delivery.read_bytes()),
                        readCoverageClarification="The view-only receipt misses snapshot.txt; its complete text is independently matched in a successful shell result. The original receipt and supplement remain unchanged.")
        if stage == "confirmation":
            delivery_path, = (F / folder).glob(facet + "-delivery-*.json")
            delivery = load(delivery_path)
            assert delivery["receiptSha256"] == sha(payload)
            assert not delivery["missingRequiredTextLines"] and not delivery["missingFreshCaptures"]
            if facet == "comprehensibility":
                assert delivery["explicitImageBinaryResults"] == delivery["unchangedEncodedByteLengths"] == 6
            refs.update(delivery=delivery_path.relative_to(F).as_posix(),
                        deliverySha256=sha(delivery_path.read_bytes()))
        for number, item in enumerate(record["reports"], 1):
            report = path.parent / f"{facet}-report-{number}.md"
            assert sha(report.read_bytes()) == item["sha256"]
        assert len(record["reports"]) == 2
        receipts[facet][stage] = refs
        responses[facet][stage], usages[facet][stage] = actual[model], usage[model]
intervals.sort(key=lambda row: row["start"])
for before, after in zip(intervals, intervals[1:]):
    assert datetime.fromisoformat(before["end"]) <= datetime.fromisoformat(after["start"]), (before, after)
initial_images = load(F / "b206-comprehensibility-image-clarification.json")
assert initial_images["actualImageBinaryResults"] == 12 and initial_images["unchangedEncodedByteLengths"] == 5
archive = load(F / "b206-manifest-426eef6f49fa.json")
assert archive["snapshot"] == INTEGRATED and archive["verifiedRuntimeHashes"] == 11323
assert (archive["addedRuntimePaths"], archive["modifiedRuntimePaths"], archive["removedRuntimePaths"]) == (14, 3, 0)
assert load(F / "b206-final-package-426eef6f49fa/result.json")["exitCode"] == 0
assert all(row["exitCode"] == 0 for row in load(F / "b206-ledger-fix-checks/results.json"))

articles = [f"kanji/{kanji}.md" for kanji in "奎嬉孟宏宥"] + [
    "words/奎.md", "words/孟春.md", "words/宏壮.md", "words/宥める.md",
    "kanji/春.md", "kanji/壮.md", "words/うれしい.md",
]
changed = {"kanji/孟.md", "kanji/春.md", "words/宏壮.md"}
verdicts = []
for article in articles:
    payload = rawgit("show", REVIEWED + ":" + article)
    assert sha(payload.replace(b"\r\n", b"\n")) == manifest["files"][article]
    if article not in changed:
        assert payload == rawgit("show", INITIAL + ":" + article)
    basis = ("Bounded original-reviewer confirmations of the changed passages, plus carried initial evidence."
             if article in changed else
             "Initial verdicts carried under exact unchanged Git bytes; not a new read.")
    if article == "words/宏壮.md":
        basis += " Comprehensibility carries the unchanged body and original render; the new exclusion is confirmed by correctness and consistency."
    verdicts.append({
        "article": article, "runtimeSha256": manifest["files"][article],
        "correctness": "CLEAN", "consistencyQuizSafety": "CLEAN",
        "comprehensibility": "CLEAN", "scopedCoverage": "CLEAN",
        "scope": "retained delta and batch interactions" if article in {
            "kanji/春.md", "kanji/壮.md", "words/うれしい.md"} else "complete new article",
        "reviewBasis": basis,
    })

acceptance = {
    "schemaVersion": 1, "batch": 206, "initialSnapshot": INITIAL, "snapshot": REVIEWED,
    "integratedSnapshot": INTEGRATED, "baseCommit": BASE, "selectionBase": SELECTION,
    "manifestSha256": sha(manifest_raw), "contentVersion": manifest["contentVersion"],
    "reviewsAccepted": list(models), "actionableOpenFindings": [], "pendingReportClarifications": [],
    "articleVerdicts": verdicts, "receipts": receipts, "actualResponseAndUsageModels": models,
    "modelFamilies": families, "responseCounts": responses, "usageCounts": usages,
    "execution": {
        "reviewIntervals": intervals, "overlappingReviewIntervals": [],
        "maxDirectCallsPerResponse": 1, "overlappingToolCalls": [], "parallelWrapperCalls": [],
        "handoffs": "Writer checked the original App children idle before each next reviewer. Observed turns and calls are serial; this is not an OS process-exit assertion.",
        "provenanceLimit": "Launch selections and exposed actual response/usage labels agree. No undisclosed backend dispatch identity is inferred.",
    },
    "findings": [
        {
            "id": "C2-1", "severity": "Minor", "facet": "word Meaning quiz safety",
            "article": "words/宏壮.md", "lines": [8], "disposition": "resolved",
            "claim": "The original direct guard set omitted 莫大 despite overlapping displayed size glosses and observed full 宏壮-target exposure.",
            "change": "Add the direct 莫大 exclusion, leaving both titles and all readings unchanged.",
            "evidence": "Native23-pair red774 =768 bounded partial/neutral exposures +6 full 宏壮-target exposures; green0 across17664 guarded partial and6912 full draws. Full 莫大-target was0 before and after. Original correctness and consistency reviewers confirmed the bounded correction.",
            "confidence": "High in exposure and guard; the exclusion is conservative quiz safety, not a claim of Japanese synonymy.",
        },
        {
            "id": "C2-optional+C3-1+C3-2", "severity": "Minor", "facet": "comprehensibility",
            "articles": {"kanji/孟.md": [33, 40], "kanji/春.md": [28, 37]},
            "disposition": "resolved",
            "claim": "Standalone kanji references lacked the word lesson's seasonal/historical-recognition cue, particularly on retained N4 春.",
            "change": "Qualify both Readings rows and both Common words bullets as seasonal or historical writing.",
            "evidence": "All three original reviewers confirmed their assigned facets. Comprehensibility freshly inspected six desktop/mobile/right-table captures. These cues do not claim exclusivity, rarity or an obsolete seasonal sense.",
            "deduplication": "C2's optional observation and C3's two locations share one underlying concern; different labels and severity do not make a unique model discovery.",
            "confidence": "High in the localized omission and its correction.",
        },
    ],
    "reviewCorrections": [
        {"id": "C1-comparison-coverage", "disposition": "resolved",
         "evidence": "The original19/102 comparison counts were wrong. Its source addendum completes 大 and identifies24 complete bodies;97 packet bodies remain not fully reviewed. 壮大/広い actual bodies were not read; their dictionary comparisons are not cross-article validation."},
        {"id": "C1-mengzi-rationale", "disposition": "withdrawn",
         "evidence": "Proper-name status does not disqualify the spelling-side news2 support. C1 retracted that rationale; Nikkoku's olderもうじ and the native64/64 wrong-option control support the installed 孟春 choice instead."},
        {"id": "C1-register-unverified", "disposition": "withdrawn",
         "evidence": "C1's temporary UNVERIFIED overlooked JMdict1277960's explicit formal-or-literary flag. The final addendum restores CLEAN; Daijisen's silence on register is not a contradiction. No learner edit was needed."},
        {"id": "C1-macro-phonetic", "disposition": "resolved",
         "evidence": "Fresh Kanjipedia0002181100 gives 厷 as text in the phonetic analysis. The unviewed 字通 gaiji no longer leaves the claimed phonetic unsupported; no glyph-image inspection is invented."},
    ],
    "optionalDispositions": [
        {"source": "C1", "topic": "Honorific 子 in 孟子", "disposition": "optional", "action": "Unapplied; the existing warning against literal first-child translation remains."},
        {"source": "C1", "topic": "An attested seasonal phrase for 孟春", "disposition": "optional", "action": "Unapplied; safe metalinguistic examples were not reopened merely for polish."},
        {"source": "C1", "topic": "Additional 宥める/鎮める nuance", "disposition": "optional", "action": "Unapplied; existing overlap qualification remains sound."},
        {"source": "C1", "topic": "S17 source URL slug", "disposition": "optional", "action": "Preserve the historical observation. Its slug omits 八 but entry591810 resolves to the correct 二十八宿 heading; learner links already encode the correct heading."},
        {"source": "C3", "topic": "January/一月 link-label polish", "disposition": "optional", "action": "Unapplied and nonblocking; no missing meaning or wrong reading established."},
    ],
    "writerDiagnostics": [
        {"id": "stale-spring-exact-edit", "disposition": "resolved", "evidence": "The first post-review audit exited1 because the retained Spring after-text/hash still described the pre-cue edit. Signed docs-only426eef6 repairs that exact record; the new audit and validate both exit0. Runtime and manifest are unchanged from b53."},
        {"id": "reverse-bind-changed-set", "disposition": "resolved", "evidence": "The first carried-input helper omitted retained 春 from its raw changed-path expectation. V2 includes the observed six kanji plus 宏壮; all7862 reading-consumed records equal the prior input. This rebind is not a rerun."},
        {"id": "directory-delivery-audit", "disposition": "resolved", "evidence": "The new delivery auditor initially called read_bytes on a successful directory-view target. V2 records listings without file-read credit; C2's18 complete files and C3's7 complete files/six explicit image results then passed. This path-kind bug was not an access denial."},
    ],
    "verdictScopes": {
        "correctness": "Full initial12-article sample, all89 pinned families and24 complete comparison bodies after addenda. Fresh headed publisher checks replace selected carried claims; 嬉しい/嬉々/宥和/容 remain carried. The bounded fix confirmation used the complete actual diff plus grep, not a fresh full-body reread.",
        "consistency": "Full initial sample, allocations, reciprocity, source/manifest/accounting and finite Reading/Meaning evidence;40 packet comparison bodies plus actual 莫大. The confirmation read the full four-file common sample, supplementary family1476060, red/green artifacts and ledger repair, with independent exact-commit comparisons. No JVM rerun by the reviewer.",
        "comprehensibility": "Full initial sample and12 original visual plates; primary evidence only, not the84 other families or121 comparison bodies. The confirmation read the full bounded sample and inspected six original captures for the two changed prose bodies. Ten unchanged rendered bodies are carried.",
    },
    "limits": [
        "CLEAN is a bounded no-actionable-defect verdict, not exhaustive linguistic certification. The three reviewers share the identified initial sample but have different assigned facets; their results are not a model benchmark.",
        "Four secondary publisher claims remain carried as stated above. Reputable pinned primary evidence and fresh source addenda support the adjudicated claims; an unchanged source record is not a fresh publisher retrieval.",
        "Initial12 image requests each returned an explicit PNG result. Five encoded byte lengths match saved files; seven differ for an unestablished reason. Do not equate that with five deliveries or assert exact returned pixels. Six fresh confirmation images have explicit results and matching encoded lengths, still not proof of comprehension.",
        "Static Edge/GFM plus responsive-CSS captures do not establish native Android, system-font, accessibility, physical-phone or live-interaction acceptance. Android issue147 remains a separate pre-existing font/test limitation.",
        "Legacy reading_options exits1 and legacy lint exits1 with9 errors/5 warnings. They are preserved diagnostics, not clean gates. The current native fixed-pool/slot-fill evidence and current schema reconcile them; changed donors or arbitrary sparse states need rechecking. meta_scan exits0 with12 whole-run gaps and3 substring signals already dispositioned in the original author evidence, not a claim of zero warnings.",
        "The real JVM selector-fragment runs use documented stand-ins and serialization. Finite literal cases are not semantic completeness. The23-pair word suite reports17664 counterfactual draws separately from17664 guarded partial and6912 full draws; the counterfactual is not a pre-batch or guarded-success run.",
        "Word Reading reports1024 guarded draws/0 assertion violations plus a separate positive control for 孟子/もうじ. All11 WordCard fields are serialized, but Type grading and the15 existing typing_hint records are outside Reading/Meaning consumption and outside this acceptance.",
        "Earlier kanji native execution is carried under2050 unchanged headers. Reverse-word execution is carried under7862 equal consumed rows. The retained-kanji reverse analysis remains a selector port, not a fresh native reverse replay or exhaustive publisher audit.",
        "The corrected word runs executed before the learner commit on dirty initial HEAD; their5812 word hashes are bound to b53. This timing is preserved rather than relabeled as an execution on the later clean commit.",
        "Local indexed packages and the exact local Git archive pass at426eef6; they are not public delivery. Accepted accounting remains1055/1228 with173 absent until exact-SHA CI, GitHub signatures, immutable ZIP and published-package receipts are verified.",
        "Original reports, failed diagnostics and narrower confirmation scopes remain preserved. Private event transcripts, opaque image identifiers, generated binaries and full proprietary publisher pages are not publication artifacts.",
    ],
}
target = F / "b206-acceptance.json"
payload = (json.dumps(acceptance, ensure_ascii=False, indent=2) + "\n").encode()
if target.exists():
    assert target.read_bytes() == payload
else:
    target.write_bytes(payload)
print(json.dumps({"snapshot": REVIEWED, "integratedSnapshot": INTEGRATED, "articles": len(verdicts),
                  "responseCounts": responses, "usageCounts": usages, "serialSegments": len(intervals),
                  "actionableOpenFindings": [], "sha256": sha(payload)}))
