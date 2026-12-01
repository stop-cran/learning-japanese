"""Preserve original reviews and bind serial same-reviewer confirmations."""
import hashlib
import json
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import yaml
from b178_panel import PROFILES, chunks
from b178_gate_equality import compare_initial

root = Path.cwd()
files = Path(__file__).parent
state = json.loads((files / "b178-panel-state.json").read_bytes())
packet_dir = Path(state["packet"])
runs = files / "b178-review-runs"
closure = root / "docs/n1-reviews/batch-178-closure"
changed = {"kanji/浜.md", "kanji/浪.md", "words/浜.md", "words/浦.md",
           "words/浄化.md", "words/浸す.md", "words/浸る.md"}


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
        assert len(trace["completeSharedArticlesVerified"]) == 21
        assert trace["maxConcurrentToolCalls"] == trace["maxToolRequestsPerResponse"] == 1
        assert last < trace["firstCall"] <= trace["lastEvent"]
        last = trace["lastEvent"]
        for suffix in (".md", "-trace.json", "-receipt.json"):
            preserve(runs / f"{name}-initial{suffix}", closure / "reports" / f"{name}-initial{suffix}")
    for phase in ("initial", "corrected", "word-corrected"):
        for path in (files / ("b178-gates-" + phase)).iterdir():
            preserve(path, closure / "author" / ("initial-gates-" + phase) / path.name)
    for name in ("b178-local-proofs.json", "b178-word-reading-proof.json",
                 "b178-meaning-regressions.json", "b178-reverse-kanji.json",
                 "b178-tests-initial.txt", "b178-packages-initial.txt",
                 "b178_content.py", "b178_render.py", "b178_panel.py", "b178_trace.py",
                 "b178_gates.py", "b178_local_proofs.py", "b178_word_reading_proof.py",
                 "b178_meaning_regressions.py", "b178_reverse_kanji.py"):
        preserve(files / name, closure / "author/initial" / name)
    preserve(files / "b178-review-source-checks.json", closure / "author/supplemental-evidence.json")
    print("Preserved all three original reports, serial traces, author gates and initial proofs.")


