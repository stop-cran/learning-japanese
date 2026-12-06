"""Bind the inspected draft, preserving raw evidence and pending review status."""
from datetime import datetime, timezone
from pathlib import Path
import hashlib
import json
import re
import shutil
import subprocess

import yaml

ROOT, F = Path.cwd(), Path(__file__).parent
BASE = "32498175e80dfa17a5c3846d5a3c058bcd053bcd"
VERSION = "31b7c75578fc1f07"
SOURCE = ROOT / "docs" / "n1-sources"
OUT = ROOT / "docs" / "n1-reviews" / "batch-203-author"


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def load(path):
    return json.loads(path.read_bytes())


def write(path, value):
    assert not path.exists(), path
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n",
                    "utf-8", newline="\n")


def git(*args):
    return subprocess.check_output(["git", "-c", "core.quotepath=false", *args], cwd=ROOT)


assert git("rev-parse", "HEAD").decode().strip() == BASE
assert git("rev-parse", "origin/main").decode().strip() == BASE
assert not OUT.exists()
ledger_path = SOURCE / "batch-203-progress.json"
ledger = load(ledger_path)
manifest_raw = (ROOT / "manifest.json").read_bytes()
manifest = json.loads(manifest_raw)
assert manifest["contentVersion"] == VERSION
assert ledger["baseCommit"] == BASE and ledger["membership"] == list("亮伊伍伶伽")
assert not ledger["published"] and not ledger["reviewClosed"] and not ledger["runtimePublished"]
new = [f"kanji/{c}.md" for c in ledger["membership"]]
new += sorted({r["article"] for r in ledger["supportMappings"] if r["newArticle"]})
retained = sorted({r["article"] for r in ledger["changedReusedPassages"]})
assert len(new) == 9 and len(retained) == 5

preview = load(F / "b203-author-final-preview/inventory.json")
render = load(F / "b203-author-final-render/results.json")
right = load(F / "b203-author-final-right/results.json")
assert {x["contentVersion"] for x in (preview, render, right)} == {VERSION}
assert len(preview["articles"]) == 14 and len(render["captures"]) == 28
assert len(right["rightEdgeCaptures"]) == 9 and len(right["tiles"]) == 2
assert {r["article"] for r in preview["articles"]} == set(new + retained)
articles = {}
for item in preview["articles"]:
    name = item["article"]
    raw = ROOT.joinpath(*name.split("/")).read_bytes()
    assert sha(raw) == item["rawSha256"]
    assert sha(raw.replace(b"\r\n", b"\n")) == manifest["files"][name]
    articles[name] = {
        "workingTreeSha256": sha(raw), "manifestSha256": manifest["files"][name],
        "scope": "new" if name in new else "retained-edit",
    }
for item in render["captures"]:
    assert sha((F / "b203-author-final-render" / item["screenshot"]).read_bytes()) == item["screenshotSha256"]
    assert item["facts"]["width"] == item["facts"]["documentWidth"]
assert {(r["article"], r["viewport"]) for r in render["captures"]} == {
    (name, size) for name in new + retained for size in ("desktop", "mobile")
}
for item in right["rightEdgeCaptures"]:
    assert sha((F / "b203-author-final-right" / item["screenshot"]).read_bytes()) == item["sha256"]
    assert all(t["initial"] == 0 and t["left"] == t["max"] > 0 for t in item["tables"])
for item in right["tiles"]:
    assert sha((F / "b203-author-final-right" / item["path"]).read_bytes()) == item["sha256"]

readability = load(F / "b203-readability-author-final/results.json")
assert readability["contentVersion"] == VERSION and len(readability["articles"]) == 14
for row in readability["articles"]:
    assert row["current"]["sha256"] == articles[row["article"]]["workingTreeSha256"]
assert all(row["current"]["exitCode"] == 0 for row in readability["articles"] if row["article"] in new)
assert [row["article"] for row in readability["articles"] if row["current"]["exitCode"]] == ["kanji/五.md"]
five = next(row for row in readability["articles"] if row["article"] == "kanji/五.md")
assert five["baseline"]["exitCode"] == 1
assert five["baseline"]["stdout"] == five["current"]["stdout"]

