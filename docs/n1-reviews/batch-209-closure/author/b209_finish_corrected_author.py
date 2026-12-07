"""Record the actual correction bundle, inspected pixels, and current checks."""
from copy import deepcopy
from datetime import datetime, timezone
from pathlib import Path
import hashlib
import json
import re
import subprocess

ROOT, F = Path.cwd(), Path(__file__).parent
INITIAL = "b844f9b66ce9a01855f5dd07a466ca3d22f22e1e"
CV = "dd8ea675258e6a6f"
sha = lambda raw: hashlib.sha256(raw).hexdigest()


def read(name):
    return json.loads((F / name).read_bytes())


def binding(name):
    return {"file": name, "sha256": sha((F / name).read_bytes())}


def save(name, value):
    path = F / name
    assert not path.exists(), path
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n",
                    "utf-8", newline="\n")
    return binding(name)


assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == INITIAL
correction = read("b209-review-correction-v1.json")
checks = read("b209-author-checks-v4/results.json")
preview = read("b209-review-corrected-v1-preview/inventory.json")
render = read("b209-review-corrected-v1-render/results.json")
prior_rubric = read("b209-document-final.json")
prior_render = read("b209-author-render-inspection.json")
prior_completion = read("b209-author-completion.json")
inventory = read("b209-draft-v4/inventory.json")
gates = read("b209-gates-review-corrected-v1/results.json")
manifest_raw = (ROOT / "manifest.json").read_bytes()
manifest = json.loads(manifest_raw)
assert CV == manifest["contentVersion"] == checks["contentVersion"]
assert CV == preview["contentVersion"] == render["contentVersion"] == correction["contentVersion"]
assert sha(manifest_raw) == checks["manifestSha256"] == correction["manifestSha256"]
assert gates == {"audit": 0, "quiz_safety": 0, "reading_exposure": 0,
                 "reading_options": 0, "lint": 1, "meta_scan": 0,
                 "word_quiz": 0, "budget": 0, "grammar": 0}
changed = set(correction["changedArticles"])
articles = sorted(checks["articleBindings"])
assert len(articles) == 17 and len(changed) == 8 and changed < set(articles)
assert set(articles) == {row["article"] for row in prior_rubric["articles"]}
assert len(inventory) == 22
for name, item in inventory.items():
    normalized = ROOT.joinpath(*name.split("/")).read_bytes().replace(b"\r\n", b"\n")
    assert sha(normalized) == item["sha256"] == manifest["files"][name]
for row in preview["articles"]:
    name = row["article"]
    raw = ROOT.joinpath(*name.split("/")).read_bytes()
    normalized = raw.replace(b"\r\n", b"\n")
    assert sha(raw) == row["rawSha256"]
    assert sha(normalized) == checks["articleBindings"][name] == manifest["files"][name]
    assert normalized == (F / "b209-draft-v4").joinpath(*name.split("/")).read_bytes()

fresh_images, fresh_viewports, all_viewports = [], set(), set()
for capture in render["captures"]:
    name, viewport, facts = capture["article"], capture["viewport"], capture["facts"]
    assert name in articles and viewport in ("desktop", "mobile")
    assert (name, viewport) not in all_viewports
    all_viewports.add((name, viewport))
    assert facts["documentWidth"] <= facts["width"]
    image = capture["screenshot"]
    assert sha((F / "b209-review-corrected-v1-render" / image).read_bytes()) == capture["screenshotSha256"]
    if name in changed:
        fresh_viewports.add((name, viewport))
        fresh_images.append({"article": name, "image": image, "sha256": capture["screenshotSha256"],
                             "viewport": viewport, "kind": "full-page"})
    for table in facts["tables"]:
        assert len(set(table["cells"])) == 1 and table["firstHeaderLines"] == 1
        if "rightEdgeCapture" in table:
            image = table["rightEdgeCapture"]
            assert viewport == "mobile"
            assert sha((F / "b209-review-corrected-v1-render" / image).read_bytes()) == table["rightEdgeSha256"]
            if name in changed:
                fresh_images.append({"article": name, "image": image, "sha256": table["rightEdgeSha256"],
                                     "viewport": viewport, "kind": "scrolled table right edge"})
