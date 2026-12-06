"""Bind the six-card author draft without granting independent acceptance."""
from datetime import datetime, timezone
from pathlib import Path
import hashlib
import json
import subprocess
import xml.etree.ElementTree as ET

ROOT, F = Path.cwd(), Path(__file__).parent
BASE = "46ef1be9ba5f64e828dbd90c276537193a7894f1"
VERSION = "5026189a7eeb2065"
SOURCE = ROOT / "docs" / "n1-sources"
OUT = ROOT / "docs" / "n1-reviews" / "batch-204-author"


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def load(path):
    return json.loads(path.read_bytes())


def write(path, value):
    assert not path.exists(), path
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")


def git(*args):
    return subprocess.check_output(["git", "-c", "core.quotepath=false", *args], cwd=ROOT)


assert git("rev-parse", "HEAD").decode().strip() == BASE
assert git("rev-parse", "origin/main").decode().strip() == BASE
assert not OUT.exists()
ledger_path = SOURCE / "batch-204-progress.json"
ledger = load(ledger_path)
manifest_raw = (ROOT / "manifest.json").read_bytes()
manifest = json.loads(manifest_raw)
assert manifest["contentVersion"] == VERSION
assert ledger["baseCommit"] == BASE and ledger["membership"] == list("佑倖倭偲匡叡")
assert not ledger["published"] and not ledger["reviewClosed"] and not ledger["runtimePublished"]
assert len(ET.fromstring((SOURCE / "batch-204-jmdict.xml").read_bytes())) == 127
new = [f"kanji/{c}.md" for c in ledger["membership"]]
new += sorted({r["article"] for r in ledger["supportMappings"] if r["newArticle"]})
retained = sorted({r["article"] for r in ledger["changedReusedPassages"]})
assert len(new) == 12 and len(retained) == 6
preview = load(F / "b204-six-author-v2-preview" / "inventory.json")
render = load(F / "b204-six-author-v2-render" / "results.json")
edges = load(F / "b204-six-author-v2-table-edges" / "receipt.json")
assert {r["contentVersion"] for r in (preview, render, edges)} == {VERSION}
assert len(preview["articles"]) == 18
assert len(render["captures"]) == len(edges["captures"]) == 36
assert {r["article"] for r in preview["articles"]} == set(new + retained)
articles = {}
for item in preview["articles"]:
    name = item["article"]
    raw = ROOT.joinpath(*name.split("/")).read_bytes()
    assert sha(raw) == item["rawSha256"]
    assert sha(raw.replace(b"\r\n", b"\n")) == manifest["files"][name]
    articles[name] = {"workingTreeSha256": sha(raw), "manifestSha256": manifest["files"][name],
                      "scope": "new" if name in new else "retained-edit"}
for item in render["captures"]:
    assert sha((F / "b204-six-author-v2-render" / item["screenshot"]).read_bytes()) == item["screenshotSha256"]
    assert item["facts"]["documentWidth"] <= item["facts"]["width"] + 1
assert {(r["article"], r["viewport"]) for r in render["captures"]} == {
    (name, width) for name in new + retained for width in ("desktop", "mobile")}
for item in edges["captures"]:
    assert sha((F / "b204-six-author-v2-table-edges" / item["screenshot"]).read_bytes()) == item["sha256"]
    fraction = {"left": 0, "middle": 0.5, "right": 1}[item["state"]]
    assert abs(item["facts"]["left"] - item["facts"]["max"] * fraction) <= 1
assert {(r["article"], r["state"]) for r in edges["captures"]} == {
    (name, state) for name in new + retained if name.startswith("kanji/")
    for state in ("left", "middle", "right")}
readability = load(F / "b204-readability-six-author-v2" / "results.json")
assert readability["contentVersion"] == VERSION and len(readability["articles"]) == 18
for row in readability["articles"]:
    assert row["current"]["sha256"] == articles[row["article"]]["workingTreeSha256"]
    assert row["current"]["exitCode"] == 0
    if row["article"] in retained:
        assert row["baseline"]["exitCode"] == 0

