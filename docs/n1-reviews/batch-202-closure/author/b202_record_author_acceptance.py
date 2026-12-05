"""Bind the completed author inspection without claiming independent acceptance."""
from datetime import datetime, timezone
from pathlib import Path
import hashlib
import json
import subprocess

root, files = Path.cwd(), Path(__file__).parent
snapshot = "23401635d31fedc404880a528c9fe50004366faa"
version = "2a7f0bb8ad5cb0e3"


def git(*args):
    return subprocess.check_output(["git", "-c", "core.longpaths=true", *args], cwd=root)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def load(name):
    return json.loads((files / name).read_bytes())


def write(path, value):
    assert not path.exists(), path
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")


assert git("rev-parse", "HEAD").decode().strip() == snapshot
assert not git("status", "--porcelain").strip()
manifest = json.loads(git("show", snapshot + ":manifest.json"))
ledger = json.loads(git("show", snapshot + ":docs/n1-sources/batch-202-progress.json"))
assert manifest["contentVersion"] == version
assert git("rev-parse", "origin/main").decode().strip() == ledger["baseCommit"]
preview = load("b202-preview/inventory.json")
render = load("b202-render-integrated/results.json")
scroll = load("b202-scroll-integrated/results.json")
tiles = load("b202-render-integrated-tiles/inventory.json")
assert {preview["contentVersion"], render["contentVersion"], scroll["contentVersion"]} == {version}
assert len(preview["articles"]) == 23 and len(render["captures"]) == 46
assert len(scroll["records"]) == 17 and len(tiles["tiles"]) == 5

article_bindings = {}
for item in preview["articles"]:
    name = item["article"]
    raw = root.joinpath(*name.split("/")).read_bytes()
    committed = git("show", snapshot + ":" + name)
    assert sha(raw) == item["rawSha256"]
    assert raw.replace(b"\r\n", b"\n") == committed.replace(b"\r\n", b"\n")
    assert sha(raw.replace(b"\r\n", b"\n")) == manifest["files"][name]
    article_bindings[name] = {
        "workingTreeSha256": sha(raw), "gitBlobSha256": sha(committed),
        "manifestSha256": manifest["files"][name],
    }
for item in render["captures"]:
    image = files / "b202-render-integrated" / item["screenshot"]
    assert sha(image.read_bytes()) == item["screenshotSha256"]
    assert item["facts"]["width"] == item["facts"]["documentWidth"]
assert {(item["article"], item["viewport"]) for item in render["captures"]} == {
    (name, viewport) for name in article_bindings for viewport in ("desktop", "mobile")
}
for item in scroll["records"]:
    assert sha((files / "b202-scroll-integrated" / item["screenshot"]).read_bytes()) == item["screenshotSha256"]
    assert item["returnedToStart"] and item["after"]["left"] == item["after"]["max"]
    assert all(cell["fits"] for cell in item["after"]["lastColumn"])
    assert item["rawArticleSha256"] == article_bindings[item["article"]]["workingTreeSha256"]
for item in tiles["tiles"]:
    assert sha((files / "b202-render-integrated" / item["source"]).read_bytes()) == item["sourceSha256"]
    assert sha((files / "b202-render-integrated-tiles" / item["tile"]).read_bytes()) == item["sha256"]

old_semantics = load("b202-unguarded-meaning-integrated.json")
new_semantics = load("b202-unguarded-meaning-integrated-corrected.json")
assert old_semantics["uncommittedChangesIncluded"] is True
assert new_semantics["uncommittedChangesIncluded"] is False
assert new_semantics["observedHead"] == snapshot and new_semantics["contentVersion"] == version
for field in ("allWordInputHashes", "targets", "drawsPerTarget", "totalDraws",
              "nativeRevision", "nativeSourceSha256", "retainedFunctionsSha256"):
    assert old_semantics[field] == new_semantics[field], field
label_dir = files / "b202-labels-integrated-corrected"
label_inventory = load("b202-labels-integrated-corrected/inventory.json")
for name, item in label_inventory.items():
    assert sha((label_dir / name).read_bytes()) == item["sha256"]
    assert (label_dir / name).read_bytes() == (files / "b202-labels-integrated" / name).read_bytes()
labels = {}
for path in sorted(label_dir.glob("labels-*.txt")):
    for line in path.read_text("utf-8").splitlines():
        label, text = line.split(" ", 1)
        assert label not in labels
        labels[label] = text
