"""Preserve original B179 reviews and bind same-reviewer confirmations."""
import hashlib
import json
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import yaml
from b179_panel import PROFILES, chunks
from b179_gate_equality import compare_initial

root = Path.cwd()
files = Path(__file__).parent
state = json.loads((files / "b179-panel-state.json").read_bytes())
packet_dir = Path(state["packet"])
runs = files / "b179-review-runs"
closure = root / "docs/n1-reviews/batch-179-closure"
changed = {"kanji/添.md", "kanji/漂.md", "kanji/漆.md", "words/生涯.md",
           "words/交渉.md", "words/淑女.md", "words/漂流.md"}


def git(*args):
    return subprocess.check_output(["git", "-c", "core.quotepath=false", *args])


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


def evidence():
    last = ""
    for name, (model, _) in PROFILES.items():
        trace = json.loads((runs / f"{name}-initial-trace.json").read_bytes())
        assert trace["dispatchModels"] == trace["responseModels"] == [model]
        assert len(trace["completeSharedArticlesVerified"]) == 26
        assert trace["maxConcurrentToolCalls"] == trace["maxToolRequestsPerResponse"] == 1
        assert last < trace["firstCall"] <= trace["lastEvent"]
        last = trace["lastEvent"]
        for suffix in (".md", "-trace.json", "-receipt.json"):
            preserve(runs / f"{name}-initial{suffix}", closure / "reports" / f"{name}-initial{suffix}")
    assert len(json.loads((files / "b179-review-source-checks.json").read_bytes())["records"]) == 5
    preserve(files / "b179-review-source-checks.json", closure / "author/supplemental-evidence.json")
    for phase in ("review-fixes", "reconciled"):
        for path in (files / ("b179-gates-" + phase)).iterdir():
            preserve(path, closure / "author" / phase / path.name)
    for name in ("b179-tests-review-fixes.txt", "b179_review_meaning.py",
                 "b179-review-meaning-regressions.json", "b179_gate_equality.py",
                 "b179_sync_review.py", "b179-local-proofs.json"):
        preserve(files / name, closure / "author/reconciled" / name)
    print("Preserved three original reports, serial traces, five author source rechecks and corrected gates.")


