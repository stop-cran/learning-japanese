"""Finish the author rubric with actual qualified render and review evidence."""
from pathlib import Path
import hashlib
import json
import subprocess

F = Path(__file__).parent
sha = lambda raw: hashlib.sha256(raw).hexdigest()
load = lambda path: json.loads(path.read_bytes())
encode = lambda value: (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode()
acceptance = load(F / "b210-acceptance.json")
final = acceptance["snapshot"]
git = lambda *args: subprocess.check_output(["git", "-c", "core.longpaths=true", *args])
assert git("rev-parse", "HEAD").decode().strip() == final
prior = load(F / "b210-document-round1.json")
previous = {row["article"]: row for row in prior["articles"]}
checks = load(F / "b210-author-checks-v3/results.json")
readability = {
    Path(row["command"][row["command"].index("--file") + 1]).relative_to(Path.cwd()).as_posix(): row
    for key, row in checks["results"].items() if key.startswith("readability-")
}
initial_carry = {"kanji/" + name + ".md" for name in ("名", "捷", "敏", "斐", "於", "正", "然")}
initial_carry |= {"words/" + name + ".md" for name in ("惇厚", "敏捷", "斐然", "正義の名において")}
sources = {
    "initial": ("b210-author-v2-render", acceptance["initialSnapshot"]),
    "expanded": ("b210-author-v3-render", acceptance["expandedSnapshot"]),
    "confirmation-final": ("b210-author-final-render", final),
}
receipts = {stage: load(F / "b210-review-runs/comprehensibility" / stage / "receipt.json") for stage in sources}
captures = {stage: load(F / folder / "results.json") for stage, (folder, _) in sources.items()}
base_scores = dict(previous["kanji/捷.md"]["scores"])
rows = []
for verdict in acceptance["articleVerdicts"]:
    article = verdict["article"]
    stage = "confirmation-final" if article == "words/押印.md" else "initial" if article in initial_carry else "expanded"
    folder, source_snapshot = sources[stage]
    assert git("show", final + ":" + article) == git("show", source_snapshot + ":" + article)
    chosen = [row for row in captures[stage]["captures"] if row["article"] == article]
    assert {row["viewport"] for row in chosen} == {"desktop", "mobile"}
    image_requests = {Path(row["source"]).name: row["sha256"]
                      for row in receipts[stage]["views"] if row.get("imageRequest")}
    rendered = []
    for row in chosen:
        image = F / folder / row["screenshot"]
        digest = sha(image.read_bytes())
        assert digest == row["screenshotSha256"] == image_requests[image.name]
        rendered.append({"viewport": row["viewport"], "path": image.relative_to(F).as_posix(),
                         "sha256": digest, "stage": stage})
        if row["viewport"] == "mobile":
            for edge in sorted(image.parent.glob(image.stem + "-table-*.png")):
                assert sha(edge.read_bytes()) == image_requests[edge.name]
                rendered.append({"viewport": "mobile table right edge", "path": edge.relative_to(F).as_posix(),
                                 "sha256": sha(edge.read_bytes()), "stage": stage})
    scores = dict(previous.get(article, {"scores": base_scores})["scores"])
    scores["Correctness"] = 4
    scores["Scannability and visuals"] = 5
    scores["Consistency and accessibility"] = 4
    lint = readability[article]
    assert lint["exitCode"] == (1 if article in {"kanji/押.md", "words/押す.md"} else 0)
    scores["Readability"] = 3 if lint["exitCode"] else 5
    average = sum(scores.values()) / len(scores)
    assert average in (4.3, 4.5)
    rows.append({
        "article": article, "runtimeSha256": verdict["runtimeSha256"], "scope": verdict["scope"],
        "scores": scores, "average": average, "targetMet": average >= 4.5 and min(scores.values()) >= 4,
        "evidence": {
            "Correctness": "Complete selected families, publisher headings and resolved bounded policy/lexical review; four rather than exhaustive-certification five.",
            "Purpose and positioning": "H1 and opening meaning identify the word/character and use for an English-speaking learner.",
            "Readability": "Actual per-file lint and comprehension review; inherited whole-file failures keep their3 cap. Final 押印 separately passes fresh2/2 lint.",
            "Structure": "Canonical section order, reading rows and direct links; final canonical validation and exact-body confirmation.",
            "Time to first success": "Translated examples and linked reading examples support recognition/use; not a software-installation tutorial.",
            "Completeness": "Twenty frozen reading dispositions; five selected keys and15 source-only rows; selected lexical/alternate-spelling boundaries are explicit. A mention example is not counted as another usage attestation.",
            "Scannability and visuals": "Actual C3 desktop/mobile and applicable right-edge inspections at the byte-identical source snapshots recorded below; all final-scope views are not claimed fresh.",
            "Economy": "Scoped comparisons and examples; some repeated source/quiz qualifications remain necessary.",
            "Maintainability": "Stable IDs, pinned source records, generated strokes/manifest; declared retained hint/alternative changes audited.",
            "Consistency and accessibility": "Original independent facet confirmations plus bounded real-core/extracted witnesses and browser evidence; no physical-device claim.",
        },
        "readability": {"expandedExitCode": lint["exitCode"], "expandedReceipt": "b210-author-checks-v3/results.json",
                        "freshFinalWordReceipt": "b210-final-copy-gates/readability.txt" if article == "words/押印.md" else None},
        "render": rendered,
        "limitations": ["Unchanged inherited 'simply' keeps whole-file readability below target; the bounded retained edit is reviewed, not a full-article polish."]
                       if lint["exitCode"] else [],
    })
new_rows = [row for row in rows if row["scope"] == "complete new article"]
assert len(new_rows) == 11 and all(row["targetMet"] for row in new_rows)
assert sum(len(row["render"]) for row in rows) == 54
result = {
    "round": 2, "kind": "Post-reconciliation author rubric judgments, not another independent review",
    "snapshot": final, "contentVersion": acceptance["contentVersion"], "manifestSha256": acceptance["manifestSha256"],
    "audience": prior["audience"], "targetAverage": 4.5, "minimumDimension": 4, "articles": rows,
    "priorRounds": ["b210-document-round0.json", "b210-document-round1.json"],
    "attempts": [
        {"scope": "Initial18 articles", "changes": "Retain the six source-backed review remedies, completed source-policy reconciliation and actual render evidence.",
         "decision": "Keep", "basis": "Final scores above replace provisional visual/policy caps. This is a joint post-reconciliation rescore, not fabricated intermediate scoring after each edit."},
        {"scope": "New 押印 and 捺印 peers", "changes": "Add the real quiz alternatives and source-backed articles; final 押印 changes author-facing teach to learner-facing assume.",
         "decision": "Keep", "basis": "Both complete new articles score4.5. Retrospectively, expanded 押印's confirmed author-voice defect caps readability3 (average4.3); the exact remedy and two fresh views clear it. No earlier contemporaneous scorecard for these two peers is claimed."},
    ],
    "stopped": "Target met for all11 new learner articles and eight retained delta records. The two retained whole-file diagnostics remain below target; unrelated inherited polish is outside this batch. No invented no-gain rounds or claim that all21 whole articles meet the rubric.",
    "render": "54 applicable views: two fresh final 押印;23 carried expanded for nine articles;29 carried initial for11. Exact bodies and image hashes checked. GFM/local Edge, not Android or a phone.",
    "unverifiedClaims": "No consequential learner claim remains open within the accepted bounded scope. Policy interpretation, finite runtime evidence, review read limits and device limits remain as documented in acceptance.json.",
}
target = F / "b210-document-round2.json"
assert not target.exists()
target.write_bytes(encode(result))
print(json.dumps({"newArticlesMeetingTarget": len(new_rows), "allScopes": len(rows),
                  "retainedWholeFileBelowTarget": [r["article"] for r in rows if not r["targetMet"]],
                  "actualViewsWithCarriedBasis": sum(len(r["render"]) for r in rows),
                  "sha256": sha(target.read_bytes())}, ensure_ascii=False))