assert len(labels) == 1302
assert len((label_dir / "reverse-meaning-01.txt").read_text("utf-8").splitlines()) == 244
old_target_deltas = []
for path in sorted(label_dir.glob("target-*-01.txt")):
    target = json.loads(path.read_bytes())
    if target["newArticle"]:
        continue
    delta = {key: [labels[label] for label in values]
             for key, values in target["vectors"].items()
             if key != "currentModeledTier" and values}
    old_target_deltas.append({"target": target["target"], "newOrOutsideLabels": delta})
assert len(old_target_deltas) == 29
assert [item for item in old_target_deltas if item["newOrOutsideLabels"]] == [{
    "target": "順調", "newOrOutsideLabels": {"newSampledLabels": ["先端 — tip; leading edge"]}
}]

new_names = [f"kanji/{char}.md" for char in ledger["membership"]]
new_names += sorted({row["article"] for row in ledger["supportMappings"] if row["newArticle"]})
assert len(new_names) == 10
previous = load("b202-document-round-1/scorecard.json")
judgments = [
    (4.5, "All five current word articles have precisely attributed named Daijisen support and complete pinned families. Source-only readings, the whole-proverb meaning and variant boundaries are explicit. This is author verification, not independent linguistic certification."),
    (4.5, "Openings identify five bounded recognition uses and distinguish historical, literary and everyday writing."),
    (4.5, "The complete ten new files pass the retained current readability run, including their citation lines; the proverb explains the conditional and literary adjective."),
    (5, "Required sections are ordered consistently; all22 frozen readings have individual dispositions and the proverb has a composition table."),
    (4.5, "Each new word has two translated examples; kana readings, spelling cues and the range construction support recognition without pretending the rare terms are freely productive."),
    (4.5, "Five selected readings, seventeen reciprocal requirements and all22 frozen readings are accounted for. The proverb explicitly separates figurative hardship from physical fire safety."),
    (4.5, "All46 current full-page captures and17 mobile right-edge table captures were visually inspected. Five unscaled tiles supplement the two unusually tall mobile pages. No observed clipped prose, broken row alignment or unreachable last column."),
    (4.5, "The replaced support is one focused proverb lesson; spelling alternatives and the literary ending are explained without narrating the authoring process."),
    (4.5, "Source versions, complete-family packets, raw diagnostics, literal native cases and current content hashes are preserved separately from author conclusions."),
    (4.5, "Actual GFM/local-CSS desktop and390px layouts were inspected with complete table access. This does not establish Android, physical-phone, font-inventory or assistive-technology acceptance."),
]
scores = [{"dimension": item["dimension"], "score": value, "evidence": evidence}
          for item, (value, evidence) in zip(previous["scores"], judgments)]
assert len(scores) == 10 and all(item["score"] >= 4 for item in scores)
assert all(new["score"] >= old["score"] for new, old in zip(scores, previous["scores"]))
average = sum(item["score"] for item in scores) / len(scores)
assert average >= 4.5 and average > previous["average"]
out = files / "b202-document-round-2"
out.mkdir(exist_ok=False)
bindings = []
for name in new_names:
    raw = root.joinpath(*name.split("/")).read_bytes()
    destination = out.joinpath(*name.split("/"))
    destination.parent.mkdir(exist_ok=True)
    destination.write_bytes(raw)
    bindings.append({"path": name, "bytes": len(raw), "sha256": sha(raw)})
