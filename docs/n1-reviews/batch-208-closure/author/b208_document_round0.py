"""Persist the writer's scored baseline before the two readability edits."""
from pathlib import Path
import hashlib
import json

F = Path(__file__).parent
ROOT = Path.cwd()
OUT = F / "b208-document-round0.json"
assert not OUT.exists()
manifest = json.loads((ROOT / "manifest.json").read_bytes())
assert manifest["contentVersion"] == "32b499a12825a89c"
checks = json.loads((F / "b208-author-final-checks-v1" / "results.json").read_bytes())
inventory = json.loads((F / "b208-draft-v3" / "inventory.json").read_bytes())
members = set("巴巽庄弘彦彬")
purposes = {
    "kanji/位.md": "The イ row and Common words identify 巽位 as a traditional southeast term.",
    "kanji/俊.md": "The シュン row labels 俊彦 rare and keeps 俊足's gifted-person sense visible in Notes.",
    "kanji/報.md": "The ホウ row adds 広報 as public information without changing the retained report/recompense distinction.",
    "kanji/屋.md": "The added 庄屋 pair states historical office and on ショウ plus kun や.",
    "kanji/巴.md": "The opening defines a tomoe and distinguishes it from a specifically three-part design.",
    "kanji/巽.md": "The opening separates southeast, the wind-associated trigram and yielding senses.",
    "kanji/広.md": "The added 広報 pair retains the primary spelling and public-information meaning.",
    "kanji/庄.md": "The opening explains the rural/estate meaning and uses a historical headman rather than an invented shop.",
    "kanji/弘.md": "The opening identifies 弘報 and 広報 as two spellings of one word.",
    "kanji/彦.md": "The opening selects a rare dictionary noun and explicitly avoids guessing personal-name pronunciations.",
    "kanji/彬.md": "The opening defines harmoniously balanced refinement and marks the literary expression for recognition.",
    "kanji/文.md": "The new ブン pair identifies refinement and substance in balance, not sentence quality.",
    "kanji/質.md": "The new シツ pair links the literary balance expression without altering retained readings.",
    "words/俊彦.md": "The first screen identifies a rare literary noun for a gifted man, not an everyday label.",
    "words/巴.md": "The first screen defines the crest design and contrasts a tomoe with a three-part design.",
    "words/巽位.md": "The first screen identifies southeast in traditional terminology and labels the example a definition.",
    "words/広報.md": "Two translated examples distinguish public-relations work from a published bulletin.",
    "words/庄屋.md": "The opening states a historical village headman; the example identifies a person, not a shop.",
    "words/文質彬彬.md": "The opening explains refinement/substance and marks the attested quotation as a literary fragment.",
}
dimensions = [
    "Correctness", "Purpose and positioning", "Readability", "Structure",
    "Time to first success", "Completeness", "Scannability and visuals", "Economy",
    "Maintainability", "Consistency and accessibility",
]
records = []
for i, name in enumerate(sorted(purposes)):
    raw = ROOT.joinpath(*name.split("/")).read_bytes().replace(b"\r\n", b"\n")
    assert hashlib.sha256(raw).hexdigest() == inventory[name]["sha256"]
    text = raw.decode("utf-8")
    new = name.startswith("words/") or Path(name).stem in members
    scores = [5 if new else 4, 5, 5, 5, 4 if name.startswith("kanji/") else 5,
              4, 4, 5, 5, 4]
    lint = checks["results"][f"readability-{i:02d}"]
    if lint["exitCode"]:
        scores[2] = 3
    evidence = [
        "Pinned complete dictionary families, source-headed publisher observations and frozen metadata support the bounded claims; no name-reading inference. Retained content outside the actual additions/interactions is not recertified.",
        purposes[name],
        f"Actual full-file doc lint: b208-author-final-checks-v1/readability-{i:02d}.txt; exit {lint['exitCode']}. Human checks also cover terms, sentence focus and concrete wording.",
        "The exact ordered repository headings separate explanation, reading/reference examples, vocabulary and distinctions.",
        "The learner can identify and pronounce the selected linked word from kana plus its English gloss; word examples have translations. This is a recognition lesson, not a CLI tutorial.",
        "The selected reading/sense and necessary register or spelling limits are present; a complete dictionary, personal-name guide and universal formation account are non-goals.",
        "Desktop and mobile full-page captures inspected; all 13 kanji tables also inspected at mobile right edge. Short lexical distinctions stay in the repository's prose template; no multi-axis comparison matrix or positional diagram is claimed.",
        "Each section serves recognition, reading, lexical scope or a source boundary; concise source-only warnings are not expanded into unsupported model examples.",
        "Dictionary IDs and source URLs point to one pinned batch ledger; runtime metadata and manifest are generated/validated rather than duplicated as a new configuration.",
        "Ordered headings, kana, translations and descriptive links render legibly. Tables require horizontal scrolling on mobile. No Android, physical-phone or accessibility certification.",
    ]
    if name == "kanji/報.md":
        evidence[2] += " The inherited phrase 'quite different' causes the filler failure at line 44; this is not a new Japanese claim."
    if name == "words/巽位.md":
        evidence[2] += " The new phrase 'not simply 巽位' causes the filler failure at line 35."
    records.append({
        "path": name,
        "sha256": inventory[name]["sha256"],
        "scope": "complete new article" if new else "changed passages and their interactions; full-file readability/render check",
        "scores": dict(zip(dimensions, scores)),
        "average": sum(scores) / len(scores),
        "evidence": dict(zip(dimensions, evidence)),
        "targetMet": min(scores) >= 4 and sum(scores) / len(scores) >= 4.5,
    })