native = []
for directory, compiler, input_name, input_key in (
    ("b204-native-reading", "b204-native-reading", "kanji.bin", "inputSha256"),
    ("b204-native-meaning", "b204-native-meaning", "kanji.bin", "inputSha256"),
    ("b204-native-guards", "b200-native-guards", "words.bin", "wordInputSha256"),
):
    location = F / directory / "six-author-v2"
    report = load(location / "report.json")
    assert report["contentVersion"] == VERSION and report["manifestSha256"] == sha(manifest_raw)
    assert report["exitCode"] == 0 and sha((location / input_name).read_bytes()) == report[input_key]
    for key, prefix in (("allKanjiHashes", "kanji/"), ("allWordHashes", "words/")):
        if key in report:
            assert report[key] == {n: h for n, h in manifest["files"].items()
                                   if n.startswith(prefix) and n.endswith(".md")}
    for name, key in (("stdout.tsv", "stdoutSha256"), ("stderr.txt", "stderrSha256")):
        assert sha((location / name).read_bytes()) == report[key]
    for name, key in (("Replay.kt", "compiledSourceSha256"), ("harness.jar", "compiledJarSha256")):
        assert sha((F / compiler / "compiler" / name).read_bytes()) == report[key]
    native.append({"report": f"{directory}/six-author-v2/report.json",
                   "sha256": sha((location / "report.json").read_bytes()),
                   "summary": (location / "stdout.tsv").read_text("utf-8").splitlines()[-1]})
binding = load(F / "b204-native-source-author-v2" / "receipt.json")
assert binding["observedMain"] == "a0e338c31369d797c63383471c7d201be88c403a"
for name, row in binding["bindings"].items():
    assert sha((F / "b204-native-source-author-v2" / name).read_bytes()) == row["sha256"]
    assert row["byteIdentical"] and row["sha256"] == row["retainedSha256"]
mutations = load(F / "b204-native-guard-mutations-v1" / "receipt.json")
assert len(mutations["controls"]) == 2
assert all(c["contentVersion"] == VERSION and c["exitCode"] == 1 and c["expectedRejection"]
           for c in mutations["controls"])
gates = load(F / "b204-gates-six-author-v2" / "results.json")
assert gates == {"audit": 0, "quiz_safety": 0, "reading_exposure": 0, "reading_options": 0,
                 "lint": 1, "meta_scan": 0, "word_quiz": 0, "budget": 0, "grammar": 0}
original = load(F / "b204-document-round-0" / "scorecard.json")
judgments = [
    (4.5, "Six exact source rows and127 complete families support bounded teaching, with publisher and sense qualifications. Literal native reading/meaning cases are bound; finite cases are not all-pool safety or independent linguistic approval."),
    (4.5, "The six kanji and six word openings identify help, fortune, historical designation, remembrance, correction and wisdom. They do not purport to teach unrestricted personal-name readings."),
    (4.5, "All twelve new files and six retained current/baseline files pass plain-language lint. Kana and English translations support the new examples."),
    (5, "Required sections are in order; nineteen individual frozen reading rows distinguish selected practice from source-only information."),
    (4.5, "Each new word has two translated examples with kana. Historical designation and formal vocabulary are marked rather than presented as ordinary interchangeable conversation."),
    (4.5, "Six practice readings and thirteen source-only dispositions cover all nineteen frozen member readings. Twelve reciprocal pairs and six bounded retained edits are accounted for."),
    (4.5, "All36 full desktop/mobile captures and all12 three-position table composites were viewed. Right-hand content is reachable without detached row glosses."),
    (4, "Source-only qualifications recur in the reading tables and notes to prevent overgeneralization. This is useful redundancy, but remains the least economical dimension."),
    (4.5, "Exact families, metadata, literal guards, raw diagnostics and hashes are preserved separately from author conclusions. The obsolete lint contract is not allowed to erase verified formation information."),
    (4.5, "Headings, reading cues and relative navigation are consistent. The inspected1280px/390px GFM views preserve table access; Android, physical-phone and assistive-technology acceptance remain unperformed."),
]
scores = [{"dimension": old["dimension"], "score": value, "evidence": evidence}
          for old, (value, evidence) in zip(original["scores"], judgments)]
