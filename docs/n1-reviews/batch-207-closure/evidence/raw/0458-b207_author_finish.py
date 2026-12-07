"""Record the completed author checks, preserving the blind-review boundary."""
from pathlib import Path
import copy
import hashlib
import json

F, ROOT = Path(__file__).parent, Path.cwd()
sha = lambda raw: hashlib.sha256(raw).hexdigest()


def read(name):
    return json.loads(F.joinpath(*name.split("/")).read_bytes())


def save(name, value):
    path = F.joinpath(*name.split("/"))
    assert not path.exists(), path
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n",
                    "utf-8", newline="\n")


manifest = json.loads((ROOT / "manifest.json").read_bytes())
binding = read("b207-final-author-binding/binding.json")
assert manifest["contentVersion"] == binding["currentContentVersion"] == "494c5621c64b6a0a"
baseline = read("b207-document-scores/baseline-hard-check-correction.json")["scores"]
provisional = copy.deepcopy(baseline)
provisional["kanji/嶺.md"][2] = 3
table_scores = copy.deepcopy(baseline)
table_scores["kanji/尭.md"][2] = 4
table_scores["kanji/尭.md"][6] = 4.5
table_scores["kanji/尭.md"][9] = 4
trials = {
    "table/desktop.png": "desktop table trial",
    "table/mobile.png": "mobile table trial, left position",
    "table/mobile-comparison-right.png": "mobile table trial, right edge",
    "bullets/desktop.png": "desktop bullets trial",
    "bullets/mobile.png": "mobile bullets trial",
}
for name in baseline:
    log_name = name.replace("/", "-") + ".lint.txt"
    output = ((F / "b207-final-author-binding" / "嶺-lint.txt") if name == "kanji/嶺.md"
              else F / "b207-format-trials" / log_name).read_text("utf-8")
    assert "2/2 checks pass" in output and "FAIL" not in output, (name, output)
save("b207-document-scores/final-assessment.json", {
    "kind": "author-self-assessment-not-independent-review",
    "contentVersion": manifest["contentVersion"], "targetAverage": 4.5, "minimumTarget": 4,
    "scope": "Numeric scores cover eleven new articles. Six retained articles receive delta-focused source/quiz checks and full-page render inspection, not wholesale re-certification.",
    "chronology": "Round-zero numbers were explicitly provisional pending lint/render. Two uninstalled formatting variants were captured before the last lint read. Final adjudication follows the one-word lint cleanup; the 尭 sample itself is unchanged.",
    "lateBaselineCorrection": {
        "scores": provisional,
        "reason": "The literal filler check found simply in 嶺. Cap that provisional readability dimension at 3; preserve the original records.",
        "evidence": "b207-format-trials/kanji-嶺.md.lint.txt",
    },
    "rounds": [
        {"round": 1, "dimension": "Readability", "change": "Remove simply from 嶺's shape-comparison sentence.",
         "scores": baseline, "decision": "keep",
         "evidence": "Exact one-token diff, fresh 2/2 lint pass and final desktop/mobile GFM captures. No metadata, Japanese or source claim changed."},
        {"round": 2, "dimension": "Scannability and visuals",
         "change": "Uninstalled two-column comparison-table trial on the unchanged 尭 shared sample.",
         "scores": table_scores, "decision": "reject",
         "evidence": "Desktop rows are clear. At 390px the explanation requires horizontal scrolling, and the right-edge view hides the compared characters. Readability/accessibility drop, so the retain criterion fails despite improved table compliance."},
        {"round": 3, "dimension": "Scannability and visuals",
         "change": "Uninstalled two-bullet comparison trial on 尭.",
         "scores": baseline, "decision": "reject",
         "evidence": "Both widths remain readable, but the strict comparisons-are-tables hard check still caps dimension 7 at 3. No measured score gain; no production formatting change."},
    ],
    "trialImagesActuallyInspected": {
        name: {"purpose": purpose, "sha256": sha((F / "b207-format-trials" / name).read_bytes())}
        for name, purpose in trials.items()
    },
    "finalScores": baseline, "finalAveragePerArticle": 4.4, "finalMinimum": 3,
    "stopped": "Two consecutive formatting trials with no acceptable gain.",
    "unresolvedRubricTarget": "Dimension 7 stays at 3 because short prose comparisons are not tables. This is a permitted below-target stop, not a claimed 4.5 pass or an unresolved rendering failure.",
    "remainingLimits": "Author assessment only. Independent linguistic, consistency and comprehensibility reviews are pending; browser captures do not certify the Android UI or a phone.",
})

