"""Preserve B204 review fixes and their evidence without granting acceptance."""
from datetime import datetime, timezone
from pathlib import Path
import hashlib
import json
import subprocess

ROOT, F = Path.cwd(), Path(__file__).parent
BASE = "46ef1be9ba5f64e828dbd90c276537193a7894f1"
INITIAL = "33545cd8713e21c077d80b8c9db8cc82700bb4ff"
VERSION = "53ee7b2312be6034"
OUT = ROOT / "docs/n1-reviews/batch-204-author/revision-1"
sha = lambda raw: hashlib.sha256(raw).hexdigest()
load = lambda path: json.loads(path.read_bytes())
git = lambda *args: subprocess.check_output(
    ["git", "-c", "core.quotepath=false", *args], cwd=ROOT
)
encode = lambda value: (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode()
assert git("rev-parse", "HEAD").decode().strip() == INITIAL
assert git("rev-parse", "origin/main").decode().strip() == BASE
assert {p.name for p in OUT.iterdir()} == {".gitattributes"}
assert (OUT / ".gitattributes").read_bytes().replace(b"\r\n", b"\n") == b"* -text\n"
ledger_path = ROOT / "docs/n1-sources/batch-204-progress.json"
ledger = load(ledger_path)
manifest_raw = (ROOT / "manifest.json").read_bytes()
manifest = json.loads(manifest_raw)
assert manifest["contentVersion"] == VERSION
assert ledger["membership"] == list("佑倖倭偲匡叡")
assert ledger["baseCommit"] == ledger["selectionBase"] == BASE
assert not ledger["published"] and not ledger["runtimePublished"] and not ledger["reviewClosed"]
initial_ledger = json.loads(git("show", INITIAL + ":docs/n1-sources/batch-204-progress.json"))
for field in ("readingDispositions", "supportMappings", "requiredReciprocalPairs",
              "changedReusedPassages", "membership"):
    assert ledger[field] == initial_ledger[field], field
new = [f"kanji/{c}.md" for c in ledger["membership"]]
new += sorted({r["article"] for r in ledger["supportMappings"] if r["newArticle"]})
retained = sorted({r["article"] for r in ledger["changedReusedPassages"]})
assert len(new) == 12 and len(retained) == 6
initial_author = ROOT / "docs/n1-reviews/batch-204-author"
initial_score_raw = (initial_author / "six-member-round-0/scorecard.json").read_bytes()
initial_score = json.loads(initial_score_raw)
preview = load(F / "b204-review-v1-preview/inventory.json")
render = load(F / "b204-review-v1-render/results.json")
edges = load(F / "b204-review-v1-table-edges/receipt.json")
readability = load(F / "b204-readability-six-review-v1/results.json")
assert {x["contentVersion"] for x in (preview, render, edges, readability)} == {VERSION}
assert len(preview["articles"]) == len(readability["articles"]) == 18
assert len(render["captures"]) == len(edges["captures"]) == 36
articles = {}
for item in preview["articles"]:
    name = item["article"]
    raw = ROOT.joinpath(*name.split("/")).read_bytes()
    assert sha(raw) == item["rawSha256"]
    assert sha(raw.replace(b"\r\n", b"\n")) == manifest["files"][name]
    if name in retained:
        assert sha(raw) == initial_score["files"][name]["workingTreeSha256"]
        assert raw.replace(b"\r\n", b"\n") == git("show", INITIAL + ":" + name).replace(
            b"\r\n", b"\n")
    articles[name] = {
        "workingTreeSha256": sha(raw), "manifestSha256": manifest["files"][name],
        "scope": "new" if name in new else "retained-edit",
    }
assert set(articles) == set(new + retained)
fresh_images = []
for item in render["captures"]:
    assert sha((F / "b204-review-v1-render" / item["screenshot"]).read_bytes()) == item["screenshotSha256"]
    assert item["facts"]["documentWidth"] <= item["facts"]["width"] + 1
    if item["article"] in new:
        fresh_images.append({
            "path": "b204-review-v1-render/" + item["screenshot"],
            "sha256": item["screenshotSha256"],
            "article": item["article"], "viewport": item["viewport"],
        })
assert len(fresh_images) == 24
for item in edges["captures"]:
    assert sha((F / "b204-review-v1-table-edges" / item["screenshot"]).read_bytes()) == item["sha256"]
    fraction = {"left": 0, "middle": 0.5, "right": 1}[item["state"]]
    assert abs(item["facts"]["left"] - item["facts"]["max"] * fraction) <= 1
fresh_tables = []
for index, ch in enumerate(ledger["membership"], 1):
    name = f"b204-review-v1-table-edges/table-{index:02}.png"
    fresh_tables.append({"path": name, "sha256": sha((F / name).read_bytes()),
                         "article": f"kanji/{ch}.md"})
for row in readability["articles"]:
    assert row["current"]["sha256"] == articles[row["article"]]["workingTreeSha256"]
    assert row["current"]["exitCode"] == 0
    if row["article"] in retained:
        assert row["baseline"]["exitCode"] == 0

artifacts, bindings = {}, {}


def add(name, source):
    path = F / source
    raw = path.read_bytes()
    assert name not in artifacts
    artifacts[name] = raw
    bindings[source] = {"archive": name, "sha256": sha(raw), "bytes": len(raw)}


current_runs = []
run_specs = (
    ("reading", "b204-native-reading/six-review-v1", "b204-native-reading",
     "kanji.bin", "inputSha256", "result\t2039\t118\t6\t71\t4544\t0"),
    ("meaning", "b204-review-native-meaning-broad-v1/six-review-v1",
     "b204-review-native-meaning-broad-v1",
     "kanji.bin", "inputSha256", "result\t2039\t70\t26880\t7808\t0"),
    ("word-guards", "b204-review-native-guards-v1/six-review-v1", "b200-native-guards",
     "words.bin", "wordInputSha256", "result\t5801\t20\t25\t1280\t800\t0"),
)
for label, directory, compiler, binary, binary_key, expected in run_specs:
    report = load(F / directory / "report.json")
    assert report["contentVersion"] == VERSION and report["exitCode"] == 0
    assert report["manifestSha256"] == sha(manifest_raw)
    assert sha((F / directory / binary).read_bytes()) == report[binary_key]
    for key, prefix in (("allKanjiHashes", "kanji/"), ("allWordHashes", "words/")):
        if key in report:
            assert report[key] == {n: h for n, h in manifest["files"].items()
                                   if n.startswith(prefix) and n.endswith(".md")}
    for name, key in (("stdout.tsv", "stdoutSha256"), ("stderr.txt", "stderrSha256")):
        assert sha((F / directory / name).read_bytes()) == report[key]
        add(f"native/{label}/{name}", directory + "/" + name)
    assert (F / directory / "stdout.tsv").read_text("utf-8").splitlines()[-1] == expected
    for name, key in (("Replay.kt", "compiledSourceSha256"), ("harness.jar", "compiledJarSha256")):
        assert sha((F / compiler / "compiler" / name).read_bytes()) == report[key]
    add(f"native/{label}/report.json", directory + "/report.json")
    add(f"native/{label}/Replay.kt", compiler + "/compiler/Replay.kt")
    current_runs.append({"label": label, "report": f"native/{label}/report.json",
                         "sourceReport": directory + "/report.json", "summary": expected})

regressions = []
for label, directory, red_result, green_result in (
    ("four-kanji-guards", "b204-review-native-meaning-v1",
     "result\t2039\t4\t1536\t768\t1536", "result\t2039\t4\t1536\t768\t0"),
    ("two-legitimate-word-contrasts", "b204-review-native-word-contrast-v1",
     "result\t5801\t2\t128\t128", "result\t5801\t2\t128\t0"),
):
    red = load(F / directory / "red/report.json")
    green = load(F / directory / "green/report.json")
    assert red["exitCode"] == 1 and green["exitCode"] == 0
    assert red["contentVersion"] == "5026189a7eeb2065" and green["contentVersion"] == VERSION
    for field in ("compiledSourceSha256", "compiledJarSha256"):
        assert red[field] == green[field]
    for phase, report, expected in (("red", red, red_result), ("green", green, green_result)):
        for name, key in (("stdout.tsv", "stdoutSha256"), ("stderr.txt", "stderrSha256")):
            assert sha((F / directory / phase / name).read_bytes()) == report[key]
            add(f"regressions/{label}/{phase}/{name}", directory + "/" + phase + "/" + name)
        assert (F / directory / phase / "stdout.tsv").read_text("utf-8").splitlines()[-1] == expected
        add(f"regressions/{label}/{phase}/report.json", directory + "/" + phase + "/report.json")
    regressions.append({"case": label, "red": red_result, "green": green_result,
                        "sameCompiledSourceAndJar": True})

expected_gates = {"audit": 0, "quiz_safety": 0, "reading_exposure": 0,
                  "reading_options": 0, "lint": 1, "meta_scan": 0,
                  "word_quiz": 0, "budget": 0, "grammar": 0}
gates = load(F / "b204-gates-six-review-v1/results.json")
assert gates == expected_gates
diagnostics = load(F / "b204-six-review-v1-diagnostics.json")
assert diagnostics["contentVersion"] == VERSION
assert diagnostics["revisionComparison"]["unchangedLintDiagnosticLists"]
assert diagnostics["revisionComparison"]["metadataSignalsUnchangedExceptLineNumbers"]
assert "0 error(s)" in (F / "b204-review-v1-validate.txt").read_text("utf-8")
assert VERSION in (F / "b204-review-v1-manifest.txt").read_text("utf-8")
for path in sorted((F / "b204-gates-six-review-v1").iterdir()):
    assert path.is_file()
    add("gates/" + path.name, path.relative_to(F).as_posix())
for source, target in (
    ("b204-six-review-v1-diagnostics.json", "diagnostics.json"),
    ("b204-readability-six-review-v1/results.json", "readability.json"),
    ("b204-review-v1-preview/inventory.json", "preview-bindings.json"),
    ("b204-review-v1-render/results.json", "render-bindings.json"),
    ("b204-review-v1-table-edges/receipt.json", "table-edge-bindings.json"),
    ("b204-prose-reflow-v1.json", "prose-reflow.json"),
    ("b204-kanji-cases-review-v1.json", "kanji-cases.json"),
    ("b204-word-cases-review-v1.json", "word-cases.json"),
    ("b204-native-source-author-v2/receipt.json", "native-source-binding.json"),
    ("b204-review-v1-validate.txt", "validation.txt"),
    ("b204-review-v1-manifest.txt", "manifest-build.txt"),
    ("b204-correctness-finding-check-v1.json", "correctness-finding-check.json"),
    ("b204-correctness-process-exception.json", "correctness-process-exception.json"),
    ("b204-support-policy-news2-original.json", "support-policy-news2-original.json"),
    ("b204-review-native-word-contrast-v1/setup-failure.json", "word-contrast-setup-failure.json"),
    ("b204-freeze-revision-attribute-setup-failure.json", "freeze-attribute-setup-failure.json"),
    ("b204-review-hiei-alternative-v1/report.json", "hiei-initial-candidate/report.json"),
    ("b204-review-hiei-alternative-v1/stdout.tsv", "hiei-initial-candidate/stdout.tsv"),
    ("b204-review-hiei-alternative-v1/stderr.txt", "hiei-initial-candidate/stderr.txt"),
):
    add(target, source)
for facet in ("correctness", "consistency", "comprehensibility"):
    for path in sorted((F / "b204-review-runs").glob(facet + "-report-*.md")):
        add("initial-reports/" + path.name, path.relative_to(F).as_posix())

now = datetime.now(timezone.utc).isoformat()
judgments = [
    (4.5, "The false匠 interior is now斤. Four missing direct guards and two overbroad word guards have literal native RED/GREEN evidence. Source-backed teaching remains bounded; independent confirmation is pending."),
    (4.5, "Openings still identify the six character meanings and selected words for English-speaking learners, not a personal-name reading course."),
    (4.5, "Pipeline jargon is replaced with learner-facing reference/practice explanations. New kana clarify comparisons and verb forms. All18 current files and the six exact baselines pass the unchanged readability checker."),
    (5, "Required sections remain in order. All19 frozen readings remain individually explained; six are practiced and13 are source-only."),
    (4.5, "Every new word retains two translated examples with kana and contextual limitations. Revisions preserve the intended historical, formal and inferential distinctions."),
    (4.5, "All19 reading dispositions,12 reciprocal pairs and six retained changes are unchanged. Revised70 kanji guards and20 word guards are bound separately from two legitimate contrasts."),
    (4.5, "All24 revised new-article desktop/mobile images and six three-position table composites were viewed. Unwrapping removes the observed ragged hard breaks. Unchanged retained articles carry separately identified prior visual evidence."),
    (4, "Source-only qualifications remain intentionally repetitive enough to discourage overgeneralization; no numeric improvement is claimed merely for reflow."),
    (4.5, "Original reports, native failures and the erroneous initial score are preserved. Current source/manifest/render bindings and exact diagnostic reconciliation are separate from acceptance."),
    (4.5, "Terminology, kana cues, headings and relative links are consistent in the inspected GFM views. Android, physical-phone and assistive-technology acceptance remain unperformed."),
]
scores = [{"dimension": old["dimension"], "score": value, "evidence": evidence}
          for old, (value, evidence) in zip(initial_score["scores"], judgments)]
average = sum(row["score"] for row in scores) / len(scores)
assert len(scores) == 10 and average == 4.5 and min(r["score"] for r in scores) >= 4
caps = [
    {"dimension": "Correctness", "cap": 3,
     "reason": "The original 工-in-匠 statement was wrong; native review also established missing and overbroad guards."},
    {"dimension": "Readability", "cap": 3,
     "reason": "Reviewer identified undefined authoring jargon in learner explanations despite a passing automated lint."},
    {"dimension": "Scannability and visuals", "cap": 3,
     "reason": "The supplied GFM render exposed narrow hard-wrap breaks overlooked in the original author judgment."},
]
effective_initial = [min(row["score"], next(
    (cap["cap"] for cap in caps if cap["dimension"] == row["dimension"]), row["score"]))
    for row in initial_score["scores"]]
scorecard = {
    "schemaVersion": 1, "batch": "204", "round": 1, "cohort": "six-member-final",
    "assessedAt": now, "baseCommit": BASE, "previousSnapshot": INITIAL,
    "contentVersion": VERSION, "uncommittedChangesIncluded": True,
    "audience": initial_score["audience"], "targetAverage": 4.5, "minimumDimension": 4,
    "files": articles, "scores": scores, "average": average,
    "originalRecord": {"path": "../six-member-round-0/scorecard.json",
                       "sha256": sha(initial_score_raw), "reportedAverage": 4.5},
    "retrospectiveCorrection": {
        "hardCheckCaps": caps, "effectiveInitialCeiling": sum(effective_initial) / 10,
        "scope": "Explicit later correction of the original author's judgment, not a contemporaneous score, a rewritten record, or an invented intermediate revision.",
    },
    "changes": [
        "Corrected匡's comparison to斤 in匠; added整 and叡's眼/弁/帝 direct guards.",
        "Removed天佑's運/幸運 guards so legitimate contrasting answer sets remain drawable.",
        "Replaced pipeline jargon, supplied selective kana, and unwrapped only the12 new learner files.",
    ],
    "decision": "retain revised author draft; original-reviewer confirmation and row-specific support acceptance remain pending",
    "stopReason": "Author-document target met after review corrections; do not infer independent or publication acceptance.",
    "chronology": "Substantive corrections and token-preserving reflow were made as one coherent revision. No separate unmeasured intermediate scores are manufactured.",
    "limits": initial_score["limits"],
}
inspection = {
    "baseCommit": BASE, "previousSnapshot": INITIAL, "contentVersion": VERSION,
    "recordedAt": now, "uncommittedChangesIncluded": True, "articles": articles,
    "visualInspection": {
        "freshFullImages": fresh_images, "freshUnscaledTableComposites": fresh_tables,
        "freshViewStatement": "Six new kanji at both widths were viewed in the preceding checkpoint; all six new words at both widths and all six new-kanji table composites were viewed in this continuation.",
        "carriedRetainedArticles": retained,
        "carriedInspectionPath": "../inspection.json",
        "carriedInspectionSha256": sha((initial_author / "inspection.json").read_bytes()),
        "carryBasis": "All six retained files are byte-identical to their initial author-render inputs and canonically identical to the initial committed review snapshot.",
        "observedFailures": [],
        "limits": "Generated but not freshly inspected retained-file captures are not counted as new visual reads. GFM/local CSS in headless Edge is not Android or a physical phone.",
    },
    "nativeCurrentRuns": current_runs, "nativeRegressions": regressions,
    "rawGateExitCodes": gates,
    "diagnostics": "Raw legacy lint remains11errors/32warnings, with unchanged exact diagnostic lists. Metadata retains49 signals. Four new Notes-location advisories correspond to the newly necessary direct guards.",
    "hieiScope": "The separately recompiled hypothetical alternative remains bound to33545cd8, not this revised runtime. Its114/128 unsafe results are diagnostic evidence, not current-card or all-pool certification.",
    "independentConfirmations": [], "published": False,
    "pending": ["signed revision snapshot", "original-reviewer confirmations",
                "reconciliation", "committed packaging", "signed publication and exact public delivery"],
}
artifacts["scorecard.json"] = encode(scorecard)
artifacts["inspection.json"] = encode(inspection)
artifacts["proof-bindings.json"] = encode(bindings)
artifacts["b204_freeze_revision.py"] = Path(__file__).read_bytes()
artifacts["b204_revision_diagnostics.py"] = (F / "b204_revision_diagnostics.py").read_bytes()
inventory = {}
for name, raw in sorted(artifacts.items()):
    path = OUT / name
    assert not path.exists(), path
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(raw)
    inventory[name] = {"sha256": sha(raw), "bytes": len(raw)}
(OUT / "inventory.json").write_bytes(encode(inventory))
ledger["reviewRevision"]["authorEvidence"] = {
    "inspection": OUT.relative_to(ROOT).as_posix() + "/inspection.json",
    "scorecard": OUT.relative_to(ROOT).as_posix() + "/scorecard.json",
    "inventorySha256": sha((OUT / "inventory.json").read_bytes()),
    "contentVersion": VERSION, "confirmationStatus": "pending",
}
ledger_path.write_bytes(encode(ledger))
assert (ROOT / "manifest.json").read_bytes() == manifest_raw
print(json.dumps({"contentVersion": VERSION, "articles": len(articles),
                  "freshFullViews": len(fresh_images), "freshTableViews": len(fresh_tables),
                  "carriedRetainedArticles": len(retained), "authorAverage": average,
                  "retrospectiveInitialCeiling": scorecard["retrospectiveCorrection"]["effectiveInitialCeiling"],
                  "artifacts": len(inventory), "nativeRegressions": regressions,
                  "independentAcceptance": False}, ensure_ascii=False))
