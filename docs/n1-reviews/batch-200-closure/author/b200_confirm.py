"""Freeze the corrected B200 sample and the missing exact label inventories."""
import hashlib
import json
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path

F = Path(__file__).parent
ROOT = Path.cwd()
INITIAL = "98790369cb1f6a32d6b6d3f6b303dcd237744721"
FINAL = "d303aac85af3c4d2481f60c7b2f8ac346e4b14e9"
sha = lambda data: hashlib.sha256(data).hexdigest()


def git(*args):
    return subprocess.check_output(
        ["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false", *args])


def blob(name):
    return git("show", FINAL + ":" + name)


assert git("rev-parse", "HEAD").decode().strip() == FINAL
assert not git("status", "--porcelain").strip()
packet = F / ("b200-confirm-" + FINAL[:12])
packet.mkdir(exist_ok=False)


def put(name, value):
    data = value.encode("utf-8") if isinstance(value, str) else value
    assert len(data) <= 17000, (name, len(data))
    (packet / name).write_bytes(data)


def document(prefix, text):
    parts, part = [], ""
    for line in text.splitlines(keepends=True):
        assert len(line.encode("utf-8")) <= 16500
        if len((part + line).encode("utf-8")) > 16500:
            parts.append(part)
            part = ""
        part += line
    if part:
        parts.append(part)
    for index, value in enumerate(parts, 1):
        put(f"{prefix}-{index:02d}.txt", value)


def json_document(prefix, value):
    document(prefix, json.dumps(value, ensure_ascii=False, indent=1) + "\n")


manifest = json.loads(blob("manifest.json"))
assert manifest["contentVersion"] == "a3286ca81ba7537f"
changed = ["kanji/餓.md", "words/頻繁.md", "words/飢餓.md", "words/駆使.md"]
document("articles", "".join("FILE " + name + "\n" + blob(name).decode("utf-8") + "\n"
                             for name in changed))
put("learner.diff", git("diff", "--unified=5", INITIAL, FINAL, "--", *changed))
put("source-record.diff", git("diff", "--unified=3", INITIAL, FINAL, "--",
                            "docs/n1-sources/batch-200-progress.json"))
for facet in ("correctness", "consistency", "comprehensibility"):
    put("original-" + facet + ".txt",
        (F / "b200-review-runs" / (facet + "-report-1.md")).read_bytes())

family_blob = blob("docs/n1-sources/batch-200-jmdict.xml")
families = {entry.findtext("ent_seq"): entry for entry in ET.fromstring(family_blob).findall("entry")}
assert len(families) == 165
ids = ["1224090", "1591080", "1244850", "1253760", "1491050"]
document("families", "".join("ENTRY " + key + "\n" +
                            ET.tostring(families[key], encoding="unicode") + "\n" for key in ids))
external = json.loads(blob("docs/n1-sources/batch-200-external-evidence.json"))
json_document("character-source", external["characterEntries"]["餓"])
document("counterparts", "".join("FILE " + name + "\n" + blob(name).decode("utf-8") + "\n"
                                 for name in ("words/激励.md", "words/飢饉.md")))
json_document("source-bindings", {
    "snapshot": FINAL, "families": ids, "whole165FamilyXmlSha256": sha(family_blob),
    "externalEvidenceSha256": sha(blob("docs/n1-sources/batch-200-external-evidence.json")),
    "articleRawSha256": {name: sha(blob(name)) for name in changed},
    "manifestSha256": sha(blob("manifest.json")),
})

delta_path = F / "b200-review-selector-delta.json"
delta = json.loads(delta_path.read_bytes())
assert delta["contentVersion"] == manifest["contentVersion"]
for name, digest in delta["changedRawSha256"].items():
    assert sha(blob(name)) == digest
assert not any(row["addedAtCutoff"] or row["newSampledSinceInitial"] or
               row["sampledOutsidePrintedTier"] or row["afterPairCoPresenceSeeds"]
               for row in delta["targets"])
