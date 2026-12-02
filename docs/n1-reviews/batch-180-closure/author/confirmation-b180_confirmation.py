"""Preserve B180 originals and prepare bounded original-reviewer confirmations."""
import hashlib
import json
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import yaml
from b180_gate_equality import compare_initial
from b180_panel import PROFILES, chunks

root = Path.cwd()
files = Path(__file__).parent
state = json.loads((files / "b180-panel-state.json").read_bytes())
packet_dir = Path(state["packet"])
runs = files / "b180-review-runs"
closure = root / "docs" / "n1-reviews" / "batch-180-closure"
changed = {
    "kanji/暖.md", "kanji/濫.md", "words/伯爵.md", "words/漏らす.md",
    "words/漏る.md", "words/漸次.md", "words/潤う.md", "words/潤む.md",
    "words/濫用.md", "words/煩う.md", "words/煩雑.md",
}


def git(*args):
    return subprocess.check_output(
        ["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false", *args])


def preserve(source, destination):
    payload = source.read_bytes()
    if destination.exists():
        assert destination.read_bytes() == payload, destination
    else:
        destination.parent.mkdir(exist_ok=True, parents=True)
        destination.write_bytes(payload)


def put(path, text):
    assert not path.exists(), path
    path.parent.mkdir(exist_ok=True, parents=True)
    path.write_text(text, "utf-8", newline="\n")


def records(data):
    output = []
    for key, value in data.items():
        if isinstance(value, list):
            output.extend(json.dumps({key: row}, ensure_ascii=False, indent=1) for row in value)
        else:
            output.append(json.dumps({key: value}, ensure_ascii=False, indent=1))
    return output


def evidence():
    last = ""
    for name, (model, _) in PROFILES.items():
        trace = json.loads((runs / f"{name}-initial-trace.json").read_bytes())
        assert trace["dispatchModels"] == trace["responseModels"] == [model]
        assert len(trace["completeSharedArticlesVerified"]) == 30
        assert trace["maxConcurrentToolCalls"] == trace["maxToolRequestsPerResponse"] == 1
        assert last < trace["firstCall"] <= trace["lastEvent"]
        last = trace["lastEvent"]
        for suffix in (".md", "-trace.json", "-receipt.json"):
            preserve(runs / f"{name}-initial{suffix}", closure / "reports" / f"{name}-initial{suffix}")
    assert len(json.loads((files / "b180-review-source-checks.json").read_bytes())["records"]) == 5
    for path in (files / "b180-gates-review-fixes").iterdir():
        preserve(path, closure / "author" / "review-fixes" / path.name)
    for path in (files / "b180-initial-proofs").iterdir():
        preserve(path, closure / "author" / "initial-proofs" / path.name)
    for path in (files / "b180-bonno-inventory").iterdir():
        preserve(path, closure / "author" / "bonno-inventory" / path.name)
    names = (
        "b180-review-source-checks.json", "b180-review-spelling-inventory.json",
        "b180-review-additional-families.xml", "b180-review-quiz-families.xml",
        "b180-review-meaning-regressions.json", "b180_review_meaning.py",
        "b180-meaning-regressions.json", "b180_meaning_regressions.py",
        "b180-local-proofs.json", "b180_local_proofs.py",
        "b180-reverse-kanji.json", "b180-word-reading-proof.json",
        "b180_bonno_proof.py", "b180-bonno-proof.json",
        "b180-bonno-semantic-inspection.json", "b180-execution-notes.json",
        "b180_gate_equality.py", "b180_sync_review.py", "b180-tests-author.txt",
    )
    for name in names:
        preserve(files / name, closure / "author" / "reconciled" / name)
    compare_initial()
    print("Preserved all initial reports, verified serial traces, initial proofs and corrected evidence.")


