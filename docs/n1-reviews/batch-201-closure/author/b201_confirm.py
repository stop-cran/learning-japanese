"""Freeze the corrected B201 sample for serial original-reviewer confirmation."""
import hashlib
import json
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path

F, ROOT = Path(__file__).parent, Path.cwd()
INITIAL = "39c357fdff8467546d66eb18c2460b8c25e2408a"
FINAL = "8097368be793bcc5cae0c26b7385e04311cdb265"
BASE = "20a0dc460f0ec0c8fcc42fc3c99fa2508023edc3"
sha = lambda data: hashlib.sha256(data).hexdigest()
load = lambda name: json.loads((F / name).read_bytes())


def git(*args):
    return subprocess.check_output(
        ["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false", *args], cwd=ROOT)


def blob(name, ref=FINAL):
    return git("show", ref + ":" + name)


assert git("rev-parse", "HEAD").decode().strip() == FINAL
assert not git("status", "--porcelain").strip()
packet = F / ("b201-confirm-" + FINAL[:12])
packet.mkdir(exist_ok=False)


def put(name, value):
    data = value.encode("utf-8") if isinstance(value, str) else value
    assert len(data) <= 17000, (name, len(data))
    (packet / name).write_bytes(data)


def document(prefix, text):
    part, data = 1, ""
    for line in text.splitlines(keepends=True):
        assert len(line.encode("utf-8")) <= 16500
        if len((data + line).encode("utf-8")) > 16500:
            put(f"{prefix}-{part:02d}.txt", data)
            part, data = part + 1, ""
        data += line
    if data:
        put(f"{prefix}-{part:02d}.txt", data)


def json_document(prefix, value):
    document(prefix, json.dumps(value, ensure_ascii=False, indent=1) + "\n")


manifest = json.loads(blob("manifest.json"))
assert manifest["contentVersion"] == "53b2f55f4b9cc825"
changed = [*(f"kanji/{char}.md" for char in "騰髄魂麗麻"),
           *(f"words/{word}.md" for word in ("沸騰", "霊魂", "魂"))]
assert set(git("diff", "--name-only", INITIAL, FINAL, "--", "kanji", "words").decode().splitlines()) == set(changed)
document("articles", "".join("FILE " + name + "\n" + blob(name).decode("utf-8") + "\n" for name in changed))
put("learner.diff", git("diff", "--unified=5", INITIAL, FINAL, "--", *changed))
document("source-record-diff", git("diff", "--unified=3", INITIAL, FINAL, "--",
    *(f"docs/n1-sources/batch-201-{name}.json" for name in
      ("progress", "external-evidence", "jmdict-selection"))).decode("utf-8"))
for facet in ("correctness", "consistency", "comprehensibility"):
    put("original-" + facet + ".txt", (F / "b201-review-runs" / (facet + "-report-1.md")).read_bytes())

ground = load("b201-review-grounding/inventory.json")
for name, row in ground["files"].items():
    assert sha((F / "b201-review-grounding" / name).read_bytes()) == row["sha256"]
family_path = "docs/n1-sources/batch-201-jmdict.xml"
families = {e.findtext("ent_seq"): e for e in ET.fromstring(blob(family_path)).findall("entry")}
old_families = {e.findtext("ent_seq"): e for e in ET.fromstring(blob(family_path, INITIAL)).findall("entry")}
assert len(families) == 76 and len(old_families) == 71
assert all(ET.tostring(families[k]) == ET.tostring(v) for k, v in old_families.items())
ids = sorted(set(ground["entryIds"]) | {"1352290", "1352320", "1352570", "2665990"})
assert len(ids) == 14
document("families", "".join("ENTRY " + key + "\n" + ET.tostring(families[key], encoding="unicode") + "\n"
                            for key in ids))
counterparts = [r["path"] for r in ground["articles"]]
for row in ground["articles"]:
    assert sha(blob(row["path"])) == row["gitBytesSha256"]
document("counterparts", "".join("FILE " + name + "\n" + blob(name).decode("utf-8") + "\n"
                                 for name in counterparts))