json_document("selector-delta", {
    "initialSnapshot": INITIAL, "snapshot": FINAL, "fullProofSha256": sha(delta_path.read_bytes()),
    "fullProofPath": str(delta_path), "wordHeaderChanges": delta["wordHeaderChanges"],
    "fullBeforeAndAfterDraws": delta["fullBeforeAndAfterDraws"],
    "partialBeforeAndAfterDraws": delta["partialBeforeAndAfterDraws"],
    "partial": delta["partial"],
    "targets": [
        {key: value for key, value in row.items()
         if key not in {"beforeModeledTier", "currentModeledTier"}}
        | {"beforeTierCount": len(row["beforeModeledTier"]),
           "currentTierCount": len(row["currentModeledTier"])}
        for row in delta["targets"]
    ], "limits": delta["limits"],
})
for target, expected in (("頒布", 419), ("頻繁", 173)):
    row, = (row for row in delta["targets"] if row["target"] == target)
    assert len(row["currentModeledTier"]) == expected
    lines = [f"TARGET {target}; snapshot {FINAL}; complete modeled tier {expected}.\n",
             "Exact answer labels, unfiltered. No author semantic verdict is supplied.\n",
             "No sampled outside-tier labels in the supplied 100-seed post-fix sample.\n",
             "number\tword\treading\tactual English title\n"]
    lines += [f"{i}\t{item['word']}\t{item['reading']}\t{item['title']}\n"
              for i, item in enumerate(row["currentModeledTier"], 1)]
    document("labels-" + target, "".join(lines))
json_document("selector-binding", json.loads((F / "b200-native-source-binding.json").read_bytes()))

for label, phase, failures in (
    ("review-red-33", "red", 6), ("review-final-green-33", "green", 0)
):
    location = F / "b200-native-guards" / label
    raw = (location / "report.json").read_bytes()
    report = json.loads(raw)
    hashes = report.pop("allWordHashes")
    assert len(hashes) == 5778
    stdout = (location / "stdout.tsv").read_bytes()
    assert sha(stdout) == report["stdoutSha256"]
    assert stdout.decode("utf-8").splitlines()[-1] == f"result\t5778\t33\t38\t2112\t1216\t{failures}"
    if phase == "green":
        assert report["contentVersion"] == manifest["contentVersion"]
        assert report["manifestSha256"] == sha(blob("manifest.json"))
        assert hashes == {name: digest for name, digest in manifest["files"].items()
                          if name.startswith("words/") and name.endswith(".md")}
    report.update(rawReportSha256=sha(raw), rawReportPath=str(location / "report.json"),
                  wordHashCount=len(hashes), lastStdoutLine=stdout.decode("utf-8").splitlines()[-1])
    json_document("native-" + phase, report)
    document("native-" + phase + "-stdout", stdout.decode("utf-8"))
    document("native-" + phase + "-stderr", (location / "stderr.txt").read_text("utf-8"))
put("native-pairs.tsv", (F / "b200-native-guards/review-final-green-33/pairs.tsv").read_bytes())
json_document("manifest", json.loads((F / ("b200-manifest-" + FINAL[:12] + ".json")).read_bytes()))
put("package-check.txt", (F / ("b200-package-check-" + FINAL[:12] + ".txt")).read_bytes())
for name in ("audit", "quiz_safety", "reading_exposure", "reading_options", "lint",
             "meta_scan", "budget", "grammar"):
    document("gate-" + name, (F / "b200-gates-review-final" / (name + ".txt")).read_text("utf-8"))
document("unittest", (F / "b200-unit-tests-review-final.log").read_text("utf-8-sig"))
json_document("readability", json.loads((F / "b200-readability-a3286ca81ba7537f.json").read_bytes()))
capture = json.loads((F / "b200-render-review-final/results.json").read_bytes())
assert len(capture["captures"]) == 8
for row in capture["captures"]:
    assert sha((F / "b200-render-review-final" / row["screenshot"]).read_bytes()) == row["screenshotSha256"]