carried_images = [image for image in prior_render["images"] if image["article"] not in changed]
for image in carried_images:
    assert sha((F / "b209-author-v2-render" / image["image"]).read_bytes()) == image["sha256"]
for row in prior_rubric["articles"]:
    name = row["article"]
    if name not in changed:
        assert row["sha256"] == checks["articleBindings"][name]
assert len(all_viewports) == 34 and len(fresh_viewports) == 16
assert len(fresh_images) == 21 and len(carried_images) == 24
render_record = {
    "contentVersion": CV, "manifestSha256": sha(manifest_raw),
    "renderer": render["renderer"], "browser": render["browser"],
    "viewports": {"desktop": "1280x900", "mobile": "390x844"},
    "freshImageDirectory": "b209-review-corrected-v1-render",
    "freshImagesInspected": fresh_images,
    "freshPixelScope": "All eight changed articles at both widths, plus the five changed kanji mobile table right edges: 21 actual pixel inspections in the preceding author turn.",
    "carriedImageDirectory": "b209-author-v2-render",
    "carriedImages": carried_images,
    "carriedPixelScope": "Nine byte-identical article bodies: their 18 full-page and six mobile table-edge inspections are carried from the initial author record, not fresh reads.",
    "priorInspection": binding("b209-author-render-inspection.json"),
    "freshDomCheck": "All 34 current full-page captures have bounded document width and consistent table cells. All current screenshot hashes verified; DOM/hash checks are not pixel inspections.",
    "freshUninspectedCaptures": 24,
    "result": "No unresolved clipping, label displacement or unreachable table content was observed in the inspected scopes. The current 忠恕 heading wraps readably on mobile.",
    "limits": prior_render["limits"] + [
        "The carried images retain their historical e9f820e791a54c52 page header; only their unchanged article bodies are carried. Fresh images have the current dd8ea675258e6a6f header.",
        "Independent correction confirmation is pending. This record preserves author observations, not reviewer acceptance.",
    ],
}
render_ref = save("b209-corrected-author-render-inspection.json", render_record)