external = json.loads(blob("docs/n1-sources/batch-201-external-evidence.json"))
json_document("character-sources", {k: external["characterEntries"][k] for k in "騰髄魂麗麻"})
json_document("headed-evidence", {
    "spellingAndCollocation": load("b201-correctness-evidence-39c357fdff84/source-evidence.json"),
    "additionalHeadedSources": load("b201-review-source-rulings.json")["freshHeadedEvidence"],
    "limits": "Source headings, short clauses and recorded inspection extents; not peer reports or prescribed conclusions. Complete proprietary fetched pages remain private.",
})
all_articles = load("b201-preview-review-final/inventory.json")["articles"]
raw_unchanged, body_unchanged = [], []
for row in all_articles:
    name = row["article"]
    assert sha(blob(name)) == row["rawSha256"]
    if blob(name) == blob(name, INITIAL):
        raw_unchanged.append(name)
    if blob(name).split(b"---", 2)[2] == blob(name, INITIAL).split(b"---", 2)[2]:
        body_unchanged.append(name)
assert len(raw_unchanged) == 15 and len(body_unchanged) == 18
json_document("source-bindings", {
    "snapshot": FINAL, "initialSnapshot": INITIAL, "baseCommit": BASE,
    "manifestSha256": sha(blob("manifest.json")), "contentVersion": manifest["contentVersion"],
    "articleRawSha256": {name: sha(blob(name)) for name in changed},
    "unchangedRawArticles": raw_unchanged, "unchangedBodies": body_unchanged,
    "completeFamiliesSupplied": ids, "whole76FamilyXmlSha256": sha(blob(family_path)),
    "allInitial71FamiliesUnchanged": True,
    "newCanonicalFamilies": sorted(families.keys() - old_families.keys()),
    "counterpartRawSha256": {name: sha(blob(name)) for name in counterparts},
})

delta = load("b201-review-label-delta.json")
json_document("label-delta", {k: v for k, v in delta.items() if k != "newTargetVectors"})
readable = F / "b201-review-label-readable"
for name, row in load("b201-review-label-readable/inventory.json").items():
    raw = (readable / name).read_bytes()
    assert sha(raw) == row["sha256"]
    put("new-role-" + name, raw)
json_document("label-bindings", {
    "fullDeltaSha256": sha((F / "b201-review-label-delta.json").read_bytes()),
    "fullDeltaPath": str(F / "b201-review-label-delta.json"),
    "all35VectorDirectory": str(F / "b201-labels-review-final"),
    "all35VectorInventorySha256": sha((F / "b201-labels-review-final/inventory.json").read_bytes()),
    "initial33VectorDirectory": str(F / "b201-labels-final"),
    "initial33VectorInventorySha256": sha((F / "b201-labels-final/inventory.json").read_bytes()),
    "same2911LabelsAndIds": True,
    "readableProjection": "R IDs in new-role files are local to the lossless two-role projection. L IDs in retained vectors use the unchanged 2911-label inventory. No label prefiltering.",
})
for name, prefix in (
    ("b201-review-kanji-meaning-proof.json", "kanji-meaning"),
    ("b201-review-reverse-kanji.json", "reverse-kanji"),
    ("b201-review-word-reading-proof.json", "word-reading"),
    ("b201-review-local-proofs.json", "local-proofs"),
    ("b201-meta-delta-53b2f55f4b9cc825.json", "meta-delta"),
    ("b201-native-source-binding.json", "native-source-binding"),
    ("b201-review-kanji-caption-correction.json", "caption-correction"),
    ("b201-meaning-proof-recovery.json", "proof-recovery"),
):
    json_document(prefix, load(name))
meaning = load("b201-review-meaning-regressions.json")
json_document("word-meaning", {
    **{k: v for k, v in meaning.items() if k != "targets"},
    "targets": [
        {k: v for k, v in row.items()
         if k not in ("currentModeledTier", "newAtPrintedCutoff", "newSampledLabels", "sampledOutsidePrintedTier")}
        | {k + "Count": len(row[k]) for k in
           ("currentModeledTier", "newAtPrintedCutoff", "newSampledLabels", "sampledOutsidePrintedTier")}
        for row in meaning["targets"]
    ],
    "fullRawPath": str(F / "b201-review-meaning-regressions.json"),
    "fullRawSha256": sha((F / "b201-review-meaning-regressions.json").read_bytes()),
    "projectionNote": "Label arrays are supplied losslessly in the bound current vector directory and new-role projection, not repeated in this mechanical summary.",
})
follow = load("b201-review-meaning-followup.json")
old_follow = load("b201-meaning-followup-labels.json")
old_rows = {r["target"]: r for r in old_follow["baselineComparisons"]}
current_rows = {r["target"]: r for r in follow["baselineComparisons"]}
assert len(old_rows) == 25 and len(current_rows) == 27
baseline_delta = {name: row for name, row in current_rows.items() if old_rows.get(name) != row}
json_document("followup", {
    **{k: v for k, v in follow.items() if k not in ("allBaselineWordHeadersUnchanged", "baselineComparisons")},
    "unchangedBaselineHeaderCount": len(follow["allBaselineWordHeadersUnchanged"]),
    "unchangedInitialBaselineRows": sorted(name for name, row in old_rows.items() if row == current_rows[name]),
    "newOrChangedBaselineRows": baseline_delta,
    "fullRawPath": str(F / "b201-review-meaning-followup.json"),
    "fullRawSha256": sha((F / "b201-review-meaning-followup.json").read_bytes()),
})
json_document("unguarded-meaning", load("b201-review-unguarded-meaning.json"))

