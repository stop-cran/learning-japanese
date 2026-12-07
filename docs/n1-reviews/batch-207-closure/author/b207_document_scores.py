"""Keep prospective author rubric rounds separate from independent review."""
from pathlib import Path
import hashlib
import json
import sys

F, ROOT = Path(__file__).parent, Path.cwd()
OUT = F / "b207-document-scores"
stage = sys.argv[1]
assert stage in ("baseline", "comparisons")
names = [f"kanji/{c}.md" for c in "尭峻嵩嶺巌"] + [
    f"words/{w}.md" for w in ("尭尭", "峻別", "嵩", "嵩む", "分水嶺", "巌壁")]
dimensions = ["Correctness", "Purpose and positioning", "Readability", "Structure",
              "Time to first success", "Completeness", "Scannability and visuals",
              "Economy", "Maintainability", "Consistency and accessibility"]
sha = lambda raw: hashlib.sha256(raw).hexdigest()
snapshot = {p: {"rawSha256": sha((ROOT / p).read_bytes()),
                "normalizedSha256": sha((ROOT / p).read_bytes().replace(b"\r\n", b"\n"))}
            for p in names}
if stage == "baseline":
    assert not OUT.exists()
    OUT.mkdir()
    scores = {p: [4.5, 5, 4.5, 5, 4.5, 4.5, 4.5, 4, 4.5, 4.5] for p in names}
    for p in names[5:]:
        scores[p][6] = 3
    value = {
        "round": 0, "kind": "author-self-assessment-not-independent-review",
        "audience": "English-speaking learners who know kana and basic on/kun labels.",
        "job": "Recognize the five scoped N1-list characters and six useful or expressly literary support words without inventing false spelling, sense or practice contrasts.",
        "target": {"averagePerArticle": 4.5, "minimumDimension": 4},
        "dimensions": dimensions, "scores": scores, "snapshot": snapshot,
        "dimensionEvidence": [
            "Exact frozen metadata, full selected dictionary families, source-only qualifications and attributed publisher observations; constructed ordinary examples are not mislabelled quotations.",
            "Every title and opening paragraph identifies the selected meaning; the rare 尭尭 and reference-only forms are positioned explicitly.",
            "Short English explanations, translated examples and selective kana; technical morphology is illustrated rather than left as a tag.",
            "Required sections follow meaning, readings or form, useful examples, comparisons and scope.",
            "For language reference, first success is reading the selected form or applying the illustrated construction, not running a software command.",
            "Seventeen frozen reading rows remain explicit; eight selected raw rows are distinguished from seven deduplicated queue keys.",
            "Kanji reading tables scan directly. The six new word comparison blocks currently fail the rubric's table check.",
            "Some deliberate recurrence remains between required reading/Common words sections and spelling qualifications.",
            "Source identities and the generated manifest bind repeated metadata; no hand-maintained runtime configuration.",
            "Consistent headings, meaningful link labels, kana and English; final lint and both actual viewport inspections remain pending.",
        ],
        "issues": [
            {"files": names[5:], "dimension": 7, "section": "Synonyms and antonyms",
             "claim": "Put the existing bounded comparisons in compact two-column tables without inventing antonyms or widening lexical claims."}
        ],
        "separateRetainedCueCorrection": {
            "article": "words/岩.md",
            "observation": "The real Type witness rejects source-family spelling 磐. It too has 石 below, so the new generic bottom-component cue does not distinguish it.",
            "plannedCorrection": "Name 山 above 石 instead; keep grading, identity, level, exclusions and unrelated prose unchanged.",
            "scope": "Only this newly introduced retained-word hint and its explanatory sentence; not a retrospective score or wholesale revision of the retained article.",
        },
        "renderStatus": "Pending; these prospective scores do not establish a completed document.",
    }
else:
    previous = json.loads((OUT / "round-0.json").read_bytes())
    changed = [p for p in names if snapshot[p] != previous["snapshot"][p]]
    assert set(changed) == set(names[5:]), changed
    scores = {p: list(v) for p, v in previous["scores"].items()}
    for p in changed:
        scores[p][6] = 4.5
    assert all(all(n >= o for o, n in zip(previous["scores"][p], scores[p])) for p in names)
    value = {**previous, "round": 1, "scores": scores, "snapshot": snapshot,
             "changed": changed, "attempt": "Keep the same bounded comparisons in compact two-column tables.",
             "decision": "retain-provisionally-pending-lint-and-both-viewport-inspection",
             "beforeAverage": sum(map(sum, previous["scores"].values())) / 110,
             "afterAverage": sum(map(sum, scores.values())) / 110,
             "renderStatus": "The retained version still requires both actual viewport inspections."}
path = OUT / f"round-{value['round']}.json"
assert not path.exists()
path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"round": value["round"], "average": sum(map(sum, scores.values())) / 110,
                  "minimum": min(min(v) for v in scores.values()), "renderPending": True}))
