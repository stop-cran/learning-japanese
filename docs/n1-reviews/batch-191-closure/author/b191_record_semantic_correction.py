"""Record measured fixes while keeping independent confirmation pending."""
from pathlib import Path
import hashlib
import json

root = Path.cwd()
files = Path(__file__).parent


def load(path):
    return json.loads(path.read_bytes())


def save(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")


green = load(files / "b191-semantic-pairs-green.json")
assert all(green["directExclusions"].values())
assert all(row["currentHits"] == 0 for row in green["cases"])
assert all(row["currentWrongChoiceCounts"] == [2] for row in green["cases"] if row["pool"] == "partial")
assert all(row["currentBothHits"] == 0 for row in green["neutralCases"])
assert not any(row["newObservedLabels"] for row in green["cases"])
gate_path = files / "b191-gates-semantic-correction"
gates = load(gate_path / "results.json")
assert gates == {
    "audit": 0, "quiz_safety": 0, "reading_exposure": 0, "reading_options": 0,
    "lint": 1, "meta_scan": 0, "word_quiz": 0, "budget": 0, "grammar": 0,
}
assert (gate_path / "lint.txt").read_bytes() == (
    files / "b191-gates-review-correction-remaining/lint.txt").read_bytes()
tests = (files / "b191-semantic-correction-tests.txt").read_text("utf-8-sig")
assert "Ran 488 tests" in tests and "\nOK\n" in tests
ledger_path = root / "docs/n1-sources/batch-191-progress.json"
ledger = load(ledger_path)
correction = ledger["sources"]["semanticReviewCorrection"]
correction["status"] = "Source-verified and corrected with passing bounded regressions; independent correction confirmation pending."
correction["greenEvidence"] = {
    "artifact": "b191-semantic-pairs-green.json",
    "sha256": hashlib.sha256((files / "b191-semantic-pairs-green.json").read_bytes()).hexdigest(),
    "historicalHead": green["head"],
    "binding": "The captured working-file hashes bind the metadata-only correction; the recorded HEAD predates its commit and is not relabeled.",
    "partialAndFullPoolForbiddenDraws": 0,
    "partialPoolWrongChoiceCounts": [2],
    "neutralCoPlacementDraws": 0,
    "newObservedLabelsInTheNamedTargetSamples": [],
    "limits": green["limits"],
}
save(ledger_path, ledger)

state_path = files / "b191-app-review-state.json"
state = load(state_path)
reviewer = state["reviewers"]["gpt-semantic"]
receipt = load(files / "b191-review-runs/gpt-semantic-addendum-receipt.json")
assert receipt["requiredPayloadDeliveryComplete"]
assert receipt["responseModelCounts"] == {"gpt-6.2-sol": 44}
assert len(receipt["views"]) == 23 and not receipt["overlappingToolCalls"]
reviewer.update(
    status="seven-word semantic addendum complete; three direct-pair fixes applied and reproduced; same-reviewer confirmation pending",
    addendumReceipt="b191-review-runs/gpt-semantic-addendum-receipt.json",
    verifiedAddendumResponseModel="gpt-6.2-sol",
    addendumReportSha256="2f7360e48b00e295cc8b29a178384e23a391c72e624decd51014ad6ed257eda0",
)
save(state_path, state)

reconciliation_path = files / "b191-reconciliation-state.json"
reconciliation = load(reconciliation_path)
assert not any(row["id"].startswith("gpt-semantic-") for row in reconciliation["findings"])
reconciliation["status"] = "All assigned seven-word semantic material reviewed; original findings resolved; three further direct pairs corrected, pending independent confirmation."
reconciliation["residualSemanticScope"].update(
    status="Completed by the narrowed addendum; not a retroactive full read of the initial broad packet.",
    gap="No unread assigned narrowed payload ranges remain. Two findings, covering three pairs, require correction confirmation.",
    clearedWords=["託す", "詐欺", "詐称", "詠む", "朗詠"],
    correctedPendingConfirmation=["胸襟", "襲う"],
    addendum="b191-review-runs/gpt-semantic-addendum-1.md",
    deliveryReceipt="b191-review-runs/gpt-semantic-addendum-receipt.json",
)
for identifier, word, comparisons, claim in (
    ("gpt-semantic-1", "襲う", ["叩く", "突く"],
     "Both comparison words have a documented attack sense compatible with the unqualified English prompt."),
    ("gpt-semantic-2", "胸襟", ["気"],
     "The unqualified feelings component overlaps 気's documented feelings sense; idiom interchangeability is not claimed."),
):
    reconciliation["findings"].append({
        "id": identifier, "severity": "moderate", "facet": "quiz safety",
        "paths": [f"words/{word}.md:4,8"] + [f"words/{other}.md" for other in comparisons],
        "claim": claim, "status": "corrected; independent confirmation pending",
        "appliedRemedy": "Added only the named direct exclusions; no title, reading, body or other metadata change.",
        "pairs": [[word, other] for other in comparisons],
        "evidence": [
            "b191-review-runs/gpt-semantic-addendum-1.md",
            "b191-semantic-followup-families.xml",
            "b191-semantic-pairs-red.json",
            "b191-semantic-pairs-green.json",
        ],
        "limits": "Bounded native-order Python-port samples, not native Android execution or exhaustive random reachability.",
    })
reconciliation["limits"][0] = (
    "Initial partial reports remain preserved. The complete narrowed addendum closes the seven semantic holds "
    "but identified two further findings; no combined batch acceptance before their correction confirmation."
)
save(reconciliation_path, reconciliation)
print(json.dumps({
    "forbiddenDraws": 0, "neutralCoPlacement": 0, "partialWrongChoices": 2,
    "tests": 488, "legacyLintBytesUnchanged": True, "confirmationPending": True,
}))