json_document("render-binding", {
    "snapshot": FINAL, "contentVersion": manifest["contentVersion"],
    "captureDirectory": str(F / "b200-render-review-final"), "captures": capture["captures"],
    "previewDirectory": str(F / "b200-preview-review-final-r2"),
    "scope": "Four corrected articles, both viewports. The 餓 reading-table bytes are unchanged; original right-edge evidence remains in the initial dossier. Fresh capture also exercised table travel to the right edge and reset.",
    "limits": capture["limits"],
})
put("evidence-summary.txt", """B200 corrected candidate; supplied evidence, not reviewer conclusions.
Validation: zero errors; rebuilt manifest a3286ca81ba7537f. Full Python suite: 492 tests, OK; intentional HTTP429 fixture messages and duplicate-ZIP warning retained.
Raw legacy lint remains 22 errors/30 warnings and is byte-identical to the initial lint. It is not called green. Initial baseline/structure/alias reconciliation remains in the mechanical packet.
Reading exposure retains five latent cases and one name-only one-holder case; supported production, Starter padded, and non-name one-holder counts remain zero. Reading options and word-quiz diagnostics report zero problems.
The new direct edge is 駆使/激励. Actual extracted JVM RED: 64 four-card co-presences (four summary rows) and two full-pool hits, six failure records. Current GREEN: all 33 guard cases, both orders/directions, 2112 partial and 1216 full-pool draws, zero failures.
The focused Python delta compares the signed initial candidate, not an all-exclusions-removed counterfactual: 3400 before/after full-pool draws over sixteen new targets plus 激励, and 192 partial draws. No added cutoff labels, new sampled labels, or sampled outside-tier labels. 駆使 and 激励 each lose the other; all other sixteen-target tiers remain unchanged.
Initial 101-pair Python evidence is preserved, not relabeled as a current 102-pair rerun. The old declarations remain; one new direct edge has separate focused and actual-JVM evidence.
Exact corrected Git archive: 11225 runtime hashes, 36 added, 12 modified, zero removed, zero missing/mismatched against public baseline. Four indexed ZIPs: 11226 entries including manifest. These are local committed checks, not publication or public CI.
Eight fresh desktop/mobile captures cover the four changed articles. All 38 readability records pass. Other initial article/source/image limits remain; no phone, live Android, native-speaker or universal arbitrary-pool certification.
The original reports and failed evidence-helper attempts are retained. The rejected 45-article preview is not B200 render evidence. The valid corrected preview is b200-preview-review-final-r2.
""")
put("overview.txt", f"""B200 scoped confirmation.
Initial snapshot: {INITIAL}
Corrected snapshot: {FINAL}
Base: 07b940e6fa74080a213b242ed3933f0698a1aae4
Content version: {manifest["contentVersion"]}
Local, signed, unpublished; no uncommitted changes included.

Read your own original report, learner.diff, all four complete articles and the relevant source/proof material. Retain your original limits and check the actual edits for regressions; no required verdict is prescribed.
Correctness: the changed hunger/famine contrast, explicitly identified 餓 reading, semantic-sense terminology, and direct-label guard. Complete applicable families and counterpart articles are supplied.
Consistency: both original required findings, the one-edge native/port evidence, source/manifest delta, and the complete unfiltered English-label inventories for 頒布 (419) and 頻繁 (173), previously UNVERIFIED. Inspect relevant complete comparison/family evidence for any consequential hypothesis. The initial common/mechanical packets remain available; missing evidence is a limit, not a clean finding.
Comprehensibility: both original minor findings, the other changed prose, and all eight new full desktop/mobile captures in b200-render-review-final. Source and quiz code correctness remain other facets.
All initial three reviewers have finished. Confirmations remain serial, including tool calls. Do not read another reviewer's original report or confirmation; use the normal permission flow and stop on denial.
Report your assigned facet and scoped coverage separately, exact reads/images and limitations, and dispositions of your own original findings. Optional wording suggestions were not broadened into required edits.
""")
inventory = {}
for path in sorted(packet.iterdir()):
    data = path.read_bytes()
    inventory[path.name] = {"sha256": sha(data), "bytes": len(data),
                            "lines": len(data.decode("utf-8-sig").splitlines())}
(packet / "inventory.json").write_text(json.dumps(inventory, ensure_ascii=False, indent=2) + "\n",
                                      "utf-8", newline="\n")
print(json.dumps({"snapshot": FINAL, "packet": str(packet), "payloads": len(inventory),
                  "changedArticles": len(changed), "fullEnglishLabelCounts": [419, 173]}, ensure_ascii=False))
