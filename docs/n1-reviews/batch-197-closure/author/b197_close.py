"""Archive B197 only after the three original reviewers confirm the exact correction."""
import hashlib
import json
import subprocess
from datetime import datetime
from pathlib import Path

f, root = Path(__file__).parent, Path.cwd()
initial = "76d44067bd16201e0c3f82b95dd9c040790925aa"
final = "0b179ddb4f7031845972d83c7326d1be561b1b88"
git = lambda *a: subprocess.check_output(
    ["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false", *a]).decode().strip()
h = lambda b: hashlib.sha256(b).hexdigest()
j = lambda v: (json.dumps(v, ensure_ascii=False, indent=2) + "\n").encode()
load = lambda p: json.loads(p.read_bytes())
ledger = root / "docs/n1-sources/batch-197-progress.json"
l = load(ledger)
base = l["baseCommit"]
assert git("rev-parse", "HEAD") == final and git("rev-parse", "HEAD^") == initial
assert git("rev-parse", "origin/main") == base == l["selectionBase"]
assert not git("status", "--porcelain") and not l["runtimePublished"]
assert l["status"] == "unreviewed draft"
acceptance = load(f / "b197-acceptance.json")
assert acceptance["snapshot"] == final and acceptance["actionableOpenFindings"] == []
assert acceptance["confirmationsAccepted"] == ["correctness", "consistency", "comprehensibility"]
out = root / "docs/n1-reviews/batch-197-closure"
assert not out.exists()
artifacts = {
    ".gitattributes": b"reports/** -text\nevidence/** -text\nauthor/** -text\n",
    "reconciliation.md": (f / "b197_reconciliation.md").read_bytes().replace(b"\r\n", b"\n"),
    "acceptance.json": j(acceptance),
}
recovery = load(f / "b197-serial-coverage-f6cbe7e6ef2e.json")
assert recovery["initialStrictSerialGate"] is False
assert recovery["cumulativeSerialDeliveryComplete"]
assert not recovery["requiredMissingSerialRanges"]
reports, intervals, undelivered_separators = [], [], []
image_dirs = {
    "initial": {"render": "b197-render-labels-fixed", "scroll": "b197-scroll-labels-fixed"},
    "confirmation": {"render": "b197-review-prose-render-proposed",
                     "scroll": "b197-review-prose-scroll", "sakugo-render": "b197-sakugo-render-f1"},
}
for stage, folder, snapshot in [
    ("initial", "b197-review-runs", initial), ("confirmation", "b197-confirmation-runs", final)
]:
    for facet, model in [
        ("correctness", "claude-opus-5.5"), ("consistency", "gpt-6.2-sol"),
        ("comprehensibility", "gemini-4-neon"),
    ]:
        rdir = f / folder
        candidates = list(rdir.glob(facet + "-*-receipt.json"))
        assert candidates, (stage, facet)
        p = max(candidates, key=lambda x: load(x)["eventBytes"])
        rec = load(p)
        assert rec["facet"] == facet and rec["snapshot"] == snapshot
        assert set(rec["observedResponseModels"]) == {model} and rec["selectedModel"] == model
        if rec["commonMissing"]:
            assert stage == "confirmation"
            for name, line_numbers in rec["commonMissing"].items():
                packet_file = f / "b197-confirm-0b179ddb4f70" / name
                lines = packet_file.read_text("utf-8-sig").splitlines()
                assert all(1 <= n <= len(lines) and not lines[n-1].strip() for n in line_numbers)
                undelivered_separators.append(dict(
                    facet=facet, file=name, lines=line_numbers, sha256=h(packet_file.read_bytes()),
                    disposition="Blank packet separators absent from tool output; NOT credited as delivered learner text."))
        if (stage, facet) == ("initial", "correctness"):
            assert rec["eventSha256"] == recovery["eventSha256"]
            assert rec["maxCallsPerResponse"] == 6 and len(rec["overlappingCalls"]) == 14
        else:
            assert rec["maxCallsPerResponse"] == 1 and not rec["overlappingCalls"]
        if stage == "confirmation":
            prior = max((f / "b197-review-runs").glob(facet + "-*-receipt.json"),
                        key=lambda x: load(x)["eventBytes"])
            assert rec["initialEventPrefixSha256"] == load(prior)["eventSha256"]
        intervals.extend((datetime.fromisoformat(t["start"]), datetime.fromisoformat(t["end"]),
                          rec["sessionId"], stage, facet, t["id"]) for t in rec["timings"])
        expected = 3 if stage == "initial" and facet != "comprehensibility" else 1
        assert len(rec["reports"]) == expected
        prefix = "reports/" + stage + "-" + facet
        artifacts[prefix + "-receipt.json"] = p.read_bytes()
        for i, rr in enumerate(rec["reports"], 1):
            payload = (rdir / (facet + "-report-" + str(i) + ".md")).read_bytes()
            assert h(payload) == rr["sha256"]
            name = prefix + (".md" if i == 1 else "-" + str(i) + ".md")
            artifacts[name] = payload
            reports.append(dict(stage=stage, facet=facet, responseModel=model, snapshot=snapshot,
                                report=name, sha256=h(payload), receipt=prefix+"-receipt.json",
                                receiptSha256=h(p.read_bytes())))
        for receipt in candidates:
            artifacts["reports/raw-" + stage + "-" + receipt.name] = receipt.read_bytes()
        for view in rec["views"]:
            if view.get("image"):
                zone, name = view["source"].split("/", 1)
                assert zone in image_dirs[stage], (stage, zone)
                payload = (f / image_dirs[stage][zone] / name).read_bytes()
                assert h(payload) == view["sha256"]
                artifacts["evidence/" + stage + "-" + zone + "/" + name] = payload