average = sum(row["score"] for row in scores) / len(scores)
assert len(scores) == 10 and average >= 4.5 and min(r["score"] for r in scores) >= 4
now = datetime.now(timezone.utc).isoformat()
scorecard = {
    "schemaVersion": 1, "batch": "204", "round": 0, "cohort": "six-member-final",
    "assessedAt": now, "baseCommit": BASE, "contentVersion": VERSION,
    "uncommittedChangesIncluded": True, "targetAverage": 4.5, "minimumDimension": 4,
    "audience": "English-speaking Japanese learners recognizing these six name-use characters and their selected words; not a personal-name reading course.",
    "files": articles, "scores": scores, "average": average,
    "previousCohort": {"record": "original-seven-member-round-0/scorecard.json", "average": 3.75,
                       "comparable": False, "reason": "只/只今 were removed and 比叡山 was replaced by叡知; this is not a matched-cohort score improvement."},
    "historicalChanges": [
        "Replaced the nonexistent佃 distractor with an existing card.",
        "Replaced比叡山 after the separately retained reading failure; retained that failed evidence.",
        "Parked只 and只今 after their reverse-reading regression; restored今 exactly.",
        "Replaced倖's伴 distractor with位; retained倍 and供.",
        "Added linked日本/英 and匡's comparison links and completed日本/明らか source families.",
    ],
    "chronology": "These earlier changes were not individually scored at the time. The original14-file round0 remains unchanged. This is a new round0 for the twelve-file cohort, not reconstructed intermediate scores.",
    "decision": "retain current six-member author draft; independent acceptance pending",
    "stopReason": "Current-cohort author-document target met at its measured round0; no further polish round is required.",
    "render": {"renderer": render["renderer"], "browser": render["browser"],
               "desktop": "18 complete1280px captures inspected",
               "mobile": "18 complete390px captures and12 unscaled three-position reading-table composites inspected",
               "observedFailures": []},
    "limits": [
        "Author judgment only; four untagged supports require independent row-specific acceptance.",
        "Only changed passages on retained cards receive new linguistic scope; their complete historical teaching is not re-certified.",
        "Raw legacy lint remains11errors/32warnings; exact baseline and current-format reconciliation is separate.",
        "Browser/JVM evidence is not complete Android importer, UI, physical-phone, font-inventory or accessibility certification.",
    ],
}
record = {
    "baseCommit": BASE, "contentVersion": VERSION, "recordedAt": now,
    "observedHead": BASE, "uncommittedChangesIncluded": True, "articles": articles,
    "visualInspection": {"fullCaptures": 36, "tablePositionCaptures": 36, "unscaledComposites": 12,
        "statement": "All36 complete images and all12 three-position composites were actually viewed. The first30 full views are carried from the immediately preceding checkpoint; the remaining6 and all composites were viewed in this continuation.",
        "observedFailures": [], "limits": "Actual visual inspection is distinct from hash/geometry checks; this is GFM/local CSS in headless Edge, not Android."},
    "nativeCurrentRuns": native,
    "nativeSourceQualification": "The original reports retainc253e650 labels. A separate fresh retrieval at app maina0e338c3 proves byte identity of the four exercised mechanisms only.",
    "rawGateExitCodes": gates, "independentReviews": [], "published": False,
    "operationalReconciliation": [
        "Three initial six-freeze proof invocations omitted the established n1lib loader and failed before checking content. The same generated scripts then passed under b171_legacy_check.py; no dependency was installed and no production code changed.",
        "Default git diff --check flagged the newly added人 backlink's CRLF. Baseline had50CRLF lines, current51, and the added line has0trailing spaces/tabs. The explicit blank-at-eol,blank-at-eof,space-before-tab,cr-at-eol check passed without editing the retained file.",
    ],
    "pending": ["signed local candidate packaging check", "three blind independent facet reviews",
                "reconciliation", "signed fast-forward publication and exact public delivery verification"],
}
OUT.mkdir(parents=True)
write(OUT / "original-seven-member-round-0" / "scorecard.json", original)
for row in original["files"]:
    relative = Path(*row["path"].split("/"))
    raw = (F / "b204-document-round-0" / relative).read_bytes()
    assert sha(raw) == row["sha256"]
    destination = OUT / "original-seven-member-round-0" / relative
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(raw)
write(OUT / "six-member-round-0" / "scorecard.json", scorecard)
write(OUT / "inspection.json", record)
for source, target in (
    ("b204-six-author-v2-diagnostics.json", "diagnostics.json"),
    ("b204-readability-six-author-v2/results.json", "readability.json"),
    ("b204-six-author-v2-preview/inventory.json", "preview-bindings.json"),
    ("b204-six-author-v2-render/results.json", "render-bindings.json"),
    ("b204-six-author-v2-table-edges/receipt.json", "table-edge-bindings.json"),
    ("b204-native-source-author-v2/receipt.json", "native-source-binding.json"),
    ("b204-native-guard-mutations-v1/receipt.json", "guard-mutation-controls.json"),
    ("b204-freeze-validate.txt", "validation.txt"),
    ("b204-freeze-manifest.txt", "manifest-build.txt"),
):
    (OUT / target).write_bytes(F.joinpath(*source.split("/")).read_bytes())
(OUT / "b204_freeze_author.py").write_bytes(Path(__file__).read_bytes())
ledger["authorEvidence"] = {
    "inspection": "docs/n1-reviews/batch-204-author/inspection.json",
    "diagnostics": "docs/n1-reviews/batch-204-author/diagnostics.json",
    "documentCohort": "six-member-final", "documentRound": 0, "contentVersion": VERSION,
    "scope": "Author checks only; three blind independent reviews and publication remain pending.",
}
ledger_path.write_text(json.dumps(ledger, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"contentVersion": VERSION, "newArticles": len(new), "retainedEdits": len(retained),
                  "documentAverage": average, "fullImagesInspected": 36, "tableCompositesInspected": 12,
                  "nativeCurrentRuns": native, "publication": "pending"}, ensure_ascii=False))