def packet():
    head = git("rev-parse", "HEAD").decode().strip()
    assert not git("status", "--porcelain").strip()
    actual = set(git("diff", "--name-only", state["snapshot"], head,
                     "--", "kanji", "words").decode().splitlines())
    assert actual == changed, (actual, changed)
    additions = {"words/漸次.md": ["着々"], "words/煩う.md": ["憂慮"]}
    metadata_changes = {}
    for name in sorted(changed):
        before = yaml.safe_load(git("show", state["snapshot"] + ":" + name).decode().split("---", 2)[1])
        after = yaml.safe_load(git("show", head + ":" + name).decode().split("---", 2)[1])
        metadata_changes[name] = {key: {"before": before.get(key), "after": after.get(key)}
                                  for key in before.keys() | after.keys() if before.get(key) != after.get(key)}
        if name in additions:
            assert after["quiz_exclusions"] == before["quiz_exclusions"] + additions[name]
            after["quiz_exclusions"] = before["quiz_exclusions"]
        assert before == after, name
    assert not list(runs.glob("*-followup.jsonl"))
    put(runs / "followup-snapshot", head + "\n")
    chunks(packet_dir, "confirm-articles", [
        "FILE " + name + "\n" + git("show", head + ":" + name).decode("utf-8")
        for name in sorted(changed)])
    chunks(packet_dir, "confirm-diff", git(
        "diff", "--unified=3", state["snapshot"], head, "--", "kanji", "words"
    ).decode("utf-8").splitlines())
    comparisons = (
        "words/着々.md", "words/憂慮.md", "words/苦痛.md", "words/欲張り.md",
        "words/妄想.md", "words/煩悩.md", "words/漏れる.md", "words/潤す.md",
    )
    chunks(packet_dir, "confirm-comparison", [
        "FILE " + name + "\n" + git("show", head + ":" + name).decode("utf-8")
        for name in comparisons])
    entries = ET.fromstring(git("show", head + ":docs/n1-sources/batch-180-jmdict.xml"))
    ids = {
        "1244560", "1540910", "1547390", "1584730", "1597480", "1606220", "1643970",
        "1605320", "1560840", "1605330", "1341790", "1341820", "1549120",
        "1394650", "2861485", "1852700", "1481970", "1481980", "1481420",
    }
    assert len(entries) == 175
    selected = [entry for entry in entries if entry.findtext("ent_seq") in ids]
    assert len(selected) == len(ids)
    chunks(packet_dir, "confirm-families", [ET.tostring(entry, encoding="unicode") for entry in selected])
    manifest = json.loads((files / f"b180-manifest-{head[:12]}.json").read_bytes())
    assert manifest["snapshot"] == head and not manifest["missingOrMismatchedRuntimePaths"]
    chunks(packet_dir, "confirm-manifest", [
        json.dumps({key: value}, ensure_ascii=False, indent=1)
        for key, value in manifest.items() if key != "changes"]
        + [json.dumps(row, ensure_ascii=False, indent=1) for row in manifest["changes"]])
    for source_name, target in (
        ("b180-review-source-checks.json", "confirm-source-evidence.json"),
        ("b180-review-spelling-inventory.json", "confirm-spelling-census.json"),
        ("b180-gates-review-fixes/audit.txt", "confirm-batch-audit.json"),
        ("b180-bonno-proof-corrected.json", "confirm-bonno-proof.json"),
        ("b180-bonno-semantic-inspection.json", "confirm-bonno-semantic-inspection.json"),
        ("b180_bonno_proof.py", "confirm-bonno-port.py"),
        ("b180_bonno_corrected.py", "confirm-bonno-correction-binding.py"),
        ("b180-packages-review-fixes.txt", "confirm-packages.txt"),
    ):
        source = files.joinpath(*source_name.split("/"))
        assert source.stat().st_size < 20000, source
        preserve(source, packet_dir / target)
    bonno = json.loads((files / "b180-bonno-proof-corrected.json").read_bytes())
    assert bonno["snapshot"] == head and bonno["topTierLabels"] == 1597
    assert not bonno["sampledOutsideInventoriedTier"]
    bonno_inventory = files / "b180-bonno-inventory"
    preserve(bonno_inventory / "inventory.json", packet_dir / "confirm-bonno-inventory-original.json")
    inventory = json.loads((bonno_inventory / "inventory.json").read_bytes())
    for part in inventory["parts"]:
        preserve(bonno_inventory / part["name"], packet_dir / ("confirm-bonno-" + part["name"]))
    put(packet_dir / "confirm-bonno-binding.json", json.dumps({
        "initialInventorySnapshot": state["snapshot"], "correctedSnapshot": head,
        "inventorySha256": hashlib.sha256((bonno_inventory / "inventory.json").read_bytes()).hexdigest(),
        "originalInventory": "confirm-bonno-inventory-original.json",
        "parts": [{"sourceName": part["name"], "packetFile": "confirm-bonno-" + part["name"],
                   "sha256": part["sha256"]} for part in inventory["parts"]],
        "limit": "The original inventory names refer to original author files; packetFile gives each exact supplied copy. Corrected proof verifies every label, reading, score and title against the revised whole pool. The original semantic inspection is not misrepresented as a new independent review.",
    }, ensure_ascii=False, indent=2) + "\n")
    for name, prefix in (
        ("b180-local-proofs.json", "confirm-local-proofs"),
        ("b180-word-reading-proof.json", "confirm-word-reading"),
        ("b180-reverse-kanji.json", "confirm-reverse-kanji"),
    ):
        chunks(packet_dir, prefix, records(json.loads((files / name).read_bytes())))
    regression = json.loads((files / "b180-review-meaning-regressions.json").read_bytes())
    regression_records = records({key: value for key, value in regression.items() if key != "targets"})
    for row in regression["targets"]:
        regression_records.append(json.dumps({key: value for key, value in row.items()
                                              if key != "currentModeledTier"}, ensure_ascii=False, indent=1))
        tier = row["currentModeledTier"]
        for offset in range(0, len(tier), 50):
            regression_records.append(json.dumps({
                "target": row["target"], "forbidden": row["forbidden"],
                "currentModeledTierOffset": offset, "totalTierLabels": len(tier),
                "currentModeledTier": tier[offset:offset + 50],
            }, ensure_ascii=False, indent=1))
    chunks(packet_dir, "confirm-review-meaning", regression_records)
    all_pairs = json.loads((files / "b180-meaning-regressions.json").read_bytes())
    assert len(all_pairs["pairs"]) == 52 and len(all_pairs["partialPoolChecks"]) == 104
    assert all(row["symmetricExclusionConfirmed"] for row in all_pairs["targets"])
    assert all(not row["afterDrawable"] and row["excludedChoiceNotRestoredToFillSlots"]
               for row in all_pairs["partialPoolChecks"])
    put(packet_dir / "confirm-all-meaning-summary.json", json.dumps({
        "pairs": all_pairs["pairs"], "fullPoolDraws": all_pairs["sampledBeforeAndAfterDraws"],
        "partialPoolDraws": 10400, "directionalPartialChecks": 104,
        "completeProofSha256": hashlib.sha256((files / "b180-meaning-regressions.json").read_bytes()).hexdigest(),
        "comparison": all_pairs["initialSnapshot"], "limits": all_pairs["limits"],
    }, ensure_ascii=False, indent=2) + "\n")
    label_rows = {}
    for row in all_pairs["targets"]:
        for key in ("newAtPrintedCutoff", "newSampledLabels", "sampledOutsidePrintedTier"):
            for label in row[key]:
                item = label_rows.setdefault((row["target"], label["word"]),
                                             {"target": row["target"], **label, "observedIn": []})
                if key not in item["observedIn"]:
                    item["observedIn"].append(key)
    chunks(packet_dir, "confirm-fallback-labels",
           [json.dumps(row, ensure_ascii=False) for row in label_rows.values()])
    put(packet_dir / "confirm-diagnostic-delta.json", json.dumps({
        "initialSnapshot": state["snapshot"], "reviewedSnapshot": head,
        "metadataChanges": metadata_changes, "outputs": compare_initial(),
        "limits": "Eleven inherited lint errors/45 warnings and the conservative 漸/ざん inventory remain. Exact bounded N1/All, Starter and one-holder exposure is unchanged with no hits; no native or arbitrary-pool acceptance.",
    }, ensure_ascii=False, indent=2) + "\n")
    ledger = json.loads(git("show", head + ":docs/n1-sources/batch-180-progress.json"))
    chunks(packet_dir, "confirm-ledger", [
        json.dumps({key: ledger[key]}, ensure_ascii=False, indent=1)
        for key in ("reviewCorrections", "readingDispositions", "wordQuizAudit", "sources")])
    common = (
        f"Bounded confirmation of B180 revision {head}, against {state['snapshot']}. "
        f"The exact packet directory is {packet_dir}. Your original report remains in this resumed session. "
        "No other reviewer report is supplied. Read every confirm-articles-*.txt (eleven complete revised articles), "
        "confirm-diff-*.txt and confirm-source-evidence.json. Check changed passages and their effects in your original facet. "
        "Reconcile every own finding, optional suggestion and consequential limit as resolved, partially resolved, "
        "unresolved, withdrawn or optional, using the exact evidence rather than the author's desired disposition. "
        "Keep correctness, scoped coverage and comprehensibility verdicts separate; unassigned facets are not reviewed. "
        "Distinguish supplied author rechecks from your own fresh access. ONE tool call per response, no parallel calls, "
        "edits, commands, delegation or unrelated directories. Do not repeat a denied path; use its exact absolute path "
        "from the inventory below. All confirm-* files are bounded below 20000 bytes."
    )
    specific = {
        "claude": (
            "Read the relevant confirm-comparison and confirm-families files, the complete spelling census, "
            "and all eleven revised articles. Reconcile F1-F5 and optional/limit items. The standalone 煩う "
            "quotation is labeled literary recognition, and 言い煩う is a short Daijisen-attested stem-attachment example; "
            "思い煩う has its exact JMdict citation. Source recognition does not establish that the worry sense mostly "
            "occurs in one compound or that the original polite sentence was wrong. The 乱用 recommendation is based "
            "on spelling-local tags, not measured frequency or a hard legal/nonlegal split. 漏る's roof/rain learning "
            "focus is not a rain-only lexical restriction; the bucket example has been replaced. 漏らす sense 4 is "
            "now in footer and mapping. Check the actual mist/lights 潤む collocation and both new comparisons too. "
            "The exact full-pin 濫 census covers 29 spellings: only 氾濫 has qualifying own-spelling tags; complete "
            "濫伐/濫造 families are supplied without transferring sibling or reading tags."
        ),
        "gpt": (
            "Read EVERY confirm-* file completely. Reconcile all four findings and the unresolved 煩悩 inventory-access "
            "limit. The two additions are 漸次/着々 (your finding) and 煩う/憂慮 (author-follow-up hypothesis, now tested). "
            "The ACTUAL-INITIAL comparison has 800 full and 400 partial draws: 漸次/着々 was full-pool reachable both ways; "
            "煩う/憂慮 was not full-pool reachable but was in both four-word partial pools. No new cutoff labels appeared. "
            "Keep that separate from the all-52-pair counterfactual, with 20800 full/10400 partial draws. "
            "The complete 1597-label 煩悩 inventory, four nearby comparisons, full families and exact corrected-state "
            "finite bound are supplied. Inspect the reasoning and labels yourself: no curated/higher-scoring choices; "
            "at most 13 labels blocked by one choice, at least 1571 left after two; 1000 draws stayed in the tier. "
            "A category member is not automatically an equivalent label, but do not assume the author's no-defect conclusion. "
            "This bound is only the exact full All-word pool/default four-option selector, not arbitrary subsets or native execution. "
            "Check 175 complete families, 31 reciprocal pairs, 33 reading rows/17 prompts, unchanged readings and identities, "
            "the updated 漏らす mapping and 暖 note, and the exact manifest. Preserve inherited diagnostics and access failures."
        ),
        "grok": (
            "Read the relevant confirm-comparison and confirm-families files and all eleven revised articles. "
            "Reconcile your three findings, the consequential 煩う limit and all optional points. 潤う's English now keeps "
            "土 as the subject; 繁雑 has a reading; 潤む bounds the tearful sentences and supplies an actual cited mist/lights "
            "collocation. 煩う contrasts a cited 思い煩う compound, an explicitly literary standalone recognition quotation "
            "and a short dictionary-attested 言い煩う attachment example; the former invented polite sentence is removed. "
            "Check the new comparisons and bounded spelling/leakage guidance for regressions. 伯爵's reading space and "
            "the unmotivated 煩雑 dirt warning were removed; other optional expansions are not presumed mandatory. "
            "Author source observations are not your fresh dictionary access or device/native-speaker acceptance."
        ),
    }
    inventory = {path.name: {"bytes": path.stat().st_size,
                            "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}
                 for path in sorted(packet_dir.glob("confirm-*"))}
    assert all(row["bytes"] < 20000 for row in inventory.values())
    put(packet_dir / "confirmation-inventory.json",
        json.dumps({"snapshot": head, "files": inventory}, indent=1) + "\n")
    for name in PROFILES:
        paths = sorted(inventory)
        if name != "gpt":
            paths = [path for path in paths if path.startswith((
                "confirm-articles-", "confirm-diff-", "confirm-comparison-", "confirm-families-",
                "confirm-source-evidence", "confirm-spelling-census"))]
        absolute = "\n".join(str(packet_dir / path) for path in paths)
        put(packet_dir / f"{name}-followup-task.txt",
            common + "\n\n" + specific[name] + "\n\nExact absolute evidence paths:\n" + absolute + "\n")
    print(json.dumps({"snapshot": head, "changedArticles": len(changed),
                      "confirmationFiles": len(inventory), "largestBytes": max(row["bytes"] for row in inventory.values())}))


if __name__ == "__main__":
    {"evidence": evidence, "packet": packet}[sys.argv[1]]()
