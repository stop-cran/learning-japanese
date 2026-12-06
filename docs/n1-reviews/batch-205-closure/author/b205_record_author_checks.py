"""Bind observed author checks without implying independent acceptance."""
from pathlib import Path
from datetime import datetime, timezone
import copy
import hashlib
import json
import re
import subprocess
import zipfile

F, ROOT = Path(__file__).parent, Path.cwd()
source = ROOT / "docs" / "n1-sources"
sha = lambda b: hashlib.sha256(b).hexdigest()
load = lambda p: json.loads(p.read_bytes())
dump = lambda v: json.dumps(v, ensure_ascii=False, indent=2) + "\n"
manifest = load(ROOT / "manifest.json")
version = manifest["contentVersion"]
assert version == "e43c81ed1ef15980"
baseline = load(F / "b205-author-scorecard-round0.json")
assert baseline["contentVersion"] == version
for row in baseline["articles"]:
    assert sha(ROOT.joinpath(*row["article"].split("/")).read_bytes()) == row["rawSha256"]
targets = [source / ("batch-205-" + name + ".json") for name in ("author-scorecard", "author-checks")]
assert all(not p.exists() for p in targets)

rounds = [{"round": 0, "decision": "genuine baseline before either formatting trial",
           "articles": copy.deepcopy(baseline["articles"])}]
for number, scores, decision, observation in (
    (1, [4.5, 5, 4.5, 5, 4.5, 4.5, 4, 4.5, 4.5, 4],
     "reject: average rises from 4.45 to 4.50, but accessibility falls; the no-dimension-drop rule is not met",
     "The two-column table is clearer to scan on desktop. At 390px its 358px viewport contains 482px of table, requiring 124px of horizontal travel. The middle relationship is initially clipped and the word labels are off-screen at the right edge. All content is reachable, but this adds a navigation burden absent from the original prose."),
    (2, [4.5, 5, 4.5, 5, 4.5, 4.5, 3, 4.5, 4.5, 4.5],
     "reject: no scored gain from the retained baseline",
     "Separate bullets remain readable at both widths without horizontal travel. They preserve the original wording, but do not satisfy the generic comparison-table hard check. The other nine dimensions retain their baseline ratings; a preference for bullets is not invented as a measured improvement."),
):
    directory = F / f"b205-format-trial{number}"
    capture = load(directory / "capture.json")
    assert sha((directory / "快哉.md").read_bytes()) == capture["sourceSha256"]
    for row in capture["captures"]:
        assert sha((directory / row["image"]).read_bytes()) == row["sha256"]
    assert "2/2 checks pass" in (directory / "readability.txt").read_text("utf-8-sig")
    articles = copy.deepcopy(baseline["articles"])
    row = next(r for r in articles if r["article"] == "words/快哉.md")
    row.update({"scores": scores, "average": sum(scores) / 10, "minimum": min(scores),
                "rawSha256": capture["sourceSha256"],
                "runtimeSha256": None, "scope": "uninstalled alternative"})
    observed_images = [r["image"] for r in capture["captures"]]
    if number == 1:
        observed_images.append("mobile-table-right.png")
    rounds.append({"round": number, "testedArticle": "words/快哉.md",
                   "decision": decision, "observation": observation,
                   "articles": articles, "capture": capture,
                   "readabilitySha256": sha((directory / "readability.txt").read_bytes()),
                   "actuallyViewedImages": {n: sha((directory / n).read_bytes()) for n in observed_images},
                   "scope": "Only 快哉 was reformatted in this trial. Other articles retain round-zero scores; no alternative formatting trial is claimed for them."})
scorecard = {
    "schemaVersion": 1, "batch": "205", "contentVersion": version,
    "recordedAt": datetime.now(timezone.utc).isoformat(),
    "audience": baseline["audience"], "job": baseline["job"],
    "target": baseline["target"], "dimensions": baseline["dimensions"],
    "rubricApplication": baseline["rubricApplication"],
    "baselineEvidence": baseline["commonEvidence"],
    "baselineRecordSha256": sha((F / "b205-author-scorecard-round0.json").read_bytes()),
    "historicalProcessLimit": baseline["historicalProcessLimit"],
    "rounds": rounds, "finalRetainedArticles": baseline["articles"],
    "stoppingReason": "Two consecutive trials without a retained gain. The bounded formatting experiment stops below target; the original e43c81ed1ef15980 corpus remains byte-for-byte unchanged.",
    "targetMet": False,
    "belowTarget": "All 13 new cards retain a 3 for the strict generic comparison-table criterion and average 4.45. Four retained-edit scopes average 4.55. This is not a full-rubric pass or proof that other formatting alternatives could never help.",
    "acceptance": "Author scoring only. Independent correctness, consistency/quiz safety and comprehensibility reviews remain pending.",
}
scorecard_bytes = dump(scorecard).encode("utf-8")

bindings = {}
def bind(relative):
    raw = F.joinpath(*relative.split("/")).read_bytes()
    bindings[relative] = sha(raw)
    return raw