def packet():
    head = git("rev-parse", "HEAD").decode().strip()
    assert not git("status", "--porcelain").strip()
    actual = set(git("diff", "--name-only", state["snapshot"], head,
                     "--", "kanji", "words").decode().splitlines())
    assert actual == changed, (actual, changed)
    additions = {"words/浸る.md": "凝る", "words/浸す.md": "沈める"}
    for name in changed:
        before = yaml.safe_load(git("show", state["snapshot"] + ":" + name).decode().split("---", 2)[1])
        after = yaml.safe_load(git("show", head + ":" + name).decode().split("---", 2)[1])
        if name in additions:
            assert after["quiz_exclusions"] == before["quiz_exclusions"] + [additions[name]]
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
    chunks(packet_dir, "confirm-comparison", [
        "FILE " + name + "\n" + git("show", head + ":" + name).decode("utf-8")
        for name in ("words/凝る.md", "words/沈める.md", "kanji/洞.md",
                     "kanji/浦.md", "kanji/洪.md", "words/洪水.md")])
    entries = ET.fromstring(git("show", head + ":docs/n1-sources/batch-178-jmdict.xml"))
    ids = {"1239060", "1239070", "1431680", "1594250", "1471100", "1516900",
           "1560780", "1356630", "1490710", "1172540", "1279930", "1453850",
           "2036320", "1362560", "1362570", "1433670", "1433680"}
    assert len(entries) == 137
    chunks(packet_dir, "confirm-families", [
        ET.tostring(entry, encoding="unicode") for entry in entries if entry.findtext("ent_seq") in ids])
    manifest = json.loads((files / f"b178-manifest-{head[:12]}.json").read_bytes())
    assert manifest["snapshot"] == head and not manifest["missingOrMismatchedRuntimePaths"]
    chunks(packet_dir, "confirm-manifest", [
        json.dumps({key: value}, ensure_ascii=False, indent=1)
        for key, value in manifest.items() if key != "changes"]
        + [json.dumps(row, ensure_ascii=False, indent=1) for row in manifest["changes"]])
    for source, target in (
        (closure / "author/supplemental-evidence.json", "confirm-source-evidence.json"),
        (files / "b178-local-proofs.json", "confirm-local-proofs.json"),
        (files / "b178-gates-review-fixes/audit.txt", "confirm-batch-audit.json"),
    ):
        assert source.stat().st_size < 20000, source
        preserve(source, packet_dir / target)
    for file_name, prefix in (
        ("b178-review-meaning-regressions.json", "confirm-meaning-regressions"),
        ("b178-word-reading-proof.json", "confirm-word-reading"),
    ):
        data = json.loads((files / file_name).read_bytes())
        records = []
        for key, value in data.items():
            if isinstance(value, list):
                records.extend(json.dumps({key: row}, ensure_ascii=False, indent=1) for row in value)
            else:
                records.append(json.dumps({key: value}, ensure_ascii=False, indent=1))
        chunks(packet_dir, prefix, records)
    ledger = json.loads(git("show", head + ":docs/n1-sources/batch-178-progress.json"))
    all_pairs = json.loads((files / "b178-meaning-regressions.json").read_bytes())
    assert len(all_pairs["pairs"]) == 29 and len(all_pairs["partialPoolChecks"]) == 58
    put(packet_dir / "confirm-all-meaning-summary.json", json.dumps({
        "pairs": all_pairs["pairs"], "fullPoolDraws": all_pairs["sampledBeforeAndAfterDraws"],
        "partialPoolDraws": 5800, "directionalPartialChecks": 58,
        "completeProofSha256": hashlib.sha256((files / "b178-meaning-regressions.json").read_bytes()).hexdigest(),
        "comparison": all_pairs["initialSnapshot"],
        "limits": all_pairs["limits"]
    }, ensure_ascii=False, indent=2) + "\n")
    put(packet_dir / "confirm-diagnostic-delta.json", json.dumps({
        "initialSnapshot": state["snapshot"], "reviewedSnapshot": head,
        "outputs": compare_initial(),
        "limits": "Inherited lint errors, the classical かす superset flag and old 香水 reading flag remain explicit; exact bounded proofs do not establish native or arbitrary-pool acceptance."
    }, ensure_ascii=False, indent=2) + "\n")
    chunks(packet_dir, "confirm-ledger", [
        json.dumps({key: ledger[key]}, ensure_ascii=False, indent=1)
        for key in ("reviewCorrections", "readingDispositions", "wordQuizAudit", "sources")])
    common = (
        f"Bounded confirmation of B178 revision {head}, against {state['snapshot']}. "
        f"The exact packet directory is {packet_dir}. Use that directory for every path. "
        "Your own original report is retained in this session; no other reports are supplied. "
        "Read ALL confirm-articles-*.txt (seven changed articles), confirm-diff-*.txt and "
        "confirm-source-evidence.json completely. Check revised passages for regressions in your facet. "
        "Reconcile every own finding and consequential limit as resolved, partially resolved, unresolved, "
        "withdrawn or optional. Keep correctness, scoped coverage and comprehensibility verdicts separate; "
        "mark unassigned facets not reviewed. Keep supplied author source rechecks distinct from your fresh access. "
        "Use exactly ONE tool call per response; wait for its result before any other call. "
        "No edits, commands or delegation."
    )
    specific = {
        "claude": "Reconcile F1-F6. Supplied actual Daijisen headings attest 木の洞 under ほら and 温泉に浸る under ひたる; alternative readings do not invalidate them. Check the narrowed row-specific entry IDs without losing whole-card evidence. Verify 浦's now-qualified example, 浜's explicit double negation/narrowed non-sand wording and sense-local citations. Confirm added 浪 recognition, political 浄化 and the two word comparisons from complete supplied families. Your initial per-article table omitted kanji/浦 although your read was complete: read its confirm-comparison copy and give an explicit correctness and scoped-coverage verdict. State whether author-supplied short cited evidence resolves earlier access-limited hypotheses; do not claim independent fresh access unless performed.",
        "gpt": "Read EVERY confirm-* file completely. Check both direct exclusions symmetrically in full and partial pools against the actual initial snapshot, changed fallback labels, 29 total direct pairs, 137 complete families, exact metadata delta, source-row scope and manifest. Review full 凝る and 沈める comparisons and all newly added teaching for consistency/quiz safety and scoped coverage. The separate all-pairs counterfactual is not mislabeled as an original snapshot. Do not silently restore excluded options to fill slots. Preserve classical かす and baseline 香水 limitations.",
        "grok": "Check the added ordinary ロウ recognition examples and qualified 浪人 meaning, ambiguous 浦 example now explicitly qualified, political 浄化 model with kana/gloss, and all other revised passages. Supplied author rechecks include exact headings and short clauses for 浜/浦 lake scope, 洪水 river-volume and information-abundance senses, and the political collocation. Read relevant confirm-comparison and confirm-families files; distinguish supplied primary-source clauses from your own denied fresh fetch. The existing 情報の洪水 collocation is retained rather than adding an unnecessary third sentence. Optional expansion need not be promoted into a defect. Give separate comprehensibility and scoped-coverage verdicts and disclose any consequential unresolved claim."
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