for phase, folder, failures in (("red", "review-red", 44), ("green", "review-final", 0)):
    location = F / "b201-native-guards" / folder
    raw = (location / "report.json").read_bytes()
    report = json.loads(raw)
    word_hashes, effective_hashes = report.pop("allWordHashes"), report.pop("effectiveWordHashes")
    assert len(word_hashes) == len(effective_hashes) == 5786
    stdout = (location / "stdout.tsv").read_bytes()
    assert sha(stdout) == report["stdoutSha256"]
    last = stdout.decode("utf-8").splitlines()[-1]
    assert last == f"result\t5786\t43\t34\t2752\t1088\t{failures}"
    if phase == "green":
        assert word_hashes == effective_hashes
        assert word_hashes == {p: d for p, d in manifest["files"].items()
                              if p.startswith("words/") and p.endswith(".md")}
        assert report["manifestSha256"] == sha(blob("manifest.json"))
    report.update(rawReportSha256=sha(raw), rawReportPath=str(location / "report.json"),
                  wordHashCount=len(word_hashes), effectiveWordHashCount=len(effective_hashes),
                  lastStdoutLine=last)
    json_document("native-" + phase, report)
    document("native-" + phase + "-stdout", stdout.decode("utf-8"))
    document("native-" + phase + "-stderr", (location / "stderr.txt").read_text("utf-8"))
put("native-pairs.tsv", (F / "b201-native-guards/review-final/pairs.tsv").read_bytes())
json_document("manifest", load(f"b201-manifest-{FINAL[:12]}.json"))
put("package-check.txt", (F / f"b201-package-check-{FINAL[:12]}.txt").read_bytes())
for name in ("audit", "quiz_safety", "reading_exposure", "reading_options", "lint",
             "meta_scan", "budget", "grammar"):
    document("gate-" + name, (F / "b201-gates-review-final" / (name + ".txt")).read_text("utf-8"))