caps = {
    "kanji/恕.md": {"Consistency and accessibility": 3},
    "kanji/惇.md": {"Consistency and accessibility": 3},
    "kanji/惣.md": {"Readability": 3},
    "kanji/慧.md": {"Consistency and accessibility": 3},
    "words/忠恕.md": {"Correctness": 3, "Consistency and accessibility": 3},
    "words/惇厚.md": {"Correctness": 3, "Consistency and accessibility": 3},
    "words/惣菜.md": {"Correctness": 3, "Consistency and accessibility": 3},
}
baseline_reasons = {
    "kanji/厚.md": "The source-headword clarification supports the same coherent correction bundle. No independently demonstrated new defect or per-file numerical gain is manufactured.",
    "kanji/恕.md": "The comparison was outside the required Notes section; the original legacy-gate dismissal was reconsidered.",
    "kanji/惇.md": "The initial sparse-pool witness exposed the two missing direct meaning safeguards.",
    "kanji/惣.md": "The standalone reading table used the undefined term source-only.",
    "kanji/慧.md": "The addendum and subsequent source/controlled-pool checks established two further direct meaning comparisons.",
    "words/忠恕.md": "The original clue, declared cross-Type alternative and teaching distinction did not agree.",
    "words/惇厚.md": "The original spelling cue contradicted its cross-Type acceptance; dictionary headword and teaching spelling also needed clearer separation.",
    "words/惣菜.md": "The original 惣-only cue contradicted the accepted おかず alternative.",
}
rows = []
for index, prior in enumerate(prior_rubric["articles"]):
    name = prior["article"]
    assert name == articles[index]
    check = checks["results"][f"readability-{index:02d}"]
    assert check["exitCode"] == 0
    before = {**prior["scores"], **caps.get(name, {})}
    final = dict(prior["scores"])
    evidence = dict(prior["evidence"])
    evidence.update({
        "Correctness": "The source-headword distinction and bounded practice clues now match the recorded sources and native probes. No frequency ranking or independent confirmation is claimed.",
        "Readability": "Current article passes readability lint; source-only is explicitly defined on every new kanji. Optional terminology polish is not treated as a defect.",
        "Scannability and visuals": "Both widths and any mobile reading-table edge are covered: freshly inspected for the eight changed texts, byte-bound carried inspections for the other nine.",
        "Consistency and accessibility": "The final 49 Kanji Meaning pairs, 33 Word Meaning pairs, explicit meal cues and three Type grading changes have current finite witnesses. Actual Android UI and arbitrary pools remain outside this evidence.",
    })
    rows.append({
        "article": name, "scope": prior["scope"],
        "baselineSha256": prior["sha256"], "sha256": checks["articleBindings"][name],
        "round0Scores": before, "round0Average": sum(before.values()) / 10,
        "baselineEvidence": baseline_reasons.get(name, "No correction to this article; retain the initial scoped judgment and unchanged-body evidence."),
        "attempts": [{
            "round": 1, "focus": "One actual eight-article review-correction bundle",
            "action": "Correct the evidenced source, cue, safeguard and definition issues; verify the final rendering." if name in changed else "No text edit; carry the byte-identical scoped judgment.",
            "scores": final, "average": sum(final.values()) / 10,
            "decision": "keep as part of the improving batch bundle" if name in changed else "carry",
            "correction": binding("b209-review-correction-v1.json"), "render": render_ref,
        }],
        "scores": final, "average": sum(final.values()) / 10,
        "targetMet": min(final.values()) >= 4 and sum(final.values()) / 10 >= 4.5,
        "evidence": evidence, "readabilityRun": check,
    })
before_average = sum(row["round0Average"] for row in rows) / len(rows)
after_average = sum(row["average"] for row in rows) / len(rows)
assert after_average > before_average and all(row["targetMet"] for row in rows)
rubric_ref = save("b209-corrected-document-final.json", {
    "audience": prior_rubric["audience"], "targetAverage": 4.5, "minimumDimension": 4,
    "kind": "Retrospective author scoring of the actual review-correction bundle. Baseline defects are reconstructed from immutable b844 and the preserved reports; these scores were not authored before the edits and are not independent review.",
    "contentVersion": CV, "manifestSha256": sha(manifest_raw),
    "originalRubric": binding("b209-document-final.json"), "articles": rows,
    "batchAverageBefore": before_average, "batchAverageAfter": after_average,
    "rejectedAttempts": [], "attemptAccounting": "One real correction bundle, including its completed checks. No fictional intermediate edits, rejected attempts or extra numerical gain for unchanged text.",
    "stopped": "Author target met; original-reviewer correction confirmation remains pending.",
    "render": render_ref, "limits": render_record["limits"],
})

native_names = (
    "b209-native-kanji-v4/reading-corrected-v1/report.json",
    "b209-native-kanji-v4/meaning-corrected-v1/report.json",
    "b209-native-words-v3/reading-corrected-v1/report.json",
    "b209-native-words-v3/meaning-corrected-v1/report.json",
    "b209-native-type-review-corrected-v1/report.json",
)
for name in native_names[:4]:
    native = read(name)
    assert native["contentVersion"] == CV and native["manifestSha256"] == sha(manifest_raw)
    assert native["exitCode"] == 0