gate_codes = json.loads(bind("b205-gates-author-v3/results.json"))
assert gate_codes == {"quiz_safety": 0, "lint": 1, "meta_scan": 0, "word_quiz": 0, "budget": 0}
gates = {}
for name in gate_codes:
    gates[name] = bind(f"b205-gates-author-v3/{name}.txt").decode("utf-8-sig")
assert "6 error(s), 15 warning(s)" in gates["lint"]
assert "0 error(s), 22 warning(s)" in gates["quiz_safety"]
assert "-- whole-run gaps: 17; part-of-run matches not listed: 8" in gates["meta_scan"]
audit = json.loads(bind("b205-author-final-gates-v1/audit.json"))
assert audit["contentVersion"] == version and audit["manifestFresh"]
for name in ("validate.txt", "manifest.txt", "unittest.txt"):
    bind("b205-author-final-gates-v1/" + name)
unit = (F / "b205-author-final-gates-v1" / "unittest.txt").read_text("utf-8-sig")
assert re.search(r"Ran 510 tests in [\d.]+s", unit) and re.search(r"(?m)^OK$", unit)
readability = json.loads(bind("b205-draft-readability-round3/results.json"))
assert len(readability["articles"]) == 17
assert all(r["current"]["exitCode"] == 0 for r in readability["articles"])
assert all(r["current"]["exitCode"] == r["baseline"]["exitCode"]
           for r in readability["articles"] if "baseline" in r)

native = []
for relative in ("b205-native-reading/author-v3", "b205-native-meaning/author-v3",
                 "b205-native-words-v2/meaning-guarded-v2",
                 "b205-native-words-v2/reading-guarded-v2"):
    report = json.loads(bind(relative + "/report.json"))
    assert report["contentVersion"] == version and report["exitCode"] == 0
    assert report["manifestSha256"] == sha((ROOT / "manifest.json").read_bytes())
    for key, category in (("allKanjiHashes", "kanji"), ("allWordHashes", "words")):
        if key in report:
            assert report[key] == {n: h for n, h in manifest["files"].items()
                                   if n.startswith(category + "/") and n.endswith(".md")}
    stdout = bind(relative + "/stdout.tsv")
    stderr = bind(relative + "/stderr.txt")
    assert sha(stdout) == report["stdoutSha256"] and sha(stderr) == report["stderrSha256"]
    binary = "words.bin" if "allWordHashes" in report else "kanji.bin"
    assert sha(bind(relative + "/" + binary)) == report["inputSha256"]
    native.append({"report": relative + "/report.json", "reportSha256": bindings[relative + "/report.json"],
                   "resultLines": [line for line in stdout.decode().splitlines()
                                   if line.startswith(("result\t", "projection\t"))],
                   "exitCode": 0, "limits": report["limits"]})

images = []
for relative, name, sha_field in (
    ("b205-author-v3-render", "screenshot", "screenshotSha256"),
    ("b205-author-v3-table-edges", "image", "sha256"),
):
    receipt = json.loads(bind(relative + "/results.json"))
    assert receipt["contentVersion"] == version
    for row in receipt["captures"]:
        raw = bind(relative + "/" + row[name])
        assert sha(raw) == row[sha_field]
        images.append({"path": relative + "/" + row[name], "sha256": sha(raw),
                       "actualAuthorInspection": True})
detail = json.loads(bind("b205-author-v3-render-detail/inventory.json"))
for row in detail:
    raw = bind("b205-author-v3-render-detail/" + row["image"])
    assert sha(raw) == row["sha256"]
    images.append({"path": "b205-author-v3-render-detail/" + row["image"],
                   "sha256": sha(raw), "actualAuthorInspection": True})
assert len(images) == 49
for relative in ("b205-author-v3-preview/inventory.json",
                 "b205-author-v3-preview/cache-reuse.json",
                 "b205-author-meaning-tier-inventory-v2.json",
                 "b205-author-meaning-tier-compact-v2.txt",
                 "b205-native-words-v2/meaning-pre-guards-v2/report.json",
                 "b205-native-words-v2/meaning-pre-guards-v2/stdout.tsv",
                 "b205-native-words-v2/meaning-pre-guards-v2/stderr.txt",
                 "b205-gates-author-v1/quiz_safety.txt",
                 "b205-draft-readability-round0/results.json",
                 "b205-draft-readability-round1/results.json",
                 "b205-draft-readability-round2/results.json"):
    bind(relative)