scorecard = {
    "schemaVersion": 1, "batch": "202", "round": 2,
    "snapshot": snapshot, "baseCommit": ledger["baseCommit"],
    "selectionBase": ledger["selectionBase"], "contentVersion": version,
    "assessedAt": datetime.now(timezone.utc).isoformat(),
    "audience": previous["audience"], "targetAverage": 4.5, "minimumDimension": 4,
    "files": bindings, "scores": scores, "average": average,
    "decision": "keep; author documentation target met",
    "status": "author-checked; independent review and publication pending",
    "attempt": "Replace the unpublished Nikkoku-only primary support with the separately attested Daijisen proverb, preserve all source readings while selecting また, integrate accepted main and consolidate exact Dictionary lines; refresh source/quiz/native/render evidence.",
    "sampleChange": "The original 如露亦如電 word article is withdrawn, not improved in place. The ten-file sample now contains 心頭を滅却すれば火も亦涼し instead. Rounds0/1 and their original files remain unchanged.",
    "chronology": "Grouped author round scored after actual final inspections. No invented contemporaneous score for each intermediate edit.",
    "render": {
        "renderer": render["renderer"], "browser": render["browser"],
        "desktop": "All23 full-page1280px captures inspected.",
        "mobile": "All23 full-page390px captures,17 right-edge captures and5 unscaled crops inspected.",
        "observedFailures": [],
        "limits": "Browser evidence only, not Android, physical phone, font coverage, touch discovery or accessibility certification.",
    },
    "readability": "b202-readability-integrated.json",
    "review": "Author judgments only. No independent B202 reviewer has run.",
    "limits": [
        "The scorecard covers the ten new learner files. Reused article inspection is bounded to changed passages and their interaction; unchanged prose is not re-certified.",
        "An unchanged 火 note ambiguously says 火 is read ひ for day(日); it is not a B202 edit and is recorded separately rather than silently approved.",
    ],
}
write(out / "scorecard.json", scorecard)
record = {
    "snapshot": snapshot, "baseCommit": ledger["baseCommit"], "contentVersion": version,
    "recordedAt": datetime.now(timezone.utc).isoformat(),
    "observedCleanWorkingTree": True, "articles": article_bindings,
    "documentation": {"round": 2, "average": average, "scorecardSha256": sha((out / "scorecard.json").read_bytes())},
    "visualInspection": {
        "fullCaptures": 46, "rightEdgeCaptures": 17, "unscaledTiles": 5,
        "statement": "Each listed image was viewed by the author; hash and geometry checks alone are not this visual judgment.",
        "failuresObserved": [],
        "records": {name: sha((files / name).read_bytes()) for name in (
            "b202-preview/inventory.json", "b202-render-integrated/results.json",
            "b202-scroll-integrated/results.json", "b202-render-integrated-tiles/inventory.json")},
    },
    "semanticLabelInspection": {
        "targets": 34, "distinctLabels": 1302, "reversePairs": 244,
        "readScope": "All four label shards (including the seven-line tail of shard3), all five new-target vectors, the complete244 reverse pairs,32 full-pool kanji target results, and incremental/outside vectors for29 retained word targets.",
        "additionalActionableOverlapEstablished": False,
        "observations": [
            "The proverb's23 modeled labels (21 observed in100 draws) name individual mental concepts or different expressions, not its complete proposition; no direct exclusion was established from those options.",
            "一之宮 and 神宮 are different shrine titles, not interchangeable lexical meanings. The article explains this distinction; coinciding real-world membership is not treated as a disjointness claim.",
            "亨通's15 newly printed/sampled traffic-family labels concern transport, communication or route identity rather than prosperity or unobstructed progress.",
            "The sole retained-target incremental sample is 先端 for 順調. Tip/leading-edge does not express favorable progress; it was already in the modeled tier.",
            "No new non-name reverse-reading collision was observed. Two nanori-only cases remain explicit limits, not selected teaching.",
        ],
        "retainedTargetDeltas": old_target_deltas,
        "inventorySha256": sha((label_dir / "inventory.json").read_bytes()),
        "limits": "Bounded author semantic assessment, not exhaustive random reachability, arbitrary-pool safety or independent review.",
    },
    "provenanceCorrection": {
        "oldReport": "b202-unguarded-meaning-integrated.json",
        "oldSha256": sha((files / "b202-unguarded-meaning-integrated.json").read_bytes()),
        "cause": "The inherited report template hardcoded uncommittedChangesIncluded=true in both record and console output.",
        "correctedReport": "b202-unguarded-meaning-integrated-corrected.json",
        "correctedSha256": sha((files / "b202-unguarded-meaning-integrated-corrected.json").read_bytes()),
        "result": "Fresh100-draw execution observes clean status before and after. Exact word inputs, semantic vectors, labels and retained function hash equal the preserved earlier run.",
    },
    "knownInheritedObservation": {
        "article": "kanji/火.md", "section": "Notes",
        "claim": "Fire/day homophone wording ambiguously assigns the day reading to 火.",
        "status": "Unchanged baseline prose; not repaired or freshly source-adjudicated in B202.",
    },
    "independentReviews": [], "published": False,
}
assert not git("status", "--porcelain").strip()
write(files / "b202-author-inspection.json", record)
print(json.dumps({"snapshot": snapshot, "round": 2, "average": average,
                  "articles": 23, "fullImages": 46, "scrollImages": 17, "tiles": 5,
                  "labels": 1302, "reversePairs": 244, "independentReview": "pending"}))
