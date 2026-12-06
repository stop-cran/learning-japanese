"""Persist B206's actual author evidence, including diagnostics and limits."""
from pathlib import Path
from datetime import datetime, timezone
import ast
import hashlib
import json
import subprocess

F, ROOT = Path(__file__).parent, Path.cwd()
DEST = ROOT / "docs" / "n1-sources"
sha = lambda raw: hashlib.sha256(raw).hexdigest()
dump = lambda value: json.dumps(value, ensure_ascii=False, indent=2) + "\n"
bindings = {}


def bind(relative):
    raw = (F / relative).read_bytes()
    bindings[relative] = sha(raw)
    return raw


def load(relative):
    return json.loads(bind(relative))


manifest_raw = (ROOT / "manifest.json").read_bytes()
manifest = json.loads(manifest_raw)
version = manifest["contentVersion"]
assert version == "f908699273b0b8a7"
paths = [DEST / f"batch-206-author-{name}.json" for name in ("scorecard", "checks")]
assert all(not p.exists() for p in paths)
preparation = load("b206-prepared-v3/receipt.json")
for name, digest in preparation["draftFiles"].items():
    assert sha((ROOT / name).read_bytes()) == digest, name
audit = load("b206-author-final-gates-v1/audit.txt")
assert audit["contentVersion"] == version and audit["manifestFresh"]
for name in ("validate.txt", "manifest.txt", "readability.json", "readability-disposition.json"):
    bind("b206-author-final-gates-v1/" + name)
readability = load("b206-author-final-gates-v1/readability-disposition.json")

codes = load("b206-gates-author-final-v1/results.json")
assert codes == {"audit": 0, "quiz_safety": 0, "reading_exposure": 0,
                 "reading_options": 1, "lint": 1, "meta_scan": 0,
                 "word_quiz": 0, "budget": 0, "grammar": 0}
gates = {name: bind(f"b206-gates-author-final-v1/{name}.txt").decode("utf-8-sig")
         for name in codes}
identical_diagnostics = {}
for name in ("quiz_safety", "reading_exposure", "reading_options", "lint", "meta_scan"):
    old = bind(f"b206-gates-author-v1/{name}.txt")
    current = (F / "b206-gates-author-final-v1" / f"{name}.txt").read_bytes()
    assert old == current
    identical_diagnostics[name] = sha(current)
assert "9 error(s), 5 warning(s)" in gates["lint"]
assert "whole-run gaps: 12; part-of-run matches not listed: 3" in gates["meta_scan"]
assert "1 problem(s)" in gates["reading_options"]

native = []
for relative in (
    "b206-native-installed-reading-v2",
    "b206-native-meaning/author-final-v1",
    "b206-native-words/reading-author-final-v1",
    "b206-native-words/meaning-author-final-v1",
):
    report = load(relative + "/report.json")
    assert report["contentVersion"] == version and report["exitCode"] == 0
    assert report["manifestSha256"] == sha(manifest_raw)
    for key, category in (("allKanjiHashes", "kanji"), ("allWordHashes", "words")):
        if key in report:
            assert report[key] == {n: h for n, h in manifest["files"].items()
                                   if n.startswith(category + "/") and n.endswith(".md")}
    output = bind(relative + "/stdout.tsv")
    errors = bind(relative + "/stderr.txt")
    assert sha(output) == report["stdoutSha256"] and sha(errors) == report["stderrSha256"]
    binary = "words.bin" if "allWordHashes" in report else "kanji.bin"
    assert sha(bind(relative + "/" + binary)) == report["inputSha256"]
    native.append({"report": relative + "/report.json",
                   "sha256": bindings[relative + "/report.json"],
                   "resultLines": [line for line in output.decode().splitlines()
                                   if line.startswith(("result\t", "sensitivity\t"))],
                   "exitCode": report["exitCode"], "limits": report["limits"]})