active = []
for start, end, session, stage, facet, call in sorted(intervals):
    active = [x for x in active if x[1] > start]
    assert all(x[2] == session for x in active), ("Cross-reviewer overlap", call, active)
    active.append((start, end, session, stage, facet, call))


def add(name, path):
    assert name not in artifacts or artifacts[name] == path.read_bytes()
    artifacts[name] = path.read_bytes()


for folder, prefix in [
    ("b197-packet-76d44067bd16", "initial-packet"),
    ("b197-mechanical-76d44067bd16", "initial-mechanical"),
    ("b197-remaining-counterparts-76d44067bd16", "initial-finite-complement"),
    ("b197-confirm-0b179ddb4f70", "confirmation-packet"),
    ("b197-pool-callers-3944f78a8a81", "native-callers"),
    ("b197-evidence", "author-regressions"),
    ("b197-author-rounds", "author-rounds"),
]:
    for p in (f / folder).rglob("*"):
        if p.is_file():
            add("evidence/" + prefix + "/" + p.relative_to(f / folder).as_posix(), p)
for stage, folder, failures in [
    ("author-initial", "b197-gates-initial", {"audit": 1, "reading_options": 1, "lint": 1}),
    ("padding-fixed", "b197-gates-padding-fixed", {"reading_options": 1, "lint": 1}),
    ("labels-fixed", "b197-gates-labels-fixed", {"reading_options": 1, "lint": 1}),
    ("corrected", "b197-gates-review-0b179ddb", {"reading_options": 1, "lint": 1}),
]:
    assert {k: v for k, v in load(f / folder / "results.json").items() if v} == failures
    for p in (f / folder).iterdir():
        if p.is_file():
            add("evidence/" + stage + "-gates/" + p.name, p)
for name in [
    "b197-serial-coverage-fa236532c40c.json", "b197-serial-coverage-f6cbe7e6ef2e.json",
    "b197-complement-delivery-67ff295319fb.json",
    "b197-correctness-reconciliation-initial.json", "b197-consistency-reconciliation-initial.json",
    "b197-reading-caller-reachability.json", "b197-word-reading-proof.json",
    "b197-review-source-sakugo.json", "b197-review-integration.json", "b197-review-integration.diff",
    "b197-review-commit-0b179ddb4f70.json", "b197-review-kanji-meaning-proof.json",
    "b197-review-meaning-delta.json", "b197-review-meaning-regressions.json",
    "b197-meta-qualified-457ee0351e52080b.json", "b197-glyph-delta-0b179ddb4f70.json",
    "b197-manifest-0b179ddb4f70.json", "b197-package-check-0b179ddb4f70.txt",
    "b197-readability-457ee0351e52080b.json", "b197-review-validate.txt",
    "b197-review-manifest-build.txt",
]:
    add("evidence/" + name, f / name)
for name in [
    "b197_integrate_review.py", "b197_commit_review.py", "b197_review_pair_regressions.py",
    "b197_review_meaning_checks.py", "b197_confirm_packet.py", "b197_receipt.py",
    "b197_serial_coverage.py", "b197_glyph_delta.py", "b197_review_readability.py",
    "b197_review_draft_preview.py", "b197_review_prose_preview.py", "b197_review_scroll.py",
    "b197_close.py",
    "b197_complement_delivery.py",
]:
    add("author/" + name, f / name)
m = load(root / "manifest.json")
assert m["contentVersion"] == "457ee0351e52080b"
proof = load(f / "b197-manifest-0b179ddb4f70.json")
assert proof["snapshot"] == final and proof["contentVersion"] == m["contentVersion"]
assert proof["verifiedRuntimeHashes"] == 11121 and not proof["missingOrMismatchedRuntimePaths"]
assert not load(f / "b197-glyph-delta-0b179ddb4f70.json")["matches"]
for preview, rendered in [
    ("b197-review-prose-preview", "b197-review-prose-render-proposed"),
    ("b197-sakugo-preview", "b197-sakugo-render-f1"),
]:
    add("evidence/" + preview + "/inventory.json", f / preview / "inventory.json")
    data = load(f / rendered / "results.json")
    add("evidence/" + rendered + "/results.json", f / rendered / "results.json")
    for capture in data["captures"]:
        p = f / rendered / capture["screenshot"]
        assert h(p.read_bytes()) == capture["screenshotSha256"]
        add("evidence/" + rendered + "/" + p.name, p)
