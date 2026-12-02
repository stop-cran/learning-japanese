"""Bind a bounded same-reviewer confirmation to the committed B182 corrections."""
import hashlib
import json
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path

import yaml
from b182_panel import PROFILES, chunks

root = Path.cwd()
files = Path(__file__).parent
state = json.loads((files / "b182-panel-state.json").read_bytes())
packet = Path(state["packet"])
runs = files / "b182-review-runs"
initial = state["snapshot"]
proof_commit = "fbbf6bcabad7c05ac8839a430fa2cf00ac64a7a6"


def git(*args):
    return subprocess.check_output(
        ["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false", *args])


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def put(name, data):
    path = packet / name
    assert not path.exists(), path
    text = data if isinstance(data, str) else json.dumps(data, ensure_ascii=False, indent=1) + "\n"
    assert len(text.encode("utf-8")) < 20000, name
    path.write_text(text, "utf-8", newline="\n")


head = git("rev-parse", "HEAD").decode().strip()
assert head == "0d501964d07c83131ef8faca40cfb09547f3d8b3"
assert not git("status", "--porcelain").strip()
assert not list(packet.glob("confirm-*")) and not (runs / "followup-snapshot").exists()
last = ""
for name, (model, _) in PROFILES.items():
    trace = json.loads((runs / f"{name}-initial-trace.json").read_bytes())
    assert trace["dispatchModels"] == trace["responseModels"] == [model]
    assert len(trace["completeSharedArticlesVerified"]) == 25
    assert trace["maxConcurrentToolCalls"] == trace["maxToolRequestsPerResponse"] == 1
    assert last < trace["firstCall"] <= trace["lastEvent"]
    last = trace["lastEvent"]
articles = git("diff", "--name-only", initial, head, "--", "kanji", "words").decode().splitlines()
assert len(articles) == 16
metadata_changes = {}
for name in articles:
    old = yaml.safe_load(git("show", initial + ":" + name).decode().split("---", 2)[1])
    new = yaml.safe_load(git("show", head + ":" + name).decode().split("---", 2)[1])
    metadata_changes[name] = {k: {"before": old.get(k), "after": new.get(k)}
                              for k in old.keys() | new.keys() if old.get(k) != new.get(k)}
assert {k for k, v in metadata_changes.items() if v} == {
    "words/瑠璃.md", "words/疫病.md", "words/音痴.md"}
chunks(packet, "confirm-articles", [
    "FILE " + name + "\n" + git("show", head + ":" + name).decode("utf-8") for name in articles])
chunks(packet, "confirm-diff", git(
    "diff", "--unified=3", initial, head, "--", "kanji", "words").decode().splitlines())
comparisons = ("紺", "稚拙", "症状", "天然", "こぼす", "病気")
chunks(packet, "confirm-comparison", [
    "FILE words/" + name + ".md\n" + git("show", head + ":words/" + name + ".md").decode()
    for name in comparisons])
entries = ET.fromstring(git("show", head + ":docs/n1-sources/batch-182-jmdict.xml"))
ids = {
    "1402300", "1533090", "1543690", "1555900", "1290590", "1290600", "2119130",
    "1576550", "1439670", "1371900", "1372310", "1607660", "1517000", "1421790",
    "1320580", "1320600", "1351030", "1245170", "2795180", "1557640",
    "1396620", "1396650", "1396660", "2864699", "1404975", "1439580",
}
selected = [e for e in entries if e.findtext("ent_seq") in ids]
assert len(entries) == 160 and len(selected) == len(ids)
chunks(packet, "confirm-families", [ET.tostring(e, encoding="unicode") for e in selected])
put("confirm-source-evidence.json", json.loads(
    git("show", head + ":docs/n1-sources/batch-182-external-evidence.json")))
ledger = json.loads(git("show", head + ":docs/n1-sources/batch-182-progress.json"))
chunks(packet, "confirm-ledger", [
    json.dumps({key: value}, ensure_ascii=False, indent=1) for key, value in {
        "reviewCorrections": ledger["sources"]["reviewCorrections"],
        "readingDispositions": ledger["readingDispositions"],
        "wordQuizAudit": ledger["wordQuizAudit"],
    }.items()])
manifest = json.loads((files / f"b182-manifest-{head[:12]}.json").read_bytes())
assert manifest["snapshot"] == head and not manifest["missingOrMismatchedRuntimePaths"]
chunks(packet, "confirm-manifest", [
    json.dumps({k: v}, ensure_ascii=False, indent=1) for k, v in manifest.items() if k != "changes"]
    + [json.dumps(row, ensure_ascii=False) for row in manifest["changes"]])
