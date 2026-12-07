"""Record review-adjusted author scores and the actually inspected correction renders."""
from pathlib import Path
import copy
import hashlib
import json
import subprocess

F, ROOT = Path(__file__).parent, Path.cwd()
INITIAL = "fa197b9370bb546a22e550997e9005304c63e038"
sha = lambda raw: hashlib.sha256(raw).hexdigest()


def save(name, record):
    path = F / name
    assert not path.exists(), path
    path.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n",
                    "utf-8", newline="\n")


manifest_raw = (ROOT / "manifest.json").read_bytes()
manifest = json.loads(manifest_raw)
assert manifest["contentVersion"] == "8e254a4d5713b13a"
previous_path = F / "b208-document-final.json"
previous = json.loads(previous_path.read_bytes())
old_rows = {r["path"]: r for r in previous["articles"]}
correction = json.loads((F / "b208-draft-v5" / "review-correction.json").read_bytes())
changed = set(correction["changedArticles"])
checks = json.loads((F / "b208-review-checks-v5" / "results.json").read_bytes())
assert checks["manifestSha256"] == sha(manifest_raw)
assert all(r["exitCode"] == 0 for r in checks["results"].values())
prior_renders_path = F / "b208-final-render-bindings.json"
prior_renders = json.loads(prior_renders_path.read_bytes())
preview = F / "b208-review-v5-preview"
render = F / "b208-review-v5-render"
preview_inventory = json.loads((preview / "inventory.json").read_bytes())
captures = json.loads((render / "results.json").read_bytes())
assert len(preview_inventory["articles"]) == 20 and len(captures["captures"]) == 24
assert {c["article"] for c in captures["captures"]} == changed
render_record = {
    "contentVersion": manifest["contentVersion"], "manifestSha256": sha(manifest_raw),
    "renderer": captures["renderer"], "browser": captures["browser"],
    "sources": {}, "captures": [],
    "authorObservation": "Inspected all 24 fresh desktop/mobile full-page images and all six fresh mobile table-right edges in this correction turn. The corrected comparisons, qualification text, linked Type explanations and dictionary names remain legible. Eight byte-identical articles carry the prior 16 full-page and seven table-edge observations.",
    "freshVsCarried": {"freshFull": 24, "freshTableEdges": 6, "carriedFull": 16, "carriedTableEdges": 7},
    "limits": "GitHub Markdown/local responsive CSS at desktop1280x900 and mobile390x844, not Android, phone font or accessibility certification. Horizontal scrolling is required for mobile tables; rightmost content is reachable.",
}
for item in preview_inventory["articles"]:
    name = item["article"]
    raw = ROOT.joinpath(*name.split("/")).read_bytes()
    assert sha(raw) == item["rawSha256"]
    assert sha(raw.replace(b"\r\n", b"\n")) == manifest["files"][name]
    if name not in changed:
        assert name in prior_renders["sources"]
        assert item["rawSha256"] == prior_renders["sources"][name]["rawSha256"]
        render_record["sources"][name] = {
            **prior_renders["sources"][name],
            "observation": "Carried prior inspection of byte-identical article; not a fresh pixel read.",
        }
        prior, = [r for r in previous["articles"] if r["path"] == name]
        assert prior["sha256"] == manifest["files"][name]
        for old in prior_renders["captures"]:
            if old["article"] != name:
                continue
            row = copy.deepcopy(old)
            assert sha(Path(row["path"]).read_bytes()) == row["screenshotSha256"]
            for edge in row["rightEdgeImages"]:
                assert sha(Path(edge["path"]).read_bytes()) == edge["sha256"]
            row["observation"] = "Carried initial inspection of unchanged article."
            render_record["captures"].append(row)
        continue
    render_record["sources"][name] = {
        **item, "previewFolder": str(preview), "previewVersion": manifest["contentVersion"],
        "canonicalManifestSha256": manifest["files"][name],
        "observation": "Fresh correction-version browser render and pixel inspection.",
    }
    for current in captures["captures"]:
        if current["article"] != name:
            continue
        image = render / current["screenshot"]
        assert sha(image.read_bytes()) == current["screenshotSha256"]
        edges = []
        for table in current["facts"]["tables"]:
            if "rightEdgeCapture" in table:
                path = render / table["rightEdgeCapture"]
                assert sha(path.read_bytes()) == table["rightEdgeSha256"]
                edges.append({"path": str(path), "sha256": table["rightEdgeSha256"],
                              "actuallyInspected": True})
        render_record["captures"].append({
            "article": name, "viewport": current["viewport"], "path": str(image),
            "screenshotSha256": current["screenshotSha256"], "facts": current["facts"],
            "rightEdgeImages": edges, "actuallyInspected": True,
            "observation": "Fresh correction-version inspection.",
        })
assert len(render_record["sources"]) == 20 and len(render_record["captures"]) == 40
assert sum(len(r["rightEdgeImages"]) for r in render_record["captures"]) == 13
save("b208-review-final-render-bindings.json", render_record)