assert len(records) == 19
assert {r["path"] for r in records if not r["targetMet"]} == {"kanji/報.md", "words/巽位.md"}
record = {
    "round": 0,
    "contentVersion": manifest["contentVersion"],
    "audience": "English-speaking learners who can read kana and need practical kanji/word recognition, not exhaustive dictionaries or personal-name readings.",
    "target": {"average": 4.5, "minimumDimension": 4},
    "rubricApplication": "Educational recognition replaces command execution in time-to-first-success. Repository section order and short contrastive explanations remain the format; readings are the tabular reference. No irrelevant command, diagram or matrix is added just to improve a score.",
    "authorStatus": "Writer self-assessment, not independent linguistic acceptance; withheld from initial reviewers.",
    "groundingHistory": "v1 reading replacement and v2/v3 Type-cue corrections occurred before scoring; no earlier scores are reconstructed.",
    "articles": records,
    "nextAttempt": "Remove only 'quite' from the already touched 報 paragraph and 'simply' from 巽位. Preserve both assertions, all Japanese, metadata and runtime behavior. Rescore after real lint and renders.",
    "attempts": [],
    "stopped": False,
    "render": {
        "renderer": "GitHub Markdown API with local responsive CSS in headless Edge",
        "contentVersion": manifest["contentVersion"],
        "desktop": {"viewport": [1280, 900], "inspected": [f"desktop-{i:02d}.png" for i in range(19)]},
        "mobile": {"viewport": [390, 844], "inspected": [f"mobile-{i:02d}.png" for i in range(19)]},
        "tableEdges": [f"mobile-{i:02d}-table-00.png" for i in range(13)],
        "folder": "b208-author-v3-render",
        "result": "All 51 individual captures inspected across the current writer turns, including the eight desktop images recorded before checkpoint 430. Legible text and aligned rows; all mobile Typical words cells reachable. No contact sheet counted as full inspection.",
        "limits": "Browser rendering, not Android/device/fonts/accessibility acceptance.",
    },
}
OUT.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
for row in records:
    print(row["path"], row["average"], row["targetMet"])
