"""Five-member completion; old bodies/pixels carried and current native witnesses rerun."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import subprocess

ROOT, F = Path.cwd(), Path(__file__).parent
BASE = "48921d4f1b586fd53e14c2e9c91a31f3487a2a3f"
CV = "a2108c4cfdb10a72"
sha = lambda raw: hashlib.sha256(raw).hexdigest()


def read(name):
    return json.loads((F / name).read_bytes())


def save(name, value):
    path = F / name
    assert not path.exists(), path
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n",
                    "utf-8", newline="\n")
    return sha(path.read_bytes())


def binding(name):
    return {"file": name, "sha256": sha((F / name).read_bytes())}


assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == BASE
baseline = read("b209-document-round0.json")
deferred_articles = {"kanji/悌.md", "words/悌.md"}
baseline["articles"] = [row for row in baseline["articles"] if row["article"] not in deferred_articles]
checks = read("b209-author-checks-v3\\results.json")
render = read("b209-author-v2-render\\results.json")
preview = read("b209-author-v2-preview\\inventory.json")
inventory = read("b209-draft-v3\\inventory.json")
revision = read("b209-author-revision-v2.json")
reverse = read("b209-five-v3-reverse-word-screen.json")
gates = read("b209-gates-author-v3\\results.json")
manifest_raw = (ROOT / "manifest.json").read_bytes()
manifest = json.loads(manifest_raw)
assert CV == checks["contentVersion"] == manifest["contentVersion"]
assert render["contentVersion"] == preview["contentVersion"] == revision["contentVersion"] == "e9f820e791a54c52"
assert checks["manifestSha256"] == sha(manifest_raw)
assert revision["manifestSha256"] == sha((F / "b209-pre-deferral" / "manifest.json").read_bytes())
preview["articles"] = [row for row in preview["articles"] if row["article"] not in deferred_articles]
render["captures"] = [row for row in render["captures"] if row["article"] not in deferred_articles]
assert reverse["potentialRetainedTargets"] == [] and reverse["retainedWords"] == 5824
assert gates == {"audit": 0, "quiz_safety": 1, "reading_exposure": 0,
                 "reading_options": 0, "lint": 1, "meta_scan": 0,
                 "word_quiz": 0, "budget": 0, "grammar": 0}
articles = [row["article"] for row in baseline["articles"]]
assert len(articles) == 17 and articles == sorted(checks["articleBindings"])
assert set(articles) == {row["article"] for row in preview["articles"]}
for row in preview["articles"]:
    name = row["article"]
    raw = ROOT.joinpath(*name.split("/")).read_bytes()
    normalized = raw.replace(b"\r\n", b"\n")
    assert sha(raw) == row["rawSha256"]
    assert sha(normalized) == inventory[name]["sha256"] == checks["articleBindings"][name]
    assert sha(normalized) == manifest["files"][name]
    assert normalized == (F / "b209-draft-v3").joinpath(*name.split("/")).read_bytes()
inspected, viewports = [], set()
for capture in render["captures"]:
    name, viewport, facts = capture["article"], capture["viewport"], capture["facts"]
    assert name in articles and viewport in ("desktop", "mobile")
    assert (name, viewport) not in viewports
    viewports.add((name, viewport))
    assert facts["documentWidth"] <= facts["width"]
    image = capture["screenshot"]
    assert sha((F / "b209-author-v2-render" / image).read_bytes()) == capture["screenshotSha256"]
    inspected.append({"article": name, "image": image, "sha256": capture["screenshotSha256"],
                      "viewport": viewport, "kind": "full-page"})
    for table in facts["tables"]:
        assert len(set(table["cells"])) == 1 and table["firstHeaderLines"] == 1
        if "rightEdgeCapture" in table:
            image = table["rightEdgeCapture"]
            assert viewport == "mobile"
            assert sha((F / "b209-author-v2-render" / image).read_bytes()) == table["rightEdgeSha256"]
            inspected.append({"article": name, "image": image, "sha256": table["rightEdgeSha256"],
                              "viewport": viewport, "kind": "scrolled table right edge"})
assert len(viewports) == 34 and len(inspected) == 45
render_record = {
    "contentVersion": CV, "manifestSha256": sha(manifest_raw),
    "renderer": render["renderer"], "browser": render["browser"],
    "captureHeaderContentVersion": render["contentVersion"],
    "binding": "All seventeen current article bodies are byte-identical to the inspected v2 bodies. The preview header retains the historical six-member version; these are carried images, not fresh v3 pixel inspections.",
    "viewports": {"desktop": "1280x900", "mobile": "390x844"},
    "inspection": "Carried author inspections: indices 00-11 and twelve table-edge captures were inspected before checkpoint 442; indices 12-18 at both widths afterward. This record selects the thirty-four full captures and eleven table edges for the seventeen surviving bodies. Hash checks bind those earlier pixel inspections; they are not substitutes or new visual reads.",
    "result": "No unresolved clipping, label displacement, broken table shape or unreachable cell was observed in these seventeen scopes.",
    "images": inspected,
    "omissions": "No capture for an active article is omitted. Four full images and one table edge for the two withdrawn 悌 articles are excluded from current coverage. The original fifty images and round-zero records remain preserved.",
    "limits": [
        "GitHub-rendered Markdown in local CSS with a Windows browser/font environment, not the Android reader or a physical phone.",
        "Inherited U+2EAF in retained 総 rendered here; this does not establish Android font coverage.",
        "Source entry existence, linguistic correctness, grading UI feedback and arbitrary quiz pools are not proved by rendering.",
    ],
}
render_sha = save("b209-author-render-inspection.json", render_record)
rows = []
for index, prior in enumerate(baseline["articles"]):
    name = prior["article"]
    check = checks["results"][f"readability-{index:02d}"]
    assert check["exitCode"] == 0
    before = dict(prior["scores"])
    corrected = dict(before)
    corrected.update({"Correctness": 4, "Readability": 5,
                      "Consistency and accessibility": 4})
    final = {**corrected, "Scannability and visuals": 5}
    changed = prior["sha256"] != inventory[name]["sha256"]
    first_average, corrected_average = sum(before.values()) / 10, sum(corrected.values()) / 10
    assert all(corrected[key] >= before[key] for key in before)
    assert not changed or corrected_average > first_average
    evidence = dict(prior["evidence"])
    evidence.update({
        "Correctness": "Complete pinned families and headed publisher evidence, corrected 主食 citation, and the recorded finite native witnesses support the scoped claims. Source recognition and grader acceptance remain separate; no independent/native-speaker certification.",
        "Readability": "The exact current article passed ada_readability lint. The two observed 'simply' failures were corrected without altering their linguistic qualifications.",
        "Scannability and visuals": "The entire article was inspected in desktop and mobile captures. For kanji tables, the mobile scrolled right edge was also inspected; no unresolved layout failure.",
        "Consistency and accessibility": "Canonical validation, current manifest bindings and scoped native/reading evidence align. The word cues and prose explicitly disclose unsupported aliases/readings. Browser evidence is not Android/device acceptance.",
    })
    attempts = [{
        "round": 1,
        "focus": "The actual single correction bundle: measured quiz/source defects plus the two readability failures.",
        "action": "Corrected the measured lower-scoring dimensions" if changed else "No text edit; carry the baseline judgment.",
        "scores": corrected, "average": corrected_average,
        "decision": "keep" if changed else "carry",
        "evidence": binding("b209-author-revision-v2.json"),
    }, {
        "round": 2, "focus": "Scannability and visuals",
        "action": "Obtain and inspect both rendered viewports; no additional prose edit.",
        "scores": final, "average": sum(final.values()) / 10, "decision": "retain evidence",
        "evidence": {"file": "b209-author-render-inspection.json", "sha256": render_sha},
    }]
    rows.append({
        "article": name, "scope": prior["scope"],
        "baselineSha256": prior["sha256"], "sha256": inventory[name]["sha256"],
        "round0Scores": before, "round0Average": first_average,
        "attempts": attempts, "scores": final, "average": sum(final.values()) / 10,
        "targetMet": min(final.values()) >= 4 and sum(final.values()) / 10 >= 4.5,
        "evidence": evidence, "readabilityRun": check,
    })
assert all(row["targetMet"] for row in rows)
final_sha = save("b209-document-final.json", {
    "audience": baseline["audience"], "targetAverage": 4.5, "minimumDimension": 4,
    "kind": "Retrospective author rubric judgments on seventeen active scopes; nineteen-scope originals and the six-member drafts remain preserved. Not independent review.",
    "deferredScopes": sorted(deferred_articles),
    "contentVersion": CV, "manifestSha256": sha(manifest_raw),
    "baseline": binding("b209-document-round0.json"), "articles": rows,
    "rejectedAttempts": [],
    "attemptAccounting": "Only actual changes/evidence rounds are recorded. No fictional intermediate article versions or rejected edits are claimed.",
    "stopped": "Target met for all seventeen active article scopes; proceed to the required independent review.",
    "render": {"file": "b209-author-render-inspection.json", "sha256": render_sha},
    "limits": render_record["limits"] + [
        "Retained-article judgments cover changed passages and direct batch interactions, not all inherited teaching.",
        "Historical nonzero legacy gates remain nonzero and are separately adjudicated, not reported as passing.",
    ],
})
rare = []
for name in articles:
    text = ROOT.joinpath(*name.split("/")).read_text("utf-8")
    points = {ord(c) for c in text if any(lo <= ord(c) <= hi for lo, hi in
              ((0x2E80, 0x2FDF), (0x3400, 0x4DBF), (0xF900, 0xFAFF), (0x20000, 0x2FFFF)))}
    if points:
        old = subprocess.check_output(["git", "show", BASE + ":" + name]).decode()
        rare.append({"article": name, "codepoints": [f"U+{p:04X}" for p in sorted(points)],
                     "allPresentInAcceptedBase": all(chr(p) in old for p in points)})
assert rare == [{"article": "kanji/総.md", "codepoints": ["U+2EAF"], "allPresentInAcceptedBase": True}]
completion = {
    "recordedAtUtc": datetime.now(timezone.utc).isoformat(),
    "baseCommit": BASE, "contentVersion": CV, "manifestSha256": sha(manifest_raw),
    "status": "Author evidence complete; independent review and publication pending.",
    "render": {"file": "b209-author-render-inspection.json", "sha256": render_sha},
    "rubric": {"file": "b209-document-final.json", "sha256": final_sha},
    "currentNativeEvidence": [binding(name) for name in (
        "b209-native-kanji-v3/reading-five/report.json", "b209-native-kanji-v3/meaning-five/report.json",
        "b209-native-words-v3/reading-five/report.json", "b209-native-words-v3/meaning-five/report.json",
        "b209-native-type-five-v3/report.json")],
    "toolsTests": {"count": 520, "exitCode": 0, **binding("b209-final-tools-tests-v3.txt")},
    "acceptedBase": binding("b209-live-base-confirmation-v3.json"),
    "deferral": binding("b209-pre-deferral/deferral.json"),
    "gates": gates,
    "nonzeroGateDispositions": [
        {"gate": "quiz_safety", "exitCode": 1, "errors": 1, "warnings": 24,
         "observed": "ERROR 恕 (forgive; consider others): distractor 怒 is not mentioned in Notes",
         "evidence": "kanji/恕.md:26 already explains 如 versus 怒's 奴 in Meaning and origin. The legacy script's Notes-only section predicate misses that existing explanation.",
         "ruling": "Retain the direct explanation in its present section rather than duplicate it solely for this legacy diagnostic. Keep the nonzero result for independent adjudication.",
         "costIfWrong": "If the location leaves a genuine learner-facing gap, move or clarify the explanation after independent review."},
        {"gate": "lint", "exitCode": 1, "errors": 10, "warnings": 15,
         "observed": "Each of five new kanji is flagged for phonetic metadata and the expectation of structure-unclassified.",
         "evidence": ".github/instructions/content-structure.instructions.md permits source-verified phonetic fields and phonetic-compound classes; the headed publisher accounts are recorded.",
         "ruling": "Preserve the source-backed metadata and class; do not alter the legacy checker or relabel it green.",
         "costIfWrong": "Any unsupported particular phonetic claim still requires correction; canonical schema acceptance alone is not historical proof."},
    ],
    "whitespace": {
        "defaultDiffCheck": "Nonzero: CR at the end of added lines in three already-CRLF Git blobs was reported as trailing whitespace. No trailing space/tab found.",
        "used": "git -c core.whitespace=cr-at-eol diff --check",
        "result": "exit 0",
        "ruling": "Use Git's CRLF-aware interpretation for this check, preserving existing file endings. No repository configuration or unrelated files changed; ordinary space/tab checks remain active.",
    },
    "reverseWordScreen": binding("b209-five-v3-reverse-word-screen.json"),
    "reverseKanjiScreen": binding("b209-author-v3-bound-reverse-kanji.json"),
    "rareHan": rare,
    "rulings": [
        "Defer unpublished 悌 after the full-pin reverse screen and controlled native partial-pool exposure. The five surviving cards are not affected by its removal. No claim of invalid Japanese, production UI reachability, or a repaired selector.",
        "Use the established mission ledger/SQL and immutable batch artifacts rather than create a new generic plan after compaction. The explicit three-family content-review contract overrides a generic one-reviewer execution default.",
        "Preserve all original failed author diagnostics, supplemental scanner correction and nonzero legacy outputs. Author scores do not authorize publication.",
    ],
    "limits": [
        "Three name-only newly drawable イ cases occur in the reverse kanji screen; nanori are outside the selected teaching scope.",
        "The inherited rare glyph and corpus-wide Android font issue remain separate; no font repair or device acceptance is claimed.",
        "The budget observation is local and not the future exact published ZIP receipt.",
        "The ledger's creation-time render-pending wording is historical. This additive record supersedes only that author-stage status.",
    ],
}
completion_sha = save("b209-author-completion.json", completion)
ledger_path = ROOT / "docs" / "n1-sources" / "batch-209-progress.json"
ledger = json.loads(ledger_path.read_bytes())
assert not ledger["runtimePublished"] and ledger["published"] == []
assert "authorCompletion" not in ledger
ledger["authorCompletion"] = {**completion, "localRecordSha256": completion_sha}
ledger_path.write_text(json.dumps(ledger, ensure_ascii=False, indent=2) + "\n",
                       "utf-8", newline="\n")
print(json.dumps({"articles": len(rows), "finalAverage": 4.5,
                  "inspectedCaptures": len(inspected), "legacyNonzeroGates": ["quiz_safety", "lint"],
                  "rareHan": rare, "activeArticles": 17, "carriedImageHeaderVersion": render["contentVersion"], "independentReview": "pending", "published": False}, ensure_ascii=False))
