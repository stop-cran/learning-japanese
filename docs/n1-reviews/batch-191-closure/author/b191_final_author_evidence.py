"""Bind the retained author assessment and actual renders to unchanged prose."""
from pathlib import Path
import hashlib
import json
import subprocess

import yaml

files = Path(__file__).parent
head = "51515e9e48ed152f025eb3b07f7d7057a01b2db1"
rendered = "6addb7535f4eed4299e389316620d6cf31bc8fec"
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == head
assert not subprocess.check_output(["git", "status", "--porcelain"]).strip()
out = files / "b191-document-final-assessment.json"
assert not out.exists(), out


def load(name):
    return json.loads((files / name).read_bytes())


def article(ref, path):
    value = subprocess.check_output(["git", "show", ref + ":" + path]).decode("utf-8").replace("\r\n", "\n")
    _, meta, body = value.split("---", 2)
    return yaml.safe_load(meta), body


panel = load("b191-panel-state.json")
paths = panel["commonNewArticles"] + panel["commonReusedArticles"]
assert len(paths) == len(set(paths)) == 45
continuity = {}
for path in paths:
    old_meta, old_body = article(rendered, path)
    new_meta, new_body = article(head, path)
    assert old_body == new_body
    assert {k: v for k, v in old_meta.items() if k != "quiz_exclusions"} == {
        k: v for k, v in new_meta.items() if k != "quiz_exclusions"}
    continuity[path] = hashlib.sha256(new_body.encode("utf-8")).hexdigest()

original = load("b191_document_scorecard.json")
scores = original["attempts"][-1]["scores"]
assert min(scores.values()) >= 4 and sum(scores.values()) / len(scores) == 4.5
render = load("b191-render-review-correction/results.json")
scroll = load("b191-scroll-review-correction/results.json")
assert render["contentVersion"] == scroll["contentVersion"] == "03c1b0775e1f8160"
assert len(scroll["records"]) == 25
assert all(row["returnedToStart"] and all(cell["fits"] for cell in row["after"]["lastColumn"])
           for row in scroll["records"])
manifest = json.loads(subprocess.check_output(["git", "show", head + ":manifest.json"]))
checks = load("b191-gates-semantic-correction/results.json")
assert {key for key, code in checks.items() if code != 0} == {"lint"}
green = load("b191-semantic-pairs-green.json")
assert all(row["currentHits"] == 0 for row in green["cases"])
result = {
    "batch": 191, "snapshot": head, "contentVersion": manifest["contentVersion"],
    "audience": original["audience"], "scope": original["scope"],
    "target": original["target"], "scale": original["scale"],
    "originalAssessment": {
        "file": "b191_document_scorecard.json",
        "sha256": hashlib.sha256((files / "b191_document_scorecard.json").read_bytes()).hexdigest(),
        "preservedUnchanged": True,
        "roundZero": original["roundZero"], "attempts": original["attempts"],
    },
    "currentAssessment": {
        "scores": scores, "average": 4.5,
        "decision": "Retain the author rubric scores; no score increase or new prose is manufactured for metadata-only fixes.",
        "changesSinceInitialAssessment": [
            "The reviewed 朗 paragraph now explicitly distinguishes the selected ほが.らか from linked but unselected ロウ.",
            "託す/送る and the three later semantic pairs have direct exclusions with bounded red/green evidence.",
            "Three additional complete pinned comparison families and their original-baseline article hashes are recorded.",
        ],
        "evidence": [
            "b191-reading-regressions-corrected-green.json",
            "b191-document-checks-review-correction/results.json",
            "b191-semantic-pairs-red.json", "b191-semantic-pairs-green.json",
            "b191-semantic-correction-validation.txt", "b191-semantic-correction-tests.txt",
        ],
    },
    "render": {
        "actualRenderedSnapshot": rendered, "actualRenderedContentVersion": "03c1b0775e1f8160",
        "currentSnapshotBodyContinuity": continuity,
        "renderer": original["render"]["renderer"],
        "desktop": {"width": 1280, "height": 900},
        "mobile": {"width": 390, "height": 844},
        "records": [
            "b191-render-review-correction/results.json",
            "b191-scroll-review-correction/results.json",
            "b191-review-runs/grok-confirmation-1.md",
        ],
        "visualEvidence": "Prior complete desktop/mobile captures and contact-sheet inspection are retained, with a later exact 朗 correction check. The author also inspected corrected desktop-06, mobile-06 and mobile-06-right. The Grok confirmation records its four actual image reads. All 25 kanji tables were mechanically wheel-scrolled to their complete right edge and back.",
        "unresolvedRenderFailures": [],
        "limits": "These are the actual prior-version captures, not relabeled current captures. Every current article body and non-exclusion metadata field matches that rendered snapshot. At 390px the third column is initially clipped and requires horizontal scrolling. No Android, phone or touch-discovery acceptance is claimed.",
    },
    "stoppingReason": "Author target already met; unchanged prose and reading inputs preserve the scoped assessment. Independent correction confirmation is tracked separately rather than replaced by this author score.",
    "limits": original["limits"] + [
        "The raw legacy linter still reports 31 errors and 53 warnings; exact output is unchanged and separately reconciled. It is not described as passing.",
        "The original round-zero scores were retrospective. The carried scores are self-assessment, not calibrated linguistic confidence or a fresh full independent review.",
    ],
}
out.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({
    "snapshot": head, "unchangedRenderedBodies": len(continuity),
    "authorAverage": 4.5, "retainedScrolledTables": 25, "newCaptureClaimed": False,
}))