control = load("b206-native-installed-reading-v2/report.json")["control"]
for leaf, field in (("control-stdout.tsv", "stdoutSha256"), ("control-stderr.txt", "stderrSha256")):
    assert sha(bind("b206-native-installed-reading-v2/" + leaf)) == control[field]
assert control["exitCode"] == 1
carried = []
for relative in ("b206-carried-reverse-word-v2", "b206-carried-ureshii-v1"):
    value = load(relative + "/binding.json")
    assert value["currentContentVersion"] == version
    assert value["currentManifestSha256"] == sha(manifest_raw)
    original = bind(relative + "/original-receipt.json")
    assert sha(original) == value["originalReceiptSha256"]
    carried.append({"record": relative + "/binding.json", "sha256": bindings[relative + "/binding.json"],
                    "status": value["status"], "limits": value["limits"]})
reverse_path = "b206-author-final-v1-reverse-kanji.json"
reverse = load(reverse_path)
assert not reverse["newNonNameReadingCollisions"] and not reverse["newNameOnlyReadingCollisions"]
assert all(not row["newCardsReachable"] for row in reverse["meaningFallbackPrompts"])

old_preview = load("b206-author-v1-preview/inventory.json")
new_preview = load("b206-author-v3-preview/inventory.json")
old_by_name = {r["article"]: r for r in old_preview["articles"]}
new_by_name = {r["article"]: r for r in new_preview["articles"]}
assert new_preview["contentVersion"] == version and len(new_by_name) == 12
for name, row in new_by_name.items():
    raw = (ROOT / name).read_bytes()
    assert sha(raw) == row["rawSha256"]
    assert sha(raw.replace(b"\r\n", b"\n")) == manifest["files"][name]
    if name != "kanji/奎.md":
        assert row["rawSha256"] == old_by_name[name]["rawSha256"]
        assert row["gfmSha256"] == old_by_name[name]["gfmSha256"]


def style(relative):
    module = ast.parse(bind(relative).decode())
    return next(ast.literal_eval(n.value) for n in module.body if isinstance(n, ast.Assign)
                and any(isinstance(t, ast.Name) and t.id == "style" for t in n.targets))


assert style("b206-author-v1-preview-effective.py") == style("b206-author-v3-preview-effective.py")
old_images = load("b206-author-v1-render/results.json")
current_images = load("b206-author-v3-render/results.json")
assert current_images["contentVersion"] == version
observations = []
for capture, prefix, old in ((old_images, "b206-author-v1-render", True),
                             (current_images, "b206-author-v3-render", False)):
    for row in capture["captures"]:
        index = int(Path(row["screenshot"]).stem.split("-")[-1])
        selected = ((row["viewport"] == "desktop" and index != 1)
                    or (row["viewport"] == "mobile" and index >= 8)) if old else (
                        (row["viewport"] == "desktop" and index == 1)
                        or (row["viewport"] == "mobile" and index <= 7))
        if selected:
            relative = prefix + "/" + row["screenshot"]
            assert sha(bind(relative)) == row["screenshotSha256"]
            observations.append({"article": row["article"], "viewport": row["viewport"],
                                 "path": relative, "sha256": bindings[relative],
                                 "basis": "previously viewed; current article bytes, GFM and CSS are identical" if old else "freshly viewed final-candidate image"})
        if not old and row["viewport"] == "mobile":
            for table in row["facts"]["tables"]:
                if "rightEdgeCapture" in table:
                    relative = prefix + "/" + table["rightEdgeCapture"]
                    assert sha(bind(relative)) == table["rightEdgeSha256"]
                    observations.append({"article": row["article"], "viewport": "mobile-right-edge",
                                         "path": relative, "sha256": bindings[relative],
                                         "basis": "freshly viewed final-candidate image"})
assert len(observations) == 31
assert sum("previously viewed" in row["basis"] for row in observations) == 15
assert sum(row["viewport"] == "mobile-right-edge" for row in observations) == 7