put("confirm-package-check.txt", (files / f"b182-package-check-{head[:12]}.txt").read_text("utf-8"))
lint = json.loads((files / "b182-local-proofs.json").read_bytes())
assert not lint["newArticleLintErrors"] and not lint["newArticleLintWarnings"]
assert len(lint["preExistingLint"]["draft"]["errors"]) == 19
assert len(lint["preExistingLint"]["draft"]["warnings"]) == 95
put("confirm-local-proofs.json", lint)
put("confirm-batch-audit.json", (files / "b182-gates-confirmation/audit.txt").read_text("utf-8"))
linked = git("diff", "--name-only", proof_commit, head, "--", "kanji", "words").decode().splitlines()
assert set(linked) == {"kanji/然.md", "words/天然痘.md"}
for name in linked:
    assert yaml.safe_load(git("show", proof_commit + ":" + name).decode().split("---", 2)[1]) == \
        yaml.safe_load(git("show", head + ":" + name).decode().split("---", 2)[1])
gate_equal = {}
for name in ("quiz_safety", "reading_exposure", "reading_options", "lint", "word_quiz", "grammar"):
    before = files / "b182-gates-review-corrected" / (name + ".txt")
    after = files / "b182-gates-confirmation" / (name + ".txt")
    assert before.read_bytes() == after.read_bytes(), name
    gate_equal[name] = {"identical": True, "sha256": sha(after)}
put("confirm-diagnostic-delta.json", {
    "initialSnapshot": initial, "candidate": head, "metadataChanges": metadata_changes,
    "selectorProofCommit": proof_commit, "onlyLaterRuntimeEdits": linked,
    "allLaterSelectorMetadataUnchanged": True, "rerunGateEquality": gate_equal,
    "removedInheritedError": lint["removedBaselineErrors"],
    "counts": {"families": 160, "frozenRows": 21, "cardScopedOfferedReadings": 12,
               "globalNormalizedReadingStrings": 11, "reciprocalPairs": 36,
               "publishedAdditions": 838, "absentAdditions": 390},
    "limits": "Earlier word/kanji-meaning and reverse samples carry forward by exact selector equality, not fresh execution. Word-reading and the three reported meaning pairs were rerun on this committed candidate. Native/device acceptance is unperformed.",
})
reading = json.loads((files / "b182-word-reading-proof.json").read_bytes())
assert reading["candidateCommit"] == head
assert reading["candidateManifestSha256"] == manifest["manifestSha256"]
chunks(packet, "confirm-word-reading", [
    json.dumps({key: row}, ensure_ascii=False, indent=1)
    for key, value in reading.items() for row in (value if isinstance(value, list) else [value])])
put("confirm-word-reading-wrapper.txt", (files / "b182_proofs.py").read_text("utf-8"))
meaning = json.loads((files / "b182-review-meaning-corrected.json").read_bytes())
assert meaning["candidateCommit"] == head
assert meaning["candidateManifestSha256"] == manifest["manifestSha256"]
arrays = ("newAtPrintedCutoff", "newSampledLabels", "sampledOutsidePrintedTier", "currentModeledTier")
put("confirm-meaning-cases.json", {
    **{k: v for k, v in meaning.items() if k != "targets"},
    "targets": [{**{k: v for k, v in row.items() if k not in arrays},
                 "labelCounts": {k: len(row[k]) for k in arrays}} for row in meaning["targets"]],
    "fullProofSha256": sha(files / "b182-review-meaning-corrected.json"),
    "labels": "Every complete current modeled tier, newly exposed cutoff and sampled label is in confirm-labels-*; no semantic filtering. Repeated identical rows are deduplicated and retain target/observation membership.",
})
labels = {}
for row in meaning["targets"]:
    for key in arrays:
        for item in row[key]:
            value = labels.setdefault(item["word"], {"title": item["title"], "membership": {}})
            assert value["title"] == item["title"]
            value["membership"].setdefault(row["target"], []).append(key)
chunks(packet, "confirm-labels", [
    word + " — " + item["title"] + " | " +
    "; ".join(target + ":" + ",".join({"currentModeledTier": "tier", "newAtPrintedCutoff": "new-cutoff",
                                      "newSampledLabels": "new-sample", "sampledOutsidePrintedTier": "outside-tier"}[key]
                                     for key in keys)
              for target, keys in sorted(item["membership"].items()))
    for word, item in sorted(labels.items())])
all_pairs = json.loads((files / "b182-meaning-regressions.json").read_bytes())
assert len(all_pairs["pairs"]) == 24 and len(all_pairs["partialPoolChecks"]) == 48
assert all(not row["afterDrawable"] and row["excludedChoiceNotRestoredToFillSlots"]
           for row in all_pairs["partialPoolChecks"])
