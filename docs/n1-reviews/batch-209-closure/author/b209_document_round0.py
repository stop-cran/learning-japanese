"""Preserve author rubric judgments for the exact first draft before corrections."""
from pathlib import Path
import hashlib
import json

F = Path(__file__).parent
OUT = F / "b209-document-round0.json"
assert not OUT.exists()
snapshot = F / "b209-draft-v1"
inventory = json.loads((snapshot / "inventory.json").read_bytes())
checks = json.loads((F / "b209-author-checks-v1" / "results.json").read_bytes())
assert checks["contentVersion"] == "b1c0d0d1e058aff6"
articles = sorted(n for n in inventory if n.endswith(".md"))
assert len(articles) == 19 and set(articles) == set(checks["articleBindings"])
dimensions = [
    "Correctness", "Purpose and positioning", "Readability", "Structure",
    "Time to first success", "Completeness", "Scannability and visuals",
    "Economy", "Maintainability", "Consistency and accessibility",
]
problem_paths = {"words/忠恕.md", "words/惇厚.md", "words/惣菜.md",
                 "words/思惟.md", "words/慧眼.md", "words/おかず.md"}
rows = []
for index, name in enumerate(articles):
    raw = snapshot.joinpath(*name.split("/")).read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    assert digest == inventory[name]["sha256"] == checks["articleBindings"][name]
    scores = [4, 5, 5, 5, 4, 4, 3, 4, 5, 4]
    limitations = ["Desktop/mobile rendering not yet inspected; visual dimension capped at 3."]
    lint = checks["results"][f"readability-{index:02d}"]
    if lint["exitCode"]:
        scores[2] = 3
        limitations.append("Actual readability lint flags 'simply'; revision pending.")
    if name in problem_paths:
        scores[0] = scores[9] = 3
        limitations.append("Type spelling/reading boundaries or the observed 忠恕/惇厚 choice collision need correction; source recognition is not grader acceptance.")
    if name == "words/惣菜.md":
        limitations.append("Replace the unrelated 副食 ID in the comparison list with actual 主食 entry 1325640.")
    rows.append({
        "article": name, "sha256": digest,
        "scope": "Complete new article" if name.startswith(("kanji/恕", "kanji/悌", "kanji/惇",
                  "kanji/惟", "kanji/惣", "kanji/慧")) or name.startswith("words/") and name != "words/おかず.md"
                  else "Retained changed passages and direct batch interactions, not full prior-content certification",
        "scores": dict(zip(dimensions, scores)), "average": sum(scores) / len(scores),
        "targetMet": False, "limitations": limitations, "readabilityRun": lint,
        "evidence": {
            "Correctness": "Frozen source metadata and complete selected families checked; real native diagnostics distinguish source truth from quiz behavior.",
            "Purpose and positioning": "H1 gives spelling/meaning; opening paragraph states the relevant use.",
            "Readability": "Actual per-file lint plus direct author reading; failure caps applied.",
            "Structure": "Required learner sections appear in canonical order.",
            "Time to first success": "A translated word example or linked reading example is available before reference qualifications; no executable software tutorial is claimed.",
            "Completeness": "Scoped vocabulary task and all frozen reading dispositions are present; no exhaustive history or personal-name scope.",
            "Scannability and visuals": "Raw headings/tables inspected; viewport inspection pending.",
            "Economy": "Short examples and bounded comparisons; essential source/quiz qualifications add some repetition.",
            "Maintainability": "Stable identities and canonical manifest; pinned lexical families and headed publisher sources.",
            "Consistency and accessibility": "Canonical validation passed; native gaps and pending visual checks remain explicitly limited.",
        },
    })
OUT.write_text(json.dumps({
    "round": 0, "audience": "English-speaking learners recognizing N1 characters through real vocabulary",
    "targetAverage": 4.5, "minimumDimension": 4, "kind": "Author rubric judgments, not independent review",
    "contentVersion": checks["contentVersion"], "manifestSha256": checks["manifestSha256"],
    "articles": rows, "render": {"desktop": "pending", "mobile": "pending"},
    "next": "Correct the measured native/citation gaps and two lint failures, then rescore and inspect both viewports.",
}, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print("Preserved round-zero scores for 19 scoped articles; render and corrections still pending.")