document("unittest", (F / "b201-review-53b2-unittest.txt").read_text("utf-8-sig"))
put("focused-regression.txt", (F / "b201-review-53b2-regression.txt").read_bytes())
put("validate.txt", (F / "b201-pre-confirm-validate.txt").read_bytes())
json_document("readability", load("b201-review-readable-rounds.json"))
json_document("render-binding", {
    "snapshot": FINAL, "contentVersion": manifest["contentVersion"],
    "captureDirectory": str(F / "b201-render-review-final"),
    "scrollDirectory": str(F / "b201-scroll-review-final"),
    "dossierDirectory": str(F / "b201-render-dossier-review-final"),
    "captures": load("b201-render-review-final/results.json"),
    "scroll": load("b201-scroll-review-final/results.json"),
    "dossier": load("b201-render-dossier-review-final/inventory.json"),
    "scope": "Five changed bodies: ten full-depth desktop/mobile captures and five freshly wheel-tested right edges, available as five unscaled pairs and two edge sheets. Eighteen article bodies are unchanged.",
})
put("evidence-summary.txt", """B201 corrected candidate: supplied evidence, not reviewer conclusions.
Content version 53b2f55f4b9cc825. Five new kanji, eight new words and ten retained articles remain the batch scope; no new membership. Against the initial review, eight raw articles changed, five bodies changed and eighteen bodies are unchanged.
Current checks: validator zero; full suite 492/OK; focused guard suite 4/OK. Raw legacy lint remains 13 errors/33 warnings, not a pass. Existing baseline/obsolete-schema/verified-alias reconciliation remains explicit. Reading exposure retains seven latent cases, with zero supported-production, Starter-padded and one-holder hits.
Current word proof: 43 pairs, 86 directional checks, 17200 full before/after draws and 17200 partial before/after draws. Third-target proof: 43 cases/8600 before/after draws. Exact-base proof: 27 targets/5400 draws and all 5778 baseline word headers unchanged. The unguarded new word 麻酔 has its separate 100-draw record.
Extracted JVM review RED: original word-guard input against 43 expected pairs, 12 failed partial rows/192 unsafe partial draws plus 32 full failures, total 44 summary failures. Final 53b2 GREEN: 2752 partial and 1088 full draws, zero failures, 43 cases/34 targets. Earlier 27-case RED306, 40-case preceding-curation RED56 and 40-case GREEN0 remain distinct historical runs; the intermediate 43-case GREEN had another manifest version. Native stand-ins and absence of native third-target/device evidence remain disclosed.
Current kanji proof: 20 pairs, 60 partial cases/12000 before-after draws; 22 full targets/2200 draws. Reverse: ten fallback prompts, sixteen reading checks, no new collisions. Word reading: eight targets/800 draws, zero problems and zero reverse checks.
Label inventory: all 2911 labels and L identifiers are unchanged. Of the original 33 vectors, only 沸騰 changes (fermentation removed, putting into practice newly sampled). The two new target roles are 悪霊 and 発酵. All 1854 distinct new-role labels are supplied unfiltered once with lossless vectors. Exact-base comparisons are separate from counterfactual cutoff deltas; newly sampled older labels do not establish newly possible distractors.
Exact local committed archive: 11243 runtime hashes, 18 added, ten modified, no removed/missing/mismatched paths. Four indexed ZIPs/11244 entries including manifest. These are local committed checks, not public CI or downloaded delivery.
The initial meaning-proof convenience JSON was accidentally overwritten by a nested filename generator, then reconstructed to its original frozen SHA256 from lossless projections. Initial packets/reports were untouched; byte identity does not mean continuous preservation. A separate inherited ten-kanji caption was corrected to five and the model rerun: every other decoded field is identical. Both correction records are preserved.
No native-speaker, installed Android, Room/Compose, phone/font/touch/accessibility, or arbitrary-pool certification.
""")
put("overview.txt", f"""B201 bounded same-reviewer confirmation.
Initial snapshot: {INITIAL}
Corrected snapshot: {FINAL}
Accepted base: {BASE}
Content version: {manifest["contentVersion"]}
Local, signed and unpublished; no uncommitted changes included.

Read your own original report, learner.diff, all eight complete changed articles and the source/proof material relevant to your assigned facet. Preserve initial limits and check the actual edits for regressions. No verdict is prescribed, and no new whole-corpus assignment is implied.
Correctness: both original findings, the two financial あがる spellings with sense-local allocation, exact dictionary predicate evidence, and source-sensitive revised explanations. Fourteen complete applicable families and seven complete counterpart articles are supplied.
Consistency: all four original findings, the three new word and three new kanji direct edges, 魂's replaced curated choices, the current 43/20-pair proof scopes, actual-base effects and unchanged-versus-changed label vectors. The final set still has 35 net paths and 76 families, not a newly published batch. Report semantic questions separately from mechanical checks.
Comprehensibility: all four original findings, the other changed explanations and all five revised paired images plus both edge sheets. Explain the two attested あがる spellings without adopting an unsupported ban on 騰る. Headers changed in three word files but their rendered bodies did not.

Use the normal in-place permission flow and stop on denial. Read-only: no file writes, code changes, commits, publication, issues or reviewer delegation. Read only your own original report, not peer reports. Confirmations are serial, including tool calls: exactly one tool invocation per response, no parallel wrapper, Promise.all, background commands or child agents.
Report your actual model, revised snapshot, assigned facet and scoped coverage separately, exact read/image scope, and explicit dispositions (resolved, partially resolved, unresolved, withdrawn, optional) of your own original findings. State unverified consequential claims rather than calling them clean.
The complete initial common and mechanical packets remain available in place. Supplied counts/hashes establish provenance, not comprehension. Do not equate exact-byte preservation or tests with linguistic acceptance.
""")
inventory = {}
for path in sorted(packet.iterdir()):
    data = path.read_bytes()
    inventory[path.name] = {"sha256": sha(data), "bytes": len(data),
                            "lines": len(data.decode("utf-8-sig").splitlines())}
(packet / "inventory.json").write_text(json.dumps(inventory, ensure_ascii=False, indent=2) + "\n",
                                      "utf-8", newline="\n")
print(json.dumps({"snapshot": FINAL, "packet": str(packet), "payloads": len(inventory),
                  "changedArticles": len(changed), "fullFamilies": len(ids),
                  "newRoleLabels": 1854, "baselineRowsReused": len(old_rows) - len(set(old_rows) & set(baseline_delta)),
                  "newOrChangedBaselineRows": sorted(baseline_delta)}, ensure_ascii=False))