def packet():
    head = git("rev-parse", "HEAD").decode().strip()
    assert not git("status", "--porcelain").strip()
    actual = set(git("diff", "--name-only", state["snapshot"], head,
                     "--", "kanji", "words").decode().splitlines())
    assert actual == changed, (actual, changed)
    additions = {"words/生涯.md": ["人命"], "words/交渉.md": ["関連", "議論"]}
    metadata_changes = {}
    for name in sorted(changed):
        before = yaml.safe_load(git("show", state["snapshot"] + ":" + name).decode().split("---", 2)[1])
        after = yaml.safe_load(git("show", head + ":" + name).decode().split("---", 2)[1])
        metadata_changes[name] = {key: {"before": before.get(key), "after": after.get(key)}
                                  for key in before.keys() | after.keys() if before.get(key) != after.get(key)}
        if name in additions:
            assert after["quiz_exclusions"] == before["quiz_exclusions"] + additions[name]
            after["quiz_exclusions"] = before["quiz_exclusions"]
        if name == "words/生涯.md":
            assert before["title"] == "life; lifetime" and after["title"] == "a person's whole lifetime"
            after["title"] = before["title"]
        assert before == after, name
    assert not list(runs.glob("*-followup.jsonl"))
    put(runs / "followup-snapshot", head + "\n")
    chunks(packet_dir, "confirm-articles", [
        "FILE " + name + "\n" + git("show", head + ":" + name).decode("utf-8")
        for name in sorted(changed)])
    chunks(packet_dir, "confirm-diff", git(
        "diff", "--unified=3", state["snapshot"], head, "--", "kanji", "words"
    ).decode("utf-8").splitlines())
    chunks(packet_dir, "confirm-comparison", [
        "FILE " + name + "\n" + git("show", head + ":" + name).decode("utf-8")
        for name in ("words/人命.md", "words/関連.md", "words/議論.md",
                     "words/渦中.md", "words/寄り添う.md", "words/添える.md",
                     "words/沿う.md", "words/漆.md", "words/添付.md")])
    entries = ET.fromstring(git("show", head + ":docs/n1-sources/batch-179-jmdict.xml"))
    ids = {"1216060", "1226160", "1369400", "1378840", "1272110", "1337350",
           "1440810", "1176700", "1219640", "1172350", "1489300", "1617220",
           "1319210", "1320520", "1489280", "1440880", "1596490"}
    assert len(entries) == 145
    selected = [entry for entry in entries if entry.findtext("ent_seq") in ids]
    assert len(selected) == len(ids)
    chunks(packet_dir, "confirm-families", [ET.tostring(entry, encoding="unicode") for entry in selected])
    manifest = json.loads((files / f"b179-manifest-{head[:12]}.json").read_bytes())
    assert manifest["snapshot"] == head and not manifest["missingOrMismatchedRuntimePaths"]
    chunks(packet_dir, "confirm-manifest", [
        json.dumps({key: value}, ensure_ascii=False, indent=1)
        for key, value in manifest.items() if key != "changes"]
        + [json.dumps(row, ensure_ascii=False, indent=1) for row in manifest["changes"]])
    for source, target in (
        (closure / "author/supplemental-evidence.json", "confirm-source-evidence.json"),
        (files / "b179-local-proofs.json", "confirm-local-proofs.json"),
        (files / "b179-gates-reconciled/audit.txt", "confirm-batch-audit.json"),
    ):
        assert source.stat().st_size < 20000, source
        preserve(source, packet_dir / target)
    for file_name, prefix in (
        ("b179-review-meaning-regressions.json", "confirm-meaning-regressions"),
        ("b179-word-reading-proof.json", "confirm-word-reading"),
    ):
        data = json.loads((files / file_name).read_bytes())
        records = []
        for key, value in data.items():
            if isinstance(value, list):
                for row in value:
                    if isinstance(row, dict) and "currentModeledTier" in row:
                        records.append(json.dumps({key: {k: v for k, v in row.items()
                                                        if k != "currentModeledTier"}},
                                                  ensure_ascii=False, indent=1))
                        tier = row["currentModeledTier"]
                        for offset in range(0, len(tier), 50):
                            records.append(json.dumps({
                                "target": row["target"], "forbidden": row["forbidden"],
                                "currentModeledTierOffset": offset, "totalTierLabels": len(tier),
                                "currentModeledTier": tier[offset:offset + 50],
                            }, ensure_ascii=False, indent=1))
                    else:
                        records.append(json.dumps({key: row}, ensure_ascii=False, indent=1))
            else:
                records.append(json.dumps({key: value}, ensure_ascii=False, indent=1))
        chunks(packet_dir, prefix, records)
    ledger = json.loads(git("show", head + ":docs/n1-sources/batch-179-progress.json"))
    all_pairs = json.loads((files / "b179-meaning-regressions.json").read_bytes())
    assert len(all_pairs["pairs"]) == 46 and len(all_pairs["partialPoolChecks"]) == 92
    assert all(row["symmetricExclusionConfirmed"] for row in all_pairs["targets"])
    assert all(not row["afterDrawable"] and row["excludedChoiceNotRestoredToFillSlots"]
               for row in all_pairs["partialPoolChecks"])
    put(packet_dir / "confirm-all-meaning-summary.json", json.dumps({
        "pairs": all_pairs["pairs"], "fullPoolDraws": all_pairs["sampledBeforeAndAfterDraws"],
        "partialPoolDraws": 9200, "directionalPartialChecks": 92,
        "completeProofSha256": hashlib.sha256((files / "b179-meaning-regressions.json").read_bytes()).hexdigest(),
        "comparison": all_pairs["initialSnapshot"],
        "limits": all_pairs["limits"]
    }, ensure_ascii=False, indent=2) + "\n")
    label_rows = {}
    for row in all_pairs["targets"]:
        for key in ("newAtPrintedCutoff", "newSampledLabels", "sampledOutsidePrintedTier"):
            for label in row[key]:
                identity = (row["target"], label["word"])
                item = label_rows.setdefault(identity, {"target": row["target"], **label, "observedIn": []})
                if key not in item["observedIn"]:
                    item["observedIn"].append(key)
    chunks(packet_dir, "confirm-fallback-labels",
           [json.dumps(row, ensure_ascii=False) for row in label_rows.values()])
    put(packet_dir / "confirm-diagnostic-delta.json", json.dumps({
        "initialSnapshot": state["snapshot"], "reviewedSnapshot": head,
        "metadataChanges": metadata_changes, "outputs": compare_initial(),
        "limits": "37 inherited lint errors and 54 surviving warnings remain; conservative 漆/しち inventory remains distinct from exact bounded nondrawability. No native or arbitrary-pool acceptance."
    }, ensure_ascii=False, indent=2) + "\n")
    chunks(packet_dir, "confirm-ledger", [
        json.dumps({key: ledger[key]}, ensure_ascii=False, indent=1)
        for key in ("reviewCorrections", "readingDispositions", "wordQuizAudit", "sources")])
    common = (
        f"Bounded confirmation of B179 revision {head}, against {state['snapshot']}. "
        f"The exact packet directory is {packet_dir}. Use that directory for every path. "
        "Your own original report is retained in this session; no other reports are supplied. "
        "Read ALL confirm-articles-*.txt (seven changed articles), confirm-diff-*.txt and "
        "confirm-source-evidence.json completely. Check revised passages for regressions in your facet. "
        "Reconcile every own finding, optional suggestion and consequential limit as resolved, partially resolved, "
        "unresolved, withdrawn or optional. Keep correctness, scoped coverage and comprehensibility verdicts separate; "
        "mark unassigned facets not reviewed. Keep supplied author source rechecks distinct from your fresh access. "
        "Use exactly ONE tool call per response; wait for its result before any other call. "
        "No edits, commands or delegation."
    )
    specific = {
        "claude": (
            "Reconcile both findings and all optional/source-access points. Read relevant confirm-comparison and "
            "confirm-families files. The actual Daijisen 沿う heading sense 2 permits 添う for following a plan or standard; "
            "the revised card retains that qualified claim. Author rechecks include the exact emotional 寄り添う and literal "
            "渦中 senses; their source-attributed text is unchanged. Determine whether supplied short cited evidence resolves "
            "the earlier access-limited hypotheses without claiming fresh independent fetches. 漂流 now has a waterborne "
            "citation; the supplied complete 漂泊 family reads ひょうはく, versus 漂流 ひょうりゅう. "
            "Check the seven changed articles, including three new word comparisons and the numeral/slang notes. "
            "Extra career senses, homophones, readings and spelling comparisons are not automatically required."
        ),
        "gpt": (
            "Read EVERY confirm-* file completely. Reconcile all three findings and the optional 添付 suggestion. "
            "Check the three direct exclusions symmetrically against ACTUAL INITIAL metadata including 生涯's old title: "
            "1200 full-pool and 600 partial-pool draws. This separate evidence must not be confused with the all-46-pair "
            "counterfactual (18400 full/9200 partial draws). Review full 人命/関連/議論 comparison articles, all changed "
            "fallback labels, 145 families, exact metadata delta, 27 support pairs, 22 reading rows and manifest. "
            "The original meaning/reading builders remain available. Exclusions do not protect reading choices. "
            "Preserve the conservative 漆 flag, exact-string reading boundary and old 37/54 diagnostics honestly."
        ),
        "grok": (
            "Reconcile both minor findings and all optional points. Read relevant confirm-comparison and confirm-families "
            "files. The 漆 note ties しち and なな to legal seven, not lacquer うるし, without claiming every シチ occurrence "
            "is a numeral. 淑女 now explicitly identifies the Internet-slang sense in the same family. Bare さらす and "
            "misleading shared-English-add wording were removed. Other source-process wording and optional extra examples/"
            "senses are retained rather than expanded without need. Check the three new comparisons and narrowed 生涯 title "
            "for comprehensibility. Five author rechecks address precise source questions; they are not your fresh access "
            "and do not imply phone, Android or native-speaker acceptance."
        ),
    }
    for name in PROFILES:
        put(packet_dir / f"{name}-followup-task.txt", common + "\n\n" + specific[name] + "\n")
    inventory = {path.name: {"bytes": path.stat().st_size,
                            "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}
                 for path in sorted(packet_dir.glob("confirm-*"))}
    assert all(row["bytes"] < 20000 for row in inventory.values())
    put(packet_dir / "confirmation-inventory.json",
        json.dumps({"snapshot": head, "files": inventory}, indent=1) + "\n")
    print(json.dumps({"snapshot": head, "changedArticles": len(changed),
                      "confirmationFiles": len(inventory)}))


if __name__ == "__main__":
    {"evidence": evidence, "packet": packet}[sys.argv[1]]()
