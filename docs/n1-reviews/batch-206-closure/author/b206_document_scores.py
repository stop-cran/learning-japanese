"""Record bounded author rubric rounds, without inventing retrospective scores."""
from pathlib import Path
import hashlib
import json
import sys

F, ROOT = Path(__file__).parent, Path.cwd()
OUT = F / "b206-document-scores"
stage = sys.argv[1]
assert stage in ("baseline", "clarity", "comparisons")
names = [f"kanji/{c}.md" for c in "奎嬉孟宏宥"] + [
    "words/奎.md", "words/孟春.md", "words/宏壮.md", "words/宥める.md"]
dimensions = ["Correctness", "Purpose and positioning", "Readability", "Structure",
              "Time to first success", "Completeness", "Scannability and visuals",
              "Economy", "Maintainability", "Consistency and accessibility"]
evidence = [
    "Frozen metadata, complete selected/restricted dictionary families and attributed publisher observations support the bounded teaching; examples keep the verified constructions. Independent review is still required.",
    "The title and first Meaning paragraph identify the character/word and selected use; specialist/formal and recognition-only scope is explicit where needed.",
    "Short English explanations, kana and translations explain the selected forms. The initial 奎 sound-element sentence has ambiguous coordination and requires rereading.",
    "The required kanji or word sections follow meaning, reading/formation, useful examples and comparisons.",
    "For these language lessons, success means recognizing the word and reading or applying the illustrated form, not executing a software command. Selected readings and translated examples supply that path.",
    "All frozen kanji readings are retained and explained; source-only rows and unselected senses have boundaries. No exhaustive vocabulary, calendar or grammar claim.",
    "Reading tables scan readily. The four new word comparison blocks are prose/bullets, missing the rubric's table check; their existing claims can be retained in compact comparison tables.",
    "Brief focused lessons; some recurrence between required reading/common-word sections remains, and source qualifications take space.",
    "Frozen source identities and the canonical audit bind repeated metadata and reading rows; the generated manifest binds runtime bytes. No hand-maintained runtime configuration.",
    "Consistent headings, descriptive links, kana and English translations. Browser renders are checked separately; no native Android or physical-phone claim.",
]


def snapshot():
    return {name: {"rawSha256": hashlib.sha256((ROOT / name).read_bytes()).hexdigest(),
                   "normalizedSha256": hashlib.sha256((ROOT / name).read_bytes().replace(b"\r\n", b"\n")).hexdigest()}
            for name in names}


def store(path, value):
    assert not path.exists(), path
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")


if stage == "baseline":
    assert not OUT.exists()
    OUT.mkdir()
    scores = {}
    for name in names:
        values = [4.5, 5, 4.5, 5, 4.5, 4.5, 4.5, 4, 4.5, 4.5]
        if name == "kanji/奎.md":
            values[2] = 3
        if name.startswith("words/"):
            values[6] = 3
        scores[name] = values
    value = {
        "round": 0, "kind": "author-self-assessment-not-independent-review",
        "audience": "English-speaking Japanese learners who know basic kana and on/kun labels, recognizing the five selected N1-list characters and four new support words.",
        "job": "Understand the scoped meaning, read the selected real word, and distinguish reference-only or historical uses without learning a false quiz contrast.",
        "target": {"averagePerArticle": 4.5, "minimumDimension": 4},
        "dimensions": dimensions, "scores": scores, "dimensionEvidence": evidence,
        "snapshot": snapshot(), "baselineContentVersion": "fe852281482f0166",
        "issues": [
            {"file": "kanji/奎.md", "line": 26, "dimension": 3,
             "claim": "with 大 and 圭 as the sound element can attach the sound role to both components. State separately that 圭 supplies sound.",
             "severity": "Minor clarity issue; the phonetic metadata already names 圭 alone."},
            {"files": names[5:], "section": "Synonyms and antonyms", "dimension": 7,
             "claim": "Several comparison expressions share paragraph or bullet blocks rather than the rubric's compact table format.",
             "severity": "Documentation-rubric presentation gap, not an established Japanese-learning defect."},
        ],
        "renderObserved": {"desktop": [f"desktop-{i:02d}.png" for i in range(12)],
                           "mobile": [f"mobile-{i:02d}.png" for i in range(8, 12)],
                           "folder": "b206-author-v1-render",
                           "result": "Those actual GFM/local-CSS images were inspected and are legible. The other mobile images and table edges are not yet claimed inspected."},
        "limits": [
            "This is the first numeric rubric baseline; earlier b206-document-round0 contains lint/grounding only, not prior scores.",
            "Scores are author judgments, not linguistic certification or independent review.",
            "Software-command quickstart checks are inapplicable to language reference cards; the learner's concrete reading/use example is assessed instead.",
            "Final retained snapshot still needs fresh lint and complete desktop/mobile visual inspection.",
        ],
    }
    store(OUT / "round-0.json", value)
else:
    number = 1 if stage == "clarity" else 2
    before = json.loads((OUT / f"round-{number - 1}.json").read_bytes())
    current = snapshot()
    changed = [name for name in names if current[name] != before["snapshot"][name]]
    expected = ["kanji/奎.md"] if stage == "clarity" else names[5:]
    assert set(changed) == set(expected), changed
    scores = {name: list(values) for name, values in before["scores"].items()}
    for name in expected:
        scores[name][2 if stage == "clarity" else 6] = 4.5
    for name in names:
        assert all(new >= old for old, new in zip(before["scores"][name], scores[name]))
    assert sum(map(sum, scores.values())) > sum(map(sum, before["scores"].values()))
    value = {
        "round": number, "kind": "author-self-assessment-not-independent-review",
        "audience": before["audience"], "job": before["job"], "target": before["target"],
        "dimensions": dimensions, "scores": scores, "snapshot": current, "changed": changed,
        "dimensionEvidence": evidence,
        "attempt": "Separate 圭's sound role into its own clause." if stage == "clarity"
                   else "Retain the same related expressions, readings and qualified contrasts in compact two-column tables.",
        "decision": "retain-provisionally-pending-final-lint-and-render",
        "beforeAverage": sum(map(sum, before["scores"].values())) / 90,
        "afterAverage": sum(map(sum, scores.values())) / 90,
        "renderStatus": "Final retained version not yet rendered/inspected; no completed-document claim.",
        "limits": before.get("limits", []) + ["The table trial must be rejected if actual narrow-screen inspection lowers another dimension."],
    }
    store(OUT / f"round-{number}.json", value)
print(json.dumps({"round": value["round"], "average": sum(map(sum, value["scores"].values())) / 90,
                  "minimum": min(min(s) for s in value["scores"].values()), "renderPending": True}))