assert len(correction["type"]["gradeChanges"]) == 3
for name, count in (("b209-tools-correction-green.txt", 523), ("b209-audit-regression-green.txt", 118)):
    text = (F / name).read_text("utf-8")
    assert re.search(rf"(?m)^Ran {count} tests in ", text) and re.search(r"(?m)^OK\s*$", text)
reverse_word = read("b209-correction-v4-reverse-word-screen.json")
reverse_kanji = read("b209-correction-v4-bound-reverse-kanji.json")
assert not reverse_word["potentialRetainedTargets"] and not reverse_kanji["newNonNameReadingCollisions"]
for report in (reverse_word, reverse_kanji):
    assert report["currentContentVersion"] == CV and report["currentManifestSha256"] == sha(manifest_raw)
completion = deepcopy(prior_completion)
completion.update({
    "recordedAtUtc": datetime.now(timezone.utc).isoformat(),
    "initialSnapshot": INITIAL, "contentVersion": CV, "manifestSha256": sha(manifest_raw),
    "status": "Corrected author evidence complete; original-reviewer confirmation and publication pending.",
    "previousAuthorCompletion": binding("b209-author-completion.json"),
    "correction": binding("b209-review-correction-v1.json"),
    "render": render_ref, "rubric": rubric_ref,
    "currentNativeEvidence": [binding(name) for name in native_names],
    "toolsTests": {"count": 523, "exitCode": 0, **binding("b209-tools-correction-green.txt")},
    "targetedAuditTests": {"count": 118, "exitCode": 0, **binding("b209-audit-regression-green.txt")},
    "redEvidence": binding("b209-audit-regression-red.txt"),
    "gates": gates,
    "nonzeroGateDispositions": [row for row in prior_completion["nonzeroGateDispositions"] if row["gate"] == "lint"],
    "legacyGateCorrection": "The initial Notes-only quiz_safety dismissal was reconsidered. Moving the existing 恕 contrast to Notes resolves that diagnostic; the corrected quiz_safety gate exits 0. The original nonzero evidence and original author ruling remain preserved.",
    "reverseWordScreen": binding("b209-correction-v4-reverse-word-screen.json"),
    "reverseKanjiScreen": binding("b209-correction-v4-bound-reverse-kanji.json"),
    "limits": [
        "Author reconciliation is not original-reviewer acceptance. The C1 frequency inference remains unsupported and has not been adopted.",
        "Three name-only newly drawable イ cases remain outside the selected teaching scope; no nanori certification.",
        "Local budget and render observations are not exact GitHub archive delivery, published-package verification, Android UI, font or physical-phone acceptance.",
        "The initial author record is historical, not evidence that the review-discovered defects were absent.",
    ],
})
completion_ref = save("b209-corrected-author-completion.json", completion)
ledger_path = ROOT / "docs" / "n1-sources" / "batch-209-progress.json"
ledger = json.loads(ledger_path.read_bytes())
assert not ledger["runtimePublished"] and not ledger["published"] and not ledger["reviewClosed"]
assert ledger["authorCompletion"]["contentVersion"] == prior_completion["contentVersion"]
ledger["authorCompletion"] = {**completion, "localRecordSha256": completion_ref["sha256"]}
ledger["reviewCorrection"]["authorCompletion"] = completion_ref
ledger["reviewCorrection"]["status"] = completion["status"]
ledger["reviewCorrection"]["completionNote"] = "The standalone initial correction record is immutable. Its pending-render/final-witness wording is historical; the additive corrected-author record binds the completed current evidence."
ledger_path.write_text(json.dumps(ledger, ensure_ascii=False, indent=2) + "\n",
                       "utf-8", newline="\n")
print(json.dumps({"contentVersion": CV, "articles": len(rows),
                  "rubricBefore": before_average, "rubricAfter": after_average,
                  "freshInspectedImages": len(fresh_images), "carriedInspectedImages": len(carried_images),
                  "tests": 523, "legacyNonzeroGates": ["lint"],
                  "confirmation": "pending", "published": False}, ensure_ascii=False))