labels = F / "b203-labels-author-final"
previous_labels = F / "b203-labels-author-curated"
label_bindings = {}
for path in sorted(labels.glob("*.txt")):
    same = path.read_bytes() == (previous_labels / path.name).read_bytes()
    assert same == (path.name != "kanji-full-01.txt"), path
    label_bindings[path.name] = {"sha256": sha(path.read_bytes()), "sameAsPriorRead": same}
assert len(label_bindings) == 22
assert sum(len(p.read_text("utf-8").splitlines()) for p in labels.glob("labels-*.txt")) == 2000
assert sum(len(p.read_text("utf-8").splitlines()) for p in labels.glob("reverse-meaning-*.txt")) == 491
assert len(load(labels / "kanji-full-01.txt")) == 42

native = []
for directory, label, compiler in (
    ("b203-native-reading", "author-final", "b203-native-reading"),
    ("b203-native-meaning", "author-green", "b203-native-meaning"),
    ("b203-native-guards", "author-final", "b200-native-guards"),
):
    location = F / directory / label
    report = load(location / "report.json")
    assert report["contentVersion"] == VERSION
    assert report["manifestSha256"] == sha(manifest_raw)
    assert report["exitCode"] == 0
    for key, prefix in (("allKanjiHashes", "kanji/"), ("allWordHashes", "words/")):
        if key in report:
            assert report[key] == {n: h for n, h in manifest["files"].items()
                                   if n.startswith(prefix) and n.endswith(".md")}
    for name, key in (("stdout.tsv", "stdoutSha256"), ("stderr.txt", "stderrSha256")):
        assert sha((location / name).read_bytes()) == report[key]
    for name, key in (("Replay.kt", "compiledSourceSha256"), ("harness.jar", "compiledJarSha256")):
        assert sha((F / compiler / "compiler" / name).read_bytes()) == report[key]
    native.append({
        "report": f"{directory}/{label}/report.json", "sha256": sha((location / "report.json").read_bytes()),
        "summary": (location / "stdout.tsv").read_text("utf-8").splitlines()[-1],
    })
tests = (F / "b203-tooling-tests-pre-review.txt").read_text("utf-8-sig")
assert "Ran 497 tests" in tests and "\nOK\n" in tests
gates = load(F / "b203-gates-author-final/results.json")
assert gates == {
    "audit": 0, "quiz_safety": 0, "reading_exposure": 0, "reading_options": 0,
    "lint": 1, "meta_scan": 0, "word_quiz": 0, "budget": 0, "grammar": 0,
}

external = load(SOURCE / "batch-203-external-evidence.json")
selection = load(F / "b203-research/author-selection.json")
context = load(F / "b203-research/additional-context-sources.json")
known_urls = {s["url"] for r in selection["selections"] for s in r["sources"]}
known_urls.update(s["url"] for s in context["sources"])
assert all(row["url"] in known_urls for row in external["lexicalSources"])
context_selection = load(F / "b203-context-families/selection.json")
context_xml = (F / "b203-context-families/families.xml").read_bytes()
assert context_selection["entryIds"] == ["1197870", "2845155"]
assert context_selection["xmlSha256"] == sha(context_xml)

pairs = [("亮", c) for c in "晶爽清鮮"] + [("伍", c) for c in "群衆"] + [("伽", c) for c in "奉添臨"]
pair_rows = []
for left, right_id in pairs:
    metas = []
    for c in (left, right_id):
        body = (ROOT / "kanji" / (c + ".md")).read_text("utf-8")
        metas.append(yaml.safe_load(body.split("---", 2)[1]))
    assert right_id in metas[0]["quiz_exclusions"]
    pair_rows.append({"pair": [left, right_id], "labels": [m["title"] for m in metas]})