caps = {
    "kanji/巴.md": {"Correctness": "C3-F1: the modern 包 comparison named the wrong inner shape."},
    "kanji/巽.md": {"Readability": "C3-F2: unexplained quiz-author jargon and unglossed comparison characters."},
    "kanji/庄.md": {"Correctness": "C2-F4: a sourced literal-label meaning pair was not guarded."},
    "kanji/弘.md": {"Correctness": "C2-F5: a sourced literal-label meaning pair was not guarded."},
    "kanji/彦.md": {"Readability": "C3-F3: the dictionary shorthand was undefined."},
    "kanji/彬.md": {
        "Correctness": "C1-F1/C2-F3: incomplete stated sense interpretation and an unguarded literal pair.",
        "Completeness": "C1-F1: the complementary simplicity interpretation was omitted.",
    },
    "words/巽位.md": {"Correctness": "C2-F1: the visible Type title did not distinguish the traditional on-reading compound."},
    "words/庄屋.md": {"Correctness": "C2-F2: the visible Type title omitted the taught regional distinction."},
    "words/俊彦.md": {
        "Correctness": "C2-F6: the real grader rejected the adjudicated gifted-person alternative.",
        "Completeness": "C2-F6: the required one-way acceptance and its limits were not explained.",
    },
    "words/俊足.md": {
        "Completeness": "Expanded C2-F6 correction scope requires the companion explanation here. This is not a defect verdict on the unchanged prior runner lesson.",
    },
    "words/広報.md": {"Correctness": "C2-F7: the notice/bulletin ambiguity required a sharper work prompt and a direct guard."},
    "words/文質彬彬.md": {
        "Correctness": "C1-F1: an interpretation was incorrectly presented as essential.",
        "Completeness": "C1-F1: the cited second sense was not explained.",
        "Readability": "C3-F3: the dictionary shorthand was undefined.",
    },
}
assert set(caps) == changed
baseline, revised = [], []
for i, name in enumerate(sorted(checks["articleBindings"])):
    if name in old_rows:
        row = copy.deepcopy(old_rows[name])
    else:
        assert name == "words/俊足.md"
        row = copy.deepcopy(old_rows["kanji/俊.md"])
        row.update(path=name, scope="The new companion Type explanation, its source ID and interactions; full-file readability/render check.")
        row["evidence"]["Purpose and positioning"] = "The retained heading and first sentence continue to teach the fast-runner sense."
        row["evidence"]["Completeness"] = "The new one-way gifted-person acceptance requires its own companion explanation; no broader retained-article certification."
    for key in ("beforeScores", "beforeAverage", "edit", "decision", "targetMet"):
        row.pop(key, None)
    final_scores = dict(row["scores"])
    old_raw = subprocess.check_output(["git", "show", INITIAL + ":" + name]).replace(b"\r\n", b"\n")
    row["sha256"] = sha(old_raw)
    for dimension, reason in caps.get(name, {}).items():
        row["scores"][dimension] = min(3, row["scores"][dimension])
        row["evidence"][dimension] = reason
    row["average"] = sum(row["scores"].values()) / 10
    baseline.append(copy.deepcopy(row))
    final = copy.deepcopy(row)
    final["beforeScores"] = dict(row["scores"])
    final["beforeAverage"] = row["average"]
    final["scores"] = final_scores
    final["sha256"] = manifest["files"][name]
    final["evidence"]["Readability"] = f"b208-review-checks-v5/readability-{i:02d}.txt: sentences and filler checks pass on the complete current file; terminology corrections were checked in both widths."
    final["evidence"]["Scannability and visuals"] = (
        "Fresh desktop and mobile full-page inspection, plus a mobile table-right-edge capture where present."
        if name in changed else "The exact unchanged body carries its earlier desktop/mobile/table-edge inspections; not newly inspected pixels."
    )
    related = [f for f in correction["findings"] if name in f["articles"]]
    final["edit"] = " ".join(f["change"] for f in related) if related else "None; byte-identical body carried."
    for dimension in caps.get(name, {}):
        final["evidence"][dimension] = (
            final["edit"] + " Source-backed writer adjudication, exact native checks where applicable, and current rendered passages support the bounded revision; independent confirmation remains pending."
        )
    final["average"] = sum(final["scores"].values()) / 10
    final["targetMet"] = final["average"] >= 4.5 and min(final["scores"].values()) >= 4
    assert final["targetMet"]
    assert all(final["scores"][d] >= v for d, v in row["scores"].items())
    assert (final["average"] > row["average"]) if name in changed else final["average"] == row["average"]
    final["decision"] = "keep" if name in changed else "carry unchanged"
    revised.append(final)