captures, sources = [], {}
for prefix, selected in (("b207-author-v3", False), ("b207-author-final", True)):
    preview = read(prefix + "-preview/inventory.json")
    renders = read(prefix + "-render/results.json")
    for row in preview["articles"]:
        if (row["article"] == "kanji/嶺.md") != selected:
            continue
        name = row["article"]
        raw = (ROOT / name).read_bytes()
        assert sha(raw) == row["rawSha256"]
        assert sha(raw.replace(b"\r\n", b"\n")) == manifest["files"][name]
        sources[name] = {**row, "previewFolder": prefix + "-preview",
                         "originalContentVersion": preview["contentVersion"]}
    for row in renders["captures"]:
        if (row["article"] == "kanji/嶺.md") != selected:
            continue
        path = F / (prefix + "-render") / row["screenshot"]
        assert sha(path.read_bytes()) == row["screenshotSha256"]
        edges = []
        for table in row["facts"]["tables"]:
            if "rightEdgeCapture" in table:
                image = F / (prefix + "-render") / table["rightEdgeCapture"]
                assert sha(image.read_bytes()) == table["rightEdgeSha256"]
                edges.append({"path": str(image), "sha256": table["rightEdgeSha256"],
                              "actuallyInspected": True})
        captures.append({**row, "path": str(path), "rightEdgeImages": edges,
                         "actuallyInspected": True})
assert len(sources) == 17 and len(captures) == 34
assert sum(len(row["rightEdgeImages"]) for row in captures) == 10
save("b207-final-render-bindings.json", {
    "contentVersion": manifest["contentVersion"], "sources": sources, "captures": captures,
    "authorObservation": "Inspected 17 complete articles at both widths and all 10 right-edge table images. No broken rows, missing visible characters or document overflow established. Required tables retain horizontal reachability. Comparison-table and bullet trials were inspected separately and not installed.",
    "freshVsCarried": "32 captures use exact unchanged article bytes from v3. 嶺's two full captures and one table-edge capture were regenerated after the one-token cleanup. All images were actually inspected; hashes and geometry alone were not counted as visual review.",
    "limits": "GitHub Markdown API with local responsive CSS in headless Microsoft Edge, not the Android reader, phone fonts or accessibility certification.",
})

codes = read("b207-gates-author-v3/results.json")
assert {name for name, code in codes.items() if code} == {"lint", "reading_options"}
save("b207-author-diagnostic-reconciliation.json", {
    "kind": "author-diagnostic-analysis-withheld-from-blind-review",
    "contentVersion": manifest["contentVersion"],
    "originalExitCodes": codes,
    "readingOptions": {
        "status": "reconciled-as-overapproximation-not-a-clean-legacy-pass",
        "observation": "The sole legacy HIT is 嶺/みね versus lexical ね.",
        "mechanism": "reading_options.py:154-175 builds a fallback tier pool with need=3 independently of occupied preferred slots. Lines 240-253 union all those keys with curated_ok before issuing HIT, without proving a vacant slot.",
        "actualNativeEvidence": "Candidate has zero tested exposures in 3008 draws/47 pools. Changing only 嶺's preferred donors to 根/今/目 yields 226 exposures and exit 1. Original scripts, control and candidate output remain unchanged.",
        "limit": "Finite tested availability pools, not universal protection for arbitrary user-supplied pools. This does not clear the separate pre-existing words/峰.md reading issue.",
    },
    "legacyLint": {
        "status": "reconciled-diagnostic-exit-1-retained",
        "errors": 10, "warningCount": 29,
        "sourcedNewMetadata": "Five errors require literal structure-unclassified (n1_batch_tool.py:103-107); two reject phonetic absent from its old KANJI_KEYS allowlist (18-19,87-89). Current format/canonical validation permits the sourced formations and phonetic fields.",
        "retainedReadings": "The old exact-cell parser flags 分フン because it shares a フン／プン row, and 別わ.ける despite its explicit source qualification outside the table. 分わ.け lacks a separate row in the unchanged baseline; that inherited omission is not silently called a parser false positive or fixed in this batch.",
        "warnings": "Retained primary identities 岩/峰 are intentionally reused through explicit spelling mappings, not relabelled as 巌/嶺. Other warnings include inherited footer/curation conventions; the complete raw log remains the record.",
        "limit": "Retained-article review covers the actual B207 deltas and their interactions, not wholesale certification of their unchanged material.",
    },
    "newDonorScreen": "The fresh complete pinned-dictionary screen found zero retained primary targets for the six new whole-word reading keys. This is a dictionary screen, not a new native reverse-word run.",
    "canonicalStatus": "Final validate: zero errors; manifest rebuilt; canonical batch audit passes. Five native executions are carried under exact all-word-byte/all-kanji-header equality after the one-token prose cleanup.",
    "readiness": "Ready for independent review, not accepted or published.",
})
print(json.dumps({"scoredArticles": 11, "inspectedFullCaptures": 34, "inspectedTableEdges": 10,
                  "contentVersion": manifest["contentVersion"], "independentReview": "pending"}))