baseline_round = load(F / "b203-document-round-0/scorecard.json")
judgments = [
    (4.5, "Exact rows, complete applicable pinned families, named publisher boundaries and literal native reading/meaning cases are bound. Variant recognition is not substituted for frequency or productive-use evidence."),
    (4.5, "The five kanji and four new word openings identify bounded lexical recognition uses rather than personal-name reading rules."),
    (4.5, "All nine complete new files pass current plain-language lint. Kana supports the examples; the added English attend distinction is explicit. The unchanged 五 filler failure is retained, not counted as a new-file pass."),
    (5, "Required sections and individual reading rows remain in order. Retained passages preserve their surrounding teaching."),
    (4.5, "Four new word articles each give two translated sentences with kana. The retained numeral article adds one formal-spelling example. 亮察 examples explicitly teach recognition, not two independent productive contexts."),
    (4.5, "All fourteen frozen readings have dispositions: five selected and nine source-only. Nine reciprocal pairs and bounded same-family numeral reuse are accounted for."),
    (4.5, "All twenty-eight current desktop/mobile captures, nine right-edge table captures and two unscaled 伽 tiles were actually viewed. No clipped prose, row mismatch or unreachable final column was observed."),
    (4.5, "Selective comparison notes explain demonstrated label boundaries without claiming exhaustive synonym classes. Source-only limits are short and adjacent to the affected reading."),
    (4.5, "Pinned complete families, raw diagnostics, literal witnesses and content hashes are recorded separately from author conclusions. No phonetic evidence was removed to appease an obsolete checker."),
    (4.5, "Headings and reading cues are consistent. The inspected 1280px/390px GFM views preserve table access; Android, physical-phone, font and assistive-technology acceptance remain unperformed."),
]
scores = [{"dimension": old["dimension"], "score": value, "evidence": evidence}
          for old, (value, evidence) in zip(baseline_round["scores"], judgments)]
assert len(scores) == 10 and all(s["score"] >= 4 for s in scores)
assert all(a["score"] <= b["score"] for a, b in zip(baseline_round["scores"], scores))
average = sum(s["score"] for s in scores) / len(scores)
assert average >= 4.5 and average > baseline_round["average"]
now = datetime.now(timezone.utc).isoformat()
scorecard = {
    "schemaVersion": 1, "batch": "203", "round": 1, "assessedAt": now,
    "baseCommit": BASE, "contentVersion": VERSION, "uncommittedChangesIncluded": True,
    "audience": baseline_round["audience"], "targetAverage": 4.5, "minimumDimension": 4,
    "files": articles, "scores": scores, "average": average,
    "attempt": "Grouped author round: word guards, shortened 伊 hint, curated 伍 distractors, nine additional kanji meaning guards and their bounded comparison notes, plus source/diagnostic/reader verification.",
    "chronology": "Scored after these actual inspections. There are no invented contemporaneous scores for intermediate edits; original round0 and all RED/GREEN records are preserved.",
    "decision": "keep; scoped author-document target met",
    "stopReason": "target met for nine new files and the five bounded retained edits",
    "render": {"renderer": render["renderer"], "browser": render["browser"],
               "desktop": "14 complete 1280px captures inspected",
               "mobile": "14 complete 390px captures,9 right-edge captures,2 unscaled tiles inspected",
               "observedFailures": []},
    "limits": [
        "Author judgment, not independent review or publication approval.",
        "The unchanged kanji/五.md contains the baseline filler 'simply'; its whole-file readability run still fails. Other unchanged retained teaching is not re-certified.",
        "The raw legacy authoring lint still exits1. Exact baseline and canonical-contract differences remain in the diagnostic record.",
        "GFM/local CSS in headless Edge is not native Android, phone, font-inventory or accessibility certification.",
    ],
}
record = {
    "baseCommit": BASE, "contentVersion": VERSION, "recordedAt": now,
    "observedHead": BASE, "uncommittedChangesIncluded": True, "articles": articles,
    "documentation": {"round": 1, "average": average},
    "visualInspection": {
        "fullCaptures": 28, "rightEdgeCaptures": 9, "unscaledTiles": 2,
        "statement": "Each listed image was actually viewed; hashes and geometry alone are not this judgment.",
        "failuresObserved": [],
    },
    "semanticLabelInspection": {
        "targets": 12, "distinctLabels": 2000, "reversePairs": 491, "kanjiFullPoolTargets": 42,
        "carriedReads": "The twenty-one unchanged word-label/vector/reverse shards are byte-identical to author-curated. Prior complete 2000-label and491-pair reads are carried, not claimed freshly repeated. The complete current42-target kanji report was read.",
        "fileBindings": label_bindings,
        "additionalMeaningPairs": pair_rows,
        "boundaries": [
            "The nine additional pairs address brightness/clarity, group/ranks or context-free English attending labels. They do not make all related characters interchangeable.",
            "Broader status, friendship, weather, lamplight, projection and group-member comparisons were considered; no further direct guard was established.",
            "The historical official-role relation of 伶人 and broad understanding relations of 亮察 remain available in the complete families/comparison pool for independent assessment. No author hypothesis is a reviewer verdict.",
            "Finite draws and modeled cutoff tiers are not arbitrary-pool safety or linguistic certification.",
        ],
    },
    "nativeCurrentRuns": native,
    "rawGateExitCodes": gates,
    "toolingTests": {"count": 497, "sha256": sha((F / "b203-tooling-tests-pre-review.txt").read_bytes())},
    "independentReviews": [], "published": False,
}

