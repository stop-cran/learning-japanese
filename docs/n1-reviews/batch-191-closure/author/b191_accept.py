"""Record bounded review acceptance only after the final audited confirmation."""
from pathlib import Path
import hashlib
import json
import subprocess

files = Path(__file__).parent
head = "51515e9e48ed152f025eb3b07f7d7057a01b2db1"


def load(path):
    return json.loads(path.read_bytes())


def save(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")


assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == head
assert not subprocess.check_output(["git", "status", "--porcelain"]).strip()
out = files / "b191-acceptance.json"
assert not out.exists(), out
report_dispositions = {
    "claude-initial-1.md": "Correctness and scoped coverage for the complete initial shared sample; supplied source evidence, not fresh web checks. Unchanged teaching claims carry forward; no fresh Claude confirmation is claimed.",
    "gpt-initial-1.md": "Partial initial consistency/quiz review, preserving two findings and unverified scopes; never a stand-alone sign-off.",
    "gpt-addendum-1.md": "Four scoped-source holds resolved; broader semantic review still incomplete. Cumulative execution receipt, not 134 additional turns.",
    "gpt-semantic-initial-1.md": "Original findings resolved; 38 article verdicts closed; seven semantic holds and 65 incomplete literal-delivery sources remain in this historical report.",
    "gpt-semantic-addendum-1.md": "All seven assigned semantic holds examined through the complete narrowed packet; five word verdicts closed and two further findings covering three pairs established.",
    "gpt-semantic-confirmation-1.md": "All three new direct-pair remedies confirmed on the final signed snapshot with changed-scope regressions checked. Remaining verdicts are inherited, not freshly repeated.",
    "grok-initial-1.md": "Comprehensibility and scoped coverage for all 45 initial articles; one 朗 finding and explicit image-reading limits.",
    "grok-confirmation-1.md": "朗 comprehension finding resolved; scoped coverage retained. Other initial verdicts inherited; no correctness or quiz-safety approval.",
}
models = {"claude": "claude-sonnet-5.5", "gpt": "gpt-6.2-sol", "grok": "grok-4.7"}
seen = set()
receipts = []
for path in sorted((files / "b191-review-runs").glob("*-receipt.json")):
    record = load(path)
    family = path.name.split("-")[0]
    assert set(record["responseModelCounts"]) == {models[family]}
    assert record["maxToolCallsPerResponse"] == 1 and not record["overlappingToolCalls"]
    if path.name != "gpt-semantic-initial-receipt.json":
        assert not record["missingCommonPayloadLines"]
    else:
        assert record["partialArchiveExplicitlyAllowed"]
        assert len(record["missingCommonPayloadLines"]) == 65
    for report in record["reports"]:
        data = (files / "b191-review-runs" / report["file"]).read_bytes()
        assert hashlib.sha256(data).hexdigest() == report["sha256"]
        assert report["file"] in report_dispositions
        seen.add(report["file"])
    receipts.append(path.name)
assert seen == set(report_dispositions)
final = load(files / "b191-review-runs/gpt-semantic-confirmation-receipt.json")
assert final["snapshot"] == head
assert final["requiredPayloadDeliveryComplete"] and len(final["requiredPacketPayloads"]) == 17
assert final["responseModelCounts"] == {"gpt-6.2-sol": 23}
assert final["reports"][0]["sha256"] == "01215bb46552005f60d28fc8d74f228d96cf3c2c60a716322ef1d70f5fce31a7"

state_path = files / "b191-app-review-state.json"
state = load(state_path)
state["reviewers"]["gpt-semantic"].update(
    status="complete; final corrections independently confirmed; reports and delivery/model audits saved; child archived and no matching process remains",
    confirmationReceipt="b191-review-runs/gpt-semantic-confirmation-receipt.json",
    verifiedConfirmationResponseModel="gpt-6.2-sol",
    confirmationReportSha256=final["reports"][0]["sha256"],
    archivedAt="2026-12-03T12:39:36.007Z",
)
save(state_path, state)
reconciliation_path = files / "b191-reconciliation-state.json"
reconciliation = load(reconciliation_path)
reconciliation["firstCorrectionSnapshot"] = reconciliation["correctionSnapshot"]
reconciliation["correctionSnapshot"] = head
reconciliation["contentVersion"] = "a02c8e8048d0ca6c"
reconciliation["status"] = "All established findings resolved; bounded assigned facets closed. Publication is separately gated."
for row in reconciliation["findings"]:
    if row["id"].startswith("gpt-semantic-"):
        row["status"] = "resolved"
        row["confirmation"] = "The original semantic reviewer confirmed all three direct-pair remedies and found no actionable changed-scope regression on 51515e9e48ed152f025eb3b07f7d7057a01b2db1."
        row["evidence"] += [
            "b191-review-runs/gpt-semantic-confirmation-1.md",
            "b191-review-runs/gpt-semantic-confirmation-receipt.json",
        ]
    elif row["id"] == "gpt-1":
        row["remaining"] = "None for this finding; the separately recorded seven-word scope and its later corrections are now closed."
        row["evidence"][0] += " at the original reviewed snapshot fca8ad2e48d4a892fa5272d3510eb670d62a1e45"
reconciliation["residualSemanticScope"].update(
    status="CLEAN within the assigned narrowed scope; all two further findings resolved.",
    gap="None in the assigned scope. This does not retroactively complete every original broad-packet read.",
    clearedWords=["胸襟", "襲う", "託す", "詐欺", "詐称", "詠む", "朗詠"],
    correctedPendingConfirmation=[],
    confirmation="b191-review-runs/gpt-semantic-confirmation-1.md",
)
reconciliation["limits"][0] = "Historical partial reports retain their original unverified scopes and literal-delivery limits. Later bounded work closes the assigned gaps; it is not a new exhaustive whole-batch read."
save(reconciliation_path, reconciliation)
panel = load(files / "b191-panel-state.json")
articles = panel["commonNewArticles"] + panel["commonReusedArticles"]
assert len(articles) == len(set(articles)) == 45
limits = [
    "CLEAN is scoped editorial acceptance, not exhaustive correctness or arbitrary-pool certification.",
    "Actual response models and delivered ranges are audited. Initial partial reports and the continuation's 65 incomplete source deliveries remain preserved; later narrowed work does not rewrite them.",
    "No native-speaker, native Android or phone acceptance. Deferred Android font work remains separate until N1 authoring completes.",
    "Named Python-port pools and samples are not exhaustive random reachability. Nine latent reading collisions and the additional name-only Starter-plus-one case remain disclosed.",
    "The raw legacy linter reports 31 errors and 53 warnings and is separately reconciled, not called passing.",
    "Prior-version renders are retained with exact body continuity. Horizontal table scrolling was exercised, but touch discoverability and every individual screenshot were not independently reviewed.",
    "The author score baseline was retrospective. Later source additions and metadata-only fixes do not imply a fresh complete correctness or comprehensibility review.",
    "GitHub signing, exact-SHA CI, immutable ZIP and publicly downloadable packages are separate publication gates.",
]
save(out, {
    "snapshot": head, "preClosureHead": head, "contentVersion": "a02c8e8048d0ca6c",
    "actionableUnresolved": [], "consequentialUnverified": [],
    "normalArchivalAuthorized": True, "acceptedReviewers": list(models),
    "reviewIdentity": "Blind serial Desktop App facets: claude-sonnet-5.5 correctness/scoped coverage; gpt-6.2-sol consistency/quiz safety/scoped coverage, with preserved partial reports and completed narrowed follow-ups; grok-4.7 comprehensibility/scoped coverage. Actual response models audited.",
    "reportDispositions": report_dispositions, "receipts": receipts,
    "verdicts": {
        article: {facet: "CLEAN" for facet in (
            "correctness", "scopedCoverage", "comprehensibility", "boundedConsistencyQuizSafety")}
        for article in articles
    },
    "reconciliation": "b191-reconciliation.md", "limits": limits,
})
print(json.dumps({"snapshot": head, "articles": 45, "reports": len(seen),
                  "receipts": len(receipts), "actionableUnresolved": 0, "publicationPending": True}))