base_record = {
    "snapshot": INITIAL, "originalAuthorRecordSha256": sha(previous_path.read_bytes()),
    "assessmentTiming": "Assessed retrospectively against the immutable initial candidate after independent findings were adjudicated and corrections drafted. This does not pretend to be the original pre-edit scorecard.",
    "audience": previous["audience"], "target": previous["target"],
    "rubricApplication": previous["rubricApplication"], "articles": baseline,
    "limits": "Writer baseline adjusted for evidenced defects, not independent review or a measured learner study. The newly scoped retained companion is identified separately.",
}
save("b208-document-review-baseline.json", base_record)
save("b208-document-reviewed.json", {
    "contentVersion": manifest["contentVersion"], "manifestSha256": sha(manifest_raw),
    "roundZero": {"path": "b208-document-review-baseline.json",
                  "sha256": sha((F / "b208-document-review-baseline.json").read_bytes())},
    "audience": previous["audience"], "target": previous["target"],
    "rubricApplication": previous["rubricApplication"],
    "authorStatus": "Writer self-assessment after source adjudication; independent correction confirmation still pending.",
    "rounds": 1, "articles": revised, "rejectedAttempts": [],
    "stopped": "The review-adjusted correction improves every changed article's bounded score without a dimensional regression; all twenty scoped articles meet the writer target.",
    "renderBindingsSha256": sha((F / "b208-review-final-render-bindings.json").read_bytes()),
    "limits": "Scoring is not independent linguistic acceptance or Android/device certification. Unchanged passages remain outside retained-article certification.",
})
diagnostics = json.loads((F / "b208-gates-review-v5" / "results.json").read_bytes())
assert diagnostics == {
    "audit": 0, "quiz_safety": 0, "reading_exposure": 0, "reading_options": 0,
    "lint": 1, "meta_scan": 0, "word_quiz": 0, "budget": 0, "grammar": 0,
}
lint = (F / "b208-gates-review-v5" / "lint.txt").read_text("utf-8")
assert "13 error(s), 30 warning(s)" in lint
native = {}
for kind, mode in (("kanji", "reading"), ("kanji", "meaning"), ("words", "reading"), ("words", "meaning")):
    path = F / f"b208-native-{kind}-final" / (mode + "-corrected-v1") / "report.json"
    r = json.loads(path.read_bytes())
    assert r["exitCode"] == 0 and r["manifestSha256"] == sha(manifest_raw)
    native[kind + "-" + mode] = {
        "artifact": path.relative_to(F).as_posix(), "sha256": sha(path.read_bytes()),
        "resultLines": r["resultLines"],
    }
type_path = F / "b208-native-type-final-v1" / "report.json"
typed = json.loads(type_path.read_bytes())
assert typed["manifestSha256"] == sha(manifest_raw) and len(typed["changesFromInitial"]) == 2
ledger_path = ROOT / "docs" / "n1-sources" / "batch-208-progress.json"
ledger = json.loads(ledger_path.read_bytes())
section = ledger["sources"]["reviewCorrection"]
section["state"] = "Implemented and author-validated; original-reviewer confirmation and publication pending. Legacy lint remains nonzero with its documented pre-existing/obsolete-rule findings."
section["validation"] = {
    "contentVersion": manifest["contentVersion"], "manifestSha256": sha(manifest_raw),
    "native": native, "typeEvidenceSha256": sha(type_path.read_bytes()),
    "typeChangesFromInitial": typed["changesFromInitial"], "remainingTypeGradesUnchanged": 29,
    "readabilityEvidenceSha256": sha((F / "b208-review-checks-v5" / "results.json").read_bytes()),
    "diagnosticExitCodes": diagnostics,
    "legacyLint": "Exit 1: 13 errors, 30 warnings. Four pre-existing retained missing reading rows, six obsolete structure requirements and three obsolete phonetic-key errors; not clean lint.",
    "renderBindingsSha256": sha((F / "b208-review-final-render-bindings.json").read_bytes()),
    "freshVisualInspections": 30, "carriedVisualInspections": 23,
    "scorecardSha256": sha((F / "b208-document-reviewed.json").read_bytes()),
    "limits": "Bounded author checks, not independent acceptance or a published archive. No exhaustive Type uniqueness, full-app, scheduler, Room, Android font or phone claim.",
}
ledger["limits"][4] = "The correction removes the 俊彦 cue: exact 俊足 is now Alternative and しゅんそく is KanaOnly matched to 俊足. The other 29 sampled grades are unchanged. Four remaining hints do not change grading; no general synonym or prompt-uniqueness guarantee."
ledger_path.write_text(json.dumps(ledger, ensure_ascii=False, indent=2) + "\n",
                       "utf-8", newline="\n")
print(json.dumps({
    "scoredArticles": len(revised), "freshImagesInspected": 30, "carriedImages": 23,
    "reviewAdjustedBeforeAverage": sum(r["average"] for r in baseline) / 20,
    "afterAverage": sum(r["average"] for r in revised) / 20,
    "independentConfirmation": "pending",
}))