OUT.mkdir(parents=True)
shutil.copytree(F / "b203-document-round-0", OUT / "document-round-0")
write(OUT / "document-round-1/scorecard.json", scorecard)
for name in new + retained:
    destination = OUT / "document-round-1" / Path(name)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(ROOT.joinpath(*name.split("/")).read_bytes())
write(OUT / "inspection.json", record)
for source_name, target_name in (
    ("b203-author-final-diagnostics.json", "diagnostics.json"),
    ("b203-readability-author-final/results.json", "readability.json"),
    ("b203-author-final-preview/inventory.json", "preview-bindings.json"),
    ("b203-author-final-render/results.json", "render-bindings.json"),
    ("b203-author-final-right/results.json", "right-edge-bindings.json"),
    ("b203-tooling-tests-pre-review.txt", "tooling-tests.txt"),
):
    (OUT / target_name).write_bytes((F / source_name).read_bytes())
for name in ("b203_readability.py", "b203_freeze_author.py"):
    (OUT / name).write_bytes((F / name).read_bytes())
for suffix, raw in (
    ("context-jmdict.xml", context_xml),
    ("context-selection.json", (F / "b203-context-families/selection.json").read_bytes()),
):
    target = SOURCE / ("batch-203-" + suffix)
    assert not target.exists(), target
    target.write_bytes(raw)
ledger["sources"]["externalEvidence"] = "batch-203-external-evidence.json"
ledger["sources"]["contextFamilies"] = {
    "selection": "batch-203-context-selection.json", "xml": "batch-203-context-jmdict.xml",
    "entryIds": context_selection["entryIds"],
    "scope": "Two complete inspected context families, separate from the84 core families; no extra selected support or reading.",
}
ledger["authorEvidence"] = {
    "inspection": "docs/n1-reviews/batch-203-author/inspection.json",
    "diagnostics": "docs/n1-reviews/batch-203-author/diagnostics.json",
    "documentRound": 1, "contentVersion": VERSION,
    "scope": "Author checks only; three blind independent reviews and publication remain pending.",
}
ledger_path.write_text(json.dumps(ledger, ensure_ascii=False, indent=2) + "\n",
                       "utf-8", newline="\n")
print(json.dumps({"contentVersion": VERSION, "newArticles": 9, "retainedEdits": 5,
                  "visualCapturesInspected": 39, "documentAverage": average,
                  "nativeCurrentRuns": native, "publication": "pending"}, ensure_ascii=False))
