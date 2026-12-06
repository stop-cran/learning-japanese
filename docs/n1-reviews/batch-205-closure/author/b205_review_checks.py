"""Bind corrected-tree verification and retain the original scoring experiment."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import re
import subprocess

import yaml

F, ROOT = Path(__file__).parent, Path.cwd()
SNAPSHOT = "1319c8e35ea327d6c9742c0a6ca7d9d3b1a875b1"
VERSION = "0f55c38aad02f21e"
sources = ROOT / "docs" / "n1-sources"
manifest_raw = (ROOT / "manifest.json").read_bytes()
manifest = json.loads(manifest_raw)
assert manifest["contentVersion"] == VERSION
ledger = json.loads((sources / "batch-205-progress.json").read_bytes())
original_manifest = json.loads(subprocess.check_output(["git", "show", SNAPSHOT + ":manifest.json"]))
changed = {"kanji/啄.md", "kanji/喬.md", "kanji/嘉.md", "kanji/圭.md",
           "words/啄木.md", "words/喬木.md", "words/圭角.md"}
paths = sorted({f"kanji/{c}.md" for c in ledger["membership"]}
               | {r["article"] for r in ledger["supportMappings"]}
               | {r["article"] for r in ledger["changedReusedPassages"]})
assert len(paths) == 17
bindings = {}
sha = lambda raw: hashlib.sha256(raw).hexdigest()


def artifact(name):
    p = F.joinpath(*name.split("/"))
    raw = p.read_bytes()
    bindings[name] = sha(raw)
    return raw


def load(name):
    return json.loads(artifact(name))


def metadata(raw):
    return yaml.safe_load(raw.decode("utf-8").replace("\r\n", "\n").split("---", 2)[1])


delta = {name for name, digest in manifest["files"].items()
         if original_manifest["files"].get(name) != digest}
assert delta == changed
assert set(manifest["files"]) == set(original_manifest["files"])
articles = []
ranges = ((0x2E80, 0x2FDF), (0x3400, 0x4DBF), (0xF900, 0xFAFF), (0x20000, 0x2FFFF))
for name in paths:
    raw = ROOT.joinpath(*name.split("/")).read_bytes().replace(b"\r\n", b"\n")
    before = subprocess.check_output(["git", "show", SNAPSHOT + ":" + name])
    assert sha(raw) == manifest["files"][name], name
    expected = metadata(before)
    if name == "words/喬木.md":
        assert expected["quiz_exclusions"] == ["木", "大木"]
        expected["quiz_exclusions"].append("杏")
    assert metadata(raw) == expected, name
    hits = [{"character": c, "codePoint": f"U+{ord(c):04X}"}
            for c in sorted(set(raw.decode("utf-8")), key=ord)
            if any(low <= ord(c) <= high for low, high in ranges)]
    assert not hits, (name, hits)
    articles.append({"article": name, "runtimeSha256": sha(raw),
                     "changedSinceInitialReview": name in changed,
                     "rareHanRangeHits": hits})

gates = load("b205-gates-review-corrections-v1/results.json")
assert gates == {"audit": 1, "quiz_safety": 0, "reading_exposure": 0,
                 "reading_options": 0, "lint": 1, "meta_scan": 0,
                 "word_quiz": 0, "budget": 0, "grammar": 0}
for name in gates:
    artifact(f"b205-gates-review-corrections-v1/{name}.txt")
rerun = load("b205-gates-review-ledger-v2/results.json")
assert rerun == {"audit": 0}
audit = load("b205-gates-review-ledger-v2/audit.txt")
assert audit["contentVersion"] == VERSION and audit["dictionaryFamilies"] == 132
assert audit["readingDispositions"] == 18 and audit["curatedOfferedKeys"] == 6
validate = artifact("b205-review-correction-validate-v1.txt").decode("utf-8").strip()
assert validate == "0 error(s)"
artifact("b205-review-correction-manifest-v1.txt")
tests = artifact("b205-review-correction-unittest-v1.txt").decode("utf-8").replace("\r\n", "\n")
test_line = re.search(r"^Ran (\d+) tests in .+$", tests, re.M)
assert test_line and int(test_line.group(1)) == 510
assert re.search(r"^OK$", tests, re.M) and not re.search(r"^FAILED\b", tests, re.M)
old_package = artifact("b205-review-correction-package-v1.txt").decode("utf-8")
assert "commit " + SNAPSHOT + " contentVersion e43c81ed1ef15980" in old_package
readability = load("b205-draft-readability-review-corrections-v1/results.json")
assert len(readability["articles"]) == 17
assert all(r["current"]["exitCode"] == 0 for r in readability["articles"])
assert all(r["baseline"]["exitCode"] == 0 for r in readability["articles"] if "baseline" in r)

native = []
for folder in (
    "b205-native-reading/review-corrections-v1",
    "b205-native-meaning/review-corrections-v1",
    "b205-native-words-review-v3/meaning-guarded-v1",
    "b205-native-words-review-v3/reading-guarded-v1",
):
    record = load(folder + "/report.json")
    assert record["exitCode"] == 0 and record["contentVersion"] == VERSION
    assert record["manifestSha256"] == sha(manifest_raw)
    category, key = ("kanji/", "allKanjiHashes") if "allKanjiHashes" in record else ("words/", "allWordHashes")
    expected = {p: d for p, d in manifest["files"].items() if p.startswith(category) and p.endswith(".md")}
    assert record[key] == expected
    logs = sorted(F.joinpath(*folder.split("/")).glob("stdout.*"))
    assert len(logs) == 1
    output = artifact(logs[0].relative_to(F).as_posix())
    assert sha(output) == record["stdoutSha256"]
    lines = [line for line in output.decode("utf-8").splitlines() if line.startswith(("result\t", "projection\t"))]
    assert any(line.startswith("result\t") and line.endswith("\t0") for line in lines)
    native.append({"report": folder + "/report.json", "sha256": bindings[folder + "/report.json"],
                   "exitCode": 0, "contentVersion": VERSION, "resultLines": lines,
                   "nativeSourceRevision": record["androidRevision"], "limits": record["limits"]})
red = load("b205-native-words-review-v3/meaning-pre-guard/report.json")
assert red["exitCode"] == 1 and red["contentVersion"] == "e43c81ed1ef15980"
assert red["resultLines"] == ["result\tmeaning\t5808\t38\t40\t29184\t29184\t10240\t838"]
artifact("b205-native-words-review-v3/meaning-pre-guard/stdout.tsv")
artifact("b205-native-words-review-v3/meaning-pre-guard/stderr.txt")

render_root = "b205-review-corrections-v1-render"
renders = load(render_root + "/results.json")
edges = load(render_root + "/table-edges.json")
assert renders["contentVersion"] == edges["contentVersion"] == VERSION
assert len(renders["captures"]) == 14 and len(edges["captures"]) == 4
assert {r["article"] for r in renders["captures"]} == changed
viewed = []
for row in renders["captures"] + edges["captures"]:
    name = render_root + "/" + row["screenshot"]
    assert sha(artifact(name)) == row.get("screenshotSha256", row.get("sha256"))
    viewed.append({"article": row["article"], "file": name, "sha256": bindings[name]})
for name in ("inventory.json", "cache-reuse.json"):
    load("b205-review-corrections-v1-preview/" + name)

old_meta = (F / "b205-gates-review-freeze-v1" / "meta_scan.txt").read_text("utf-8").splitlines()
new_meta = (F / "b205-gates-review-corrections-v1" / "meta_scan.txt").read_text("utf-8").splitlines()
normalize = lambda s: re.sub(r"\.md:\d+:", ".md:LINE:", s.strip())
new_signals = sorted({normalize(s) for s in new_meta} - {normalize(s) for s in old_meta})
assert not new_signals
lint = (F / "b205-gates-review-corrections-v1" / "lint.txt").read_text("utf-8")
lint_errors = [s for s in lint.splitlines() if s.startswith("ERROR")]
assert len(lint_errors) == 6 and "6 error(s), 15 warning(s)" in lint
for name in ("b205_review_sources.py", "b205_review_preview.py", "b205_review_readability.py",
             "b205_native_words_review.py", "b205-word-cases-v3.json", "b205_review_checks.py",
             "b205-review-checks-crlf-diagnostic.json",
             "b205-review-context-v1/inventory.json", "b205-corrections-draft-v1/verification.json",
             "b205-corrections-draft-v1/learner.diff"):
    artifact(name)

record = {
    "schemaVersion": 1, "batch": "205", "originalSnapshot": SNAPSHOT,
    "recordedAt": datetime.now(timezone.utc).isoformat(),
    "contentVersion": VERSION, "manifestSha256": sha(manifest_raw),
    "scope": "Installed corrected worktree before signed review freeze; not publication acceptance.",
    "articles": articles, "canonicalAudit": audit,
    "validation": validate, "unitTests": {"summary": test_line.group(0), "result": "OK"},
    "initialGateExitCodes": gates, "correctedAuditRerun": rerun,
    "newNormalizedMetadataScanSignals": new_signals,
    "legacyLint": {
        "exitCode": 1, "rawErrors": lint_errors, "warnings": 15,
        "disposition": "Retain the raw failure. The legacy script assumes structure-unclassified and rejects phonetic, unlike the current format and source-backed cards. This is not a clean lint claim or a relaxed canonical validator.",
    },
    "native": native,
    "additionalWordPair": {"pair": ["喬木", "杏"], "beforeViolations": 838, "afterViolations": 0,
                          "beforeIncludes": "768 partial-fixture and 70 full-pool sampled violations."},
    "renders": {"renderer": renders["renderer"], "browser": renders["browser"],
                "actuallyViewedByAuthor": viewed, "desktopWidth": 1280, "mobileWidth": 390,
                "result": "All 14 full revised pages and four right-edge tables were actually opened and inspected. No clipping outside scrollable tables, unresolved table reachability, broken glyph boxes or failed anchors were observed.",
                "limits": "Browser-only evidence. Ten unchanged GFM bodies were byte-verified and reused; not a new inspection of all original 49 images or Android/phone/font/accessibility certification."},
    "glyphRangeCheck": {"ranges": ranges, "articles": 17, "articlesWithHits": 0,
                       "limits": "Documented rare-Han ranges only; not the Android font/covered-set inventory."},
    "packageScope": "The first package command checked original committed 1319/e43c, not this worktree. Candidate package checks must follow the signed corrected freeze.",
    "artifactBindings": bindings,
    "limits": ["Original-reviewer confirmations remain pending.",
               "Native witnesses are finite and do not test Type grading, importer, device or arbitrary pools.",
               "Source-only authority does not prove a written lexical example exists.",
               "The original below-target scoring experiment and all failures remain preserved."],
}

original_score = json.loads((sources / "batch-205-author-scorecard.json").read_bytes())
scored = []
for old in original_score["finalRetainedArticles"]:
    name = old["article"]
    row = dict(old)
    raw = ROOT.joinpath(*name.split("/")).read_bytes()
    row.update(rawSha256=sha(raw), runtimeSha256=sha(raw.replace(b"\r\n", b"\n")),
               changedSinceInitialReview=name in changed)
    assert len(row["scores"]) == 10
    row["average"] = round(sum(row["scores"]) / 10, 2)
    row["minimum"] = min(row["scores"])
    scored.append(row)
assert len(scored) == 17
score = {
    "schemaVersion": 1, "batch": "205", "contentVersion": VERSION,
    "originalRecord": "batch-205-author-scorecard.json",
    "originalRecordSha256": sha((sources / "batch-205-author-scorecard.json").read_bytes()),
    "audience": original_score["audience"], "job": original_score["job"],
    "target": original_score["target"], "dimensions": original_score["dimensions"],
    "scope": "Corrective grounding and ten-dimension reassessment, not a third formatting experiment. The original contemporary scores and two rejected trials are preserved.",
    "reviewQualification": "Independent review exposed factual, coverage and source-clarity gaps not caught by the original optimistic self-scores. Those original values are historical judgments, not proof of correctness. Required factual repairs are retained independently of optional formatting optimization; no numerical gain over that original scorecard is claimed.",
    "reassessmentEvidence": {
        "Correctness": "Seven corrections are bound to exact dictionary/publisher observations, the governing source-only clause and fresh native witnesses. Final independent confirmation remains pending; no maximum score.",
        "Purpose and positioning": "喬/喬木 now state recognition versus current production. The other openings retain their bounded learning jobs.",
        "Readability": "All 17 current files pass the actual lint; retained files also match their four accepted-base passes. 字通 and biwa now have accessible readings/glosses.",
        "Structure": "All canonical section order and four retained scopes remain intact.",
        "Time to first success": "Existing translated examples and linked selected readings remain; the revised 喬木 example demonstrates recognition rather than ordinary production.",
        "Completeness": "All 18 raw readings remain explained or qualified; 喬い is explicit, and the two no-verified-written-example claims are bounded under the task contract.",
        "Scannability and visuals": "The seven revised pages and four scrolled table edges were actually viewed at both widths. Prose peer comparisons still fail the strict generic comparison-table check, retaining the score of 3.",
        "Economy": "Add only the source/use distinctions and missing glosses. Do not expand optional 納 or generic gem comparisons.",
        "Maintainability": "Preserve the 130-family original; add two complete context families, exact source notes, the canonical exclusion row and regenerated manifest.",
        "Consistency and accessibility": "Relative links and metadata invariants pass. Browser tables remain reachable; no native Android or accessibility acceptance is inferred.",
    },
    "articles": scored, "targetMet": False,
    "stoppingReason": "Retain the original permitted stop after two no-gain formatting trials. Factual corrections do not erase that history or pass the strict comparison-table criterion.",
    "belowTarget": "All 13 new cards retain average 4.45 and scannability 3; four retained-edit scopes average 4.55. These are bounded author judgments, not independent review verdicts.",
    "renderEvidence": "batch-205-review-checks.json",
}
outputs = {"batch-205-review-checks.json": record, "batch-205-review-scorecard.json": score}
for name in outputs:
    assert not (sources / name).exists(), name
for name, data in outputs.items():
    raw = (json.dumps(data, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
    (sources / name).write_bytes(raw)
    print(name, sha(raw))