rounds = {str(n): load(f"b206-document-scores/round-{n}.json") for n in (0, 1, 2, 3)}
correction = load("b206-document-scores/round-2-render-assessment.json")
final_scores = rounds["3"]["scores"]
assert all(sha((ROOT / name).read_bytes()) == row["rawSha256"]
           for name, row in rounds["3"]["snapshot"].items())
scorecard = {
    "schemaVersion": 1, "batch": "206", "contentVersion": version,
    "audience": rounds["0"]["audience"], "job": rounds["0"]["job"],
    "scope": "Full rubric: nine new articles. The three retained articles have bounded source/link/delta, readability and render checks, not full old-article re-certification or invented pre-edit scores.",
    "target": rounds["0"]["target"], "dimensions": rounds["0"]["dimensions"],
    "originalRoundZero": rounds["0"], "rounds": [rounds["1"], rounds["2"], correction, rounds["3"]],
    "finalRetainedScores": final_scores,
    "correctedBaselineAverage": sum(map(sum, correction["correctedScores"]["0"].values())) / 90,
    "finalAverage": sum(map(sum, final_scores.values())) / 90,
    "targetMet": False, "stoppingReason": rounds["3"]["stoppingReason"],
    "belowTarget": rounds["3"]["belowTarget"],
    "retainedCorrection": "Clarify the sound element in kanji/奎.md:26; no metadata change. Both comparison-format experiments were rejected.",
    "render": {"finalSourceCoverageComplete": True, "actualObservations": observations,
               "freshFinalImages": 16, "carriedIdenticalArticleImages": 15,
               "renderer": current_images["renderer"], "browser": current_images["browser"],
               "result": "No unresolved visual failure observed. The existing reading tables require horizontal scrolling; all seven right edges were actually viewed. All ordinary prose and kana are legible in the observed browser renders.",
               "limits": "Browser/local-CSS observation, not Android, physical-phone, font-subset or screen-reader acceptance. The header's content-version label differs in the 15 carried images; learner article bytes/GFM/CSS are equal."},
    "newArticleReadability": readability["newArticleReadability"],
    "retainedWholeArticleDiagnostic": readability["retainedFailure"],
    "acceptance": "Author measurement only. Independent three-family reviews and publication remain pending.",
}
checks = {
    "schemaVersion": 1, "batch": "206", "contentVersion": version,
    "recordedAt": datetime.now(timezone.utc).isoformat(),
    "head": subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip(),
    "uncommittedCandidateIncluded": True,
    "normalizedDraftFiles": {name: sha((ROOT / name).read_bytes().replace(b"\r\n", b"\n"))
                             for name in preparation["draftFiles"]},
    "status": "author evidence recorded with explicit diagnostic dispositions; independent review and publication pending",
    "canonicalAudit": audit, "rawGateExitCodes": codes, "freshNativeRuns": native,
    "kanjiReadingControl": control, "carriedNativeProofs": carried,
    "reverseKanjiPort": {"record": reverse_path, "sha256": bindings[reverse_path],
                         "meaningFallbackPrompts": len(reverse["meaningFallbackPrompts"]),
                         "newMeaningOptions": 0,
                         "reverseReadingChecks": len(reverse["reverseReadingChecks"]),
                         "newNonNameReadingCollisions": [], "newNameOnlyReadingCollisions": [],
                         "scope": "Fresh retained Python-port run on the final candidate, not native execution.",
                         "limits": reverse["limits"]},
    "diagnosticsByteEqualToPriorFullyReadLogs": identical_diagnostics,
    "dispositions": {
        "reading_options": {
            "exitCode": 1, "reportedProblems": 1, "prompt": "嬉/うつくしい",
            "cause": "The archived analyzer's reading_options.py:167-175 reserves three fallback keys without subtracting filled curated slots; lines 240-253 union those keys with the preferred set. Current KanjiReadings.kt:98-112 caps wrong choices at three and consumes preferred donors first.",
            "evidence": "女={おんな,め}, 子={こ,ね}, 母={はは,も}: all eight triples supply three distinct keys disjoint from target/excluded keys. They are present in N1/All/base Starter. The carried actual-selector probe returns 0/64 in each observed installed pool; deleting any one preference from 嬉 alone exposes うつくしい in 21/128 with the same full pool.",
            "disposition": "Retain the raw failure, historical reading and current card. This is a finite supported-pool overapproximation, not a basis to weaken the auditor or delete source metadata.",
            "limit": "Not a guarantee for arbitrary partial/custom pools; no Android UI/Room/physical-phone claim."
        },
        "lint": {
            "exitCode": 1, "errors": 9, "warnings": 5, "raw": gates["lint"].splitlines(),
            "errorsDisposition": "The legacy allowed-key/tag assumptions reject phonetic on four cards and require structure-unclassified on all five. Current content instructions permit sourced phonetic metadata and structural classifications. The attributed 字通 analyses and source image remain independent linguistic evidence to review.",
            "warningsDisposition": "Preserved 春 metadata/curation and words/春 citation format, plus the deliberately kana-headed うれしい identity with kanji: []. No out-of-scope inherited rewrite."
        },
        "meta_scan": {
            "exitCode": 0, "wholeRunSignals": 12, "substringSignals": 3,
            "raw": gates["meta_scan"].splitlines(),
            "disposition": "Five 字通 occurrences name the dictionary, not teaching exemplars. 楽しむ/楽しい/許す/慰める are linked, nonselected comparisons. 春's 青春/春分/春休み are inherited examples. 慰め/春休/休み are substring matches, not established word identities. The complete comparison families remain available; none of these signals licenses a new spelling or reading."
        },
        "quiz_safety": {
            "exitCode": 0, "warnings": [line for line in gates["quiz_safety"].splitlines() if line.startswith("WARN")],
            "disposition": "Residual warnings concern conservative exclusions not individually named in Notes. Do not pad the learner cards with every guard; semantic validity still requires independent review."
        },
        "reading_exposure": "Exit zero in the retained port's bounded full/padded/one-holder cases, with eight latent collisions. Its historical production wording means modeled shipped-pool cases, not a device result.",
        "readability": readability,
        "budget": "Exit zero on the current Windows checkout, without legacy warnings. Final committed package and exact downloaded ZIP checks remain separate.",
    },
    "render": scorecard["render"],
    "documentRubric": {"record": paths[0].name, "targetMet": False,
                      "stoppingReason": scorecard["stoppingReason"], "limits": scorecard["belowTarget"]},
    "artifactBindings": bindings,
    "limits": ["No unperformed unit-suite or device test is claimed; only content changed.",
               "Fresh native witnesses bind the final candidate bytes but retain their finite-pool, serialization and compile-stand-in limits.",
               "The two coordinator executions are carried with new consumed-field bindings, not silently counted as fresh runs.",
               "This record makes no publication, exact-SHA CI or downloaded-package/ZIP claim."],
}
paths[0].write_text(dump(scorecard), "utf-8", newline="\n")
checks["documentRubric"]["sha256"] = sha(paths[0].read_bytes())
paths[1].write_text(dump(checks), "utf-8", newline="\n")
ledger_path = DEST / "batch-206-progress.json"
ledger = json.loads(ledger_path.read_bytes())
assert ledger["reviewClosed"] == ledger["published"] == []
ledger["authorChecks"] = {"record": paths[1].name, "sha256": sha(paths[1].read_bytes()), "status": checks["status"]}
ledger["documentScoring"] = checks["documentRubric"]
ledger_path.write_text(dump(ledger), "utf-8", newline="\n")
print(dump({"contentVersion": version, "freshNativeRuns": len(native), "carriedExecutions": len(carried),
            "renderObservations": len(observations), "rubricTargetMet": False,
            "rawGateExitCodes": codes, "records": {p.name: sha(p.read_bytes()) for p in paths}}))