scroll = load(f / "b197-review-prose-scroll/results.json")
assert len(scroll["records"]) == 6
assert all(r["returnedToStart"] and all(c["fits"] for c in r["after"]["lastColumn"])
           for r in scroll["records"])
for p in (f / "b197-review-prose-scroll").iterdir():
    if p.is_file():
        add("evidence/changed-body-scroll/" + p.name, p)
reviewed_paths = git("diff", "--name-only", base, final).splitlines()
reviewed_paths = [p for p in reviewed_paths if p.startswith(("kanji/", "words/", "strokes/", "articles/"))
                  or p == "manifest.json"]
artifacts["author/b197-integration-evidence.json"] = j(dict(
    reviewedSnapshot=final, integratedSnapshot=final, baseCommit=base, merged=False,
    reviewedPaths=reviewed_paths, limits="No integration merge needed; upstream still equals selection base."))
artifacts["evidence/undelivered-blank-separators.json"] = j(undelivered_separators)
prov = dict(schemaVersion=1, batch=197, governingIssue=60, baseCommit=base,
    selectionBase=l["selectionBase"], initialSnapshot=initial, reviewedSnapshot=final,
    contentVersion=m["contentVersion"],
    reviewIdentity="B197 original Opus/GPT/Gemini facets plus bounded original-reviewer confirmations",
    reports=reports, reconciliation="reconciliation.md",
    reconciliationSha256=h(artifacts["reconciliation.md"]), runtimePublished=False,
    serialReview=dict(originalCorrectnessPassSerial=False, cumulativeRecoveryVerified=True,
                      strictConfirmationPasses=True, crossReviewerToolOverlap=False,
                      method="Actual per-tool intervals, excluding batched/overlapping reads from correctness recovery credit."),
    evidence={n: h(b) for n, b in artifacts.items() if n.startswith("evidence/")},
    limits="Pre-publication record. Actual response models and matched returned ranges, not comprehension. "
           "Retain original serial failures, all reports and red raw diagnostics; no native/device certification.")
artifacts["provenance.json"] = j(prov)
artifacts["capture-inventory.json"] = j(dict(
    snapshot=final, files={n: {"sha256": h(b), "bytes": len(b)} for n, b in artifacts.items()},
    limits="Exact retained bytes; excludes this self-describing inventory. Not a linguistic review."))
l.update(status="review closed; publication pending", initialSnapshot=initial, reviewedSnapshot=final,
    integratedSnapshot=final, integration={"merged": False, "upstream": base},
    review={"closure": "../n1-reviews/batch-197-closure/provenance.json",
            "acceptance": "Scoped acceptance after three facet reviews and original-reviewer confirmations; "
                          "initial correctness nonserial failures retained with cumulative serial recovery. See reconciliation.md."})
l["reviewCorrections"]["status"] = "Confirmed by original reviewers; see closure acceptance and reconciliation."
l["accounting"].pop("localUnreviewedDrafts")
l["accounting"]["reviewedAwaitingPublicationAtClosure"] = 10
l["limits"] = [
    "All22 frozen reading rows retained:14 selected and8 recognition-only. Source absence is not invalidity.",
    "Raw reading_options remains red for the conservative 錯/おく candidate-superset diagnostic; raw lint remains25 errors/49 warnings. Five exclusion-notes warnings are nonfatal. These are not reported as passing.",
    "Initial correctness review was nonserial, with one further two-call response. All required ranges were recovered serially by the same reviewer; cumulative recovery is not a fully serial initial pass or a fresh blind review.",
    "The こう and おく custom-pool witnesses remain portability limits. Exact current callers with complete content do not present those reduced pools; selector ports/input bindings are not native/device runs.",
    "Printed word tiers are approximations; sampled outside-tier labels and forward-specific meaning claims remain qualified. Direct exclusions are not transitive cliques.",
    "No native-speaker, Android/phone or font acceptance; no publication until exact CI, immutable ZIP and anonymous packages are verified. Private #73 repair and Android#147 remain separate.",
]
for name, data in artifacts.items():
    p = out / name
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(data)
    assert p.read_bytes() == data
ledger.write_bytes(j(l))
print(json.dumps(dict(artifacts=len(artifacts), reports=len(reports), runtimePublished=False,
                      reviewedSnapshot=final)))