put("confirm-all-pair-summary.json", {
    "pairs": all_pairs["pairs"], "fullPoolDraws": 9600, "partialPoolDraws": 4800,
    "directionalPartialChecks": 48, "proofCommit": proof_commit,
    "completeProofSha256": sha(files / "b182-meaning-regressions.json"),
    "limits": "All-exclusions-removed counterfactual, distinct from the actual-initial six-direction confirmation. No selector metadata changed after its run.",
})
common = (
    f"Bounded original-reviewer confirmation of B182 {head} against {initial}. "
    f"Use the exact original approved packet directory {packet} for EVERY path. "
    "Your own initial report remains in this session; no other review is supplied. "
    "Read ALL confirm-articles-*.txt (16 complete changed articles), confirm-diff-*.txt, "
    "confirm-families-*.txt, confirm-comparison-*.txt and confirm-source-evidence.json completely. "
    "Check changed passages for regressions in your assigned facet and scoped coverage. "
    "Reconcile every own finding, optional suggestion and consequential limit as resolved, partially resolved, "
    "unresolved, withdrawn or optional. Supply separate verdicts for correctness, scoped coverage and "
    "comprehensibility; mark unassigned facets not reviewed, retaining your actual facet. "
    "Supplied author fetch observations are not your fresh access. Native/device acceptance is unperformed. "
    "Use exactly ONE tool call per response and wait for its result. No edits, commands or delegation."
)
specific = {
    "claude": (
        "装甲's unattested relative-clause illustration is replaced by the dictionary-supported suru infinitive, "
        "not declared impossible; two complete noun examples remain. 免疫's comparison ID is corrected to 1543690. "
        "The new 然 row cites and links both 天然痘 and the inspected 天然 family. Additional comparison citations "
        "and two links are present. Recheck the two shade/category comparisons and 音痴's musical label with its "
        "qualified suffix use. Source-only rows now explain recognition without audit jargon. "
        "The 瑠璃 museum example remains unchanged: the following sentence explicitly selects the stone sense; "
        "consider whether the earlier optional ambiguity warrants a defect, without inventing a replacement collocation. "
        "No extra archaic 疫病 reading or standalone 班 suffix lesson is added; retain scoped optional judgments."
    ),
    "gpt": (
        "Read EVERY confirm-* file completely. The original source packet has expanded to 160 inspected families "
        "(not a claim that you read all of them). Verify all four findings and the consequential word-reading provenance gap. "
        "Two direct guards have zero pair draws after correction in both directions and four depleted-pool fixtures; "
        "音痴/稚拙 remains reachable, so judge the NOW DIFFERENT musical versus general-skill labels, not reachability alone. "
        "All complete current modeled tiers and newly exposed/sampled labels for those six targets are supplied, "
        "deduplicated without semantic filtering; broad backoff exposes many unrelated nouns. Distinguish conservative "
        "tier membership from actual sampled reachability. Verify candidate/base separation and complete 5488-word "
        "manifest binding in the new word-reading proof and wrapper. Snapshot wording is corrected to 12 card-scoped "
        "readings / 11 global strings. The 19 remaining errors and 95 warnings are inherited; only 然/ネン was removed. "
        "Do not interpret the all-pair counterfactual as the actual-initial comparison."
    ),
    "grok": (
        "Reconcile the source-jargon finding in 疎/痴/愚 and all optional/source-access points. "
        "The source-only label is now explicitly recognition-only; word, kana, gloss and qualifications remain. "
        "瑠/疾 rows are shorter. Check the new shade/category comparisons, 音痴 suffix boundary, and 然 reading row. "
        "The complete 予防接種 family 1543690 is explicitly supplied, resolving its earlier unavailable-excerpt limit "
        "if the actual entry supports the claim. Extra 甲 readings/甲高い, 浄瑠璃 and a full 装甲する sentence "
        "were not added; assess these as bounded optional suggestions rather than a required expansion."
    ),
}
for name in PROFILES:
    put(f"{name}-followup-task.txt", common + "\n\n" + specific[name] + "\n")
(runs / "followup-snapshot").write_text(head + "\n", "ascii")
inventory = {p.name: {"bytes": p.stat().st_size, "sha256": sha(p)}
             for p in sorted(packet.glob("confirm-*"))}
assert all(v["bytes"] < 20000 for v in inventory.values())
put("confirmation-inventory.json", {"snapshot": head, "files": inventory})
print(json.dumps({"snapshot": head, "changedArticles": len(articles),
                  "confirmationFiles": len(inventory), "completeFamiliesSupplied": len(selected),
                  "distinctCompleteTierLabels": len(labels)}, ensure_ascii=False))