checks = {
    "schemaVersion": 1, "batch": "205", "contentVersion": version,
    "observedHead": subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip(),
    "uncommittedCandidateIncluded": True, "status": "author checks recorded; independent review and publication pending",
    "canonicalAudit": audit, "unitTests": {"passed": 510, "rawLog": "b205-author-final-gates-v1/unittest.txt"},
    "rawGateExitCodes": gate_codes, "nativeRuns": native,
    "dispositions": {
        "lint": {
            "exitCode": 1, "errors": 6, "warnings": 15,
            "raw": gates["lint"].splitlines(),
            "errorsDisposition": "Legacy lint permits neither the canonical optional phonetic key (啄/嘉) nor the established structural tags (啄/喬/嘉/圭). Current content-structure instructions explicitly permit both with source grounding. Kanjipedia supplies 啄/嘉 phonetic analyses and 喬's attributed compound analysis; the separately named 字通 supplies 圭's pictograph analysis. Preserve the raw mismatch rather than changing sourced metadata to satisfy this narrower checker.",
            "warningsDisposition": "Nine warnings concern unchanged baseline 快/木/角 indexing/legacy curation. Six concern existing comparison article citation formats: 大木, 木材, 植木, 直角, 街角, 角. These are not claimed repaired by B205."
        },
        "quiz_safety": {
            "exitCode": 0, "errors": 0, "warningCount": 22,
            "warnings": [line for line in gates["quiz_safety"].splitlines() if line.startswith("WARN")],
            "disposition": "The missing direct distractor explanations were fixed. These residual warnings concern exclusions not individually named in Notes. Source meanings/context and literal pairs were inspected; do not pad learner notes with every conservative guard. This is an author disposition, not independent semantic approval."
        },
        "meta_scan": {
            "exitCode": 0, "wholeRunSignals": 17, "substringSignals": 8,
            "raw": gates["meta_scan"].splitlines(),
            "repairedNewCitationSignals": ["哉: 快哉を叫ぶ1863680", "啄: 啄木鳥1415740"],
            "remaining": [
                "喬/高い1283190 and 嘉/良い1605820 are linked comparisons, with complete families in the 130-entry packet, not licenses to assign those spellings to the new kanji.",
                "喬/高木1808780 is a scanner identity candidate. The actual botanical こうぼく reference was verified under Digital Daijisen's 高木 heading; do not replace its identity by the scanner's unrelated reading/sense candidate.",
                "圭/字通5743792 matches the dictionary's title rather than a taught lexical example.",
                "Eleven 木 example signals concern unchanged legacy examples; 材木1296660 was the narrowly corrected reading-row assignment, not a rewrite of every old citation.",
                "納/御用 and 納め signals and the eight substring matches do not establish headword/reading identity. The old 納/木/角 teaching is preserved; 哉's complete expression1863680 is explicitly cited."
            ],
            "limit": "Exit zero and substring detection are not semantic acceptance. Historical source-format gaps remain explicit."
        },
        "word_quiz": "Exit zero: no checked attested-reading/too-few problems. This scanner is not an exhaustive semantic ambiguity oracle.",
        "budget": "Exit zero on the local Windows tree; no legacy ZIP warning. These are local byte measurements, not CI or immutable-download certification.",
        "previousFailures": "Original two Notes errors, 快哉 filler/readability failure, preselection reading failures and rejected private 納/ノウ activation remain in their original artifacts. The V2 37-pair test first failed with 7,178 occurrences on the old 28-pair metadata; its nine new partial cases accounted for 6,912 plus 266 full-pool occurrences. This establishes finite native reachability of literal author cases, not linguistic ambiguity by itself."
    },
    "render": {
        "contentVersion": version, "actualFullImagesViewed": 34,
        "actualMobileRightEdgeImagesViewed": 10, "actualUnscaledDetailCropsViewed": 5,
        "images": images, "desktopWidth": 1280, "mobileWidth": 390,
        "renderer": "GitHub Markdown API bodies with local responsive CSS; Playwright headless Microsoft Edge",
        "result": "No actionable visual failure observed on the retained candidate. Existing wide reading tables require horizontal scrolling and their right edges were actually inspected. Front matter is excluded.",
        "limits": "Author visual observation, not independent peer exposure, Android/device/font/screen-reader certification or a global accessibility verdict."
    },
    "documentRubric": {"record": targets[0].name, "sha256": sha(scorecard_bytes),
                      "targetMet": False, "stoppingReason": scorecard["stoppingReason"],
                      "limits": scorecard["belowTarget"]},
    "artifactBindings": bindings,
    "limits": ["The four native witnesses are finite and retain their extraction/serialization/stand-in limits.",
               "Support/meaning choices and conservative exclusions still require independent review.",
               "No publication, exact-SHA CI or downloaded-package/ZIP claim is made by this author record."]
}
ledger_path = source / "batch-205-progress.json"
ledger = load(ledger_path)
assert ledger["reviewClosed"] == ledger["published"] == []
targets[0].write_bytes(scorecard_bytes)
targets[1].write_text(dump(checks), "utf-8", newline="\n")
ledger["authorChecks"] = {"record": targets[1].name, "sha256": sha(targets[1].read_bytes()),
                        "status": checks["status"]}
ledger["documentScoring"] = checks["documentRubric"]
ledger_path.write_text(dump(ledger), "utf-8", newline="\n")
print(dump({"contentVersion": version, "nativeRuns": len(native), "actualAuthorImages": len(images),
            "rawLintExit": 1, "metadataSignals": 25, "rubricTargetMet": False,
            "records": {p.name: sha(p.read_bytes()) for p in targets}}))
