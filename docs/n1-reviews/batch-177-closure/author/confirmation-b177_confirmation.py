"""Preserve original evidence and bind a bounded same-reviewer confirmation."""
import hashlib
import json
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import yaml
from b177_panel import PROFILES, chunks
from b177_gate_equality import compare_initial

root = Path.cwd()
files = Path(__file__).parent
state = json.loads((files / "b177-panel-state.json").read_bytes())
packet_dir = Path(state["packet"])
runs = files / "b177-review-runs"
closure = root / "docs/n1-reviews/batch-177-closure"
changed = {"kanji/江.md", "kanji/没.md", "kanji/沿.md",
           "words/日没.md", "words/欺く.md", "words/沿う.md"}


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
        assert len(trace["completeSharedArticlesVerified"]) == 18
        expected = 2 if name == "grok" else 1
        assert trace["maxConcurrentToolCalls"] == trace["maxToolRequestsPerResponse"] == expected
        assert last < trace["firstCall"] <= trace["lastEvent"]
        last = trace["lastEvent"]
        for suffix in (".md", "-trace.json", "-receipt.json"):
            preserve(runs / f"{name}-initial{suffix}", closure / "reports" / f"{name}-initial{suffix}")
    put(closure / "author/protocol-deviation.json", json.dumps({
        "snapshot": state["snapshot"], "allReviewerProcessesSerial": True,
        "initialToolSerialization": "Claude and GPT passed; Grok failed.",
        "grokEvent": "2026-12-01T18:09:54.615Z",
        "concurrentReadPaths": ["kanji-沼.md", "kanji-沼.md"],
        "maximumConcurrentToolCalls": 2,
        "disposition": "Retain the failed strict trace and require serial same-session confirmation including the affected article. Later compliance does not erase the initial exception."
    }, ensure_ascii=False, indent=2) + "\n")
    for phase in ("initial", "author", "corrected", "ledger-corrected"):
        for path in (files / ("b177-gates-" + phase)).iterdir():
            preserve(path, closure / "author" / ("initial-gates-" + phase) / path.name)
    for name in ("b177-local-proofs.json", "b177-word-reading-proof.json",
                 "b177-meaning-regressions.json", "b177-reverse-kanji.json",
                 "b177-author-tests.txt", "b177-packages-initial.txt",
                 "b177_content.py", "b177_render.py", "b177_prepare.py",
                 "b177_panel.py", "b177_trace.py", "b177_gates.py",
                 "b177_local_proofs.py", "b177_word_reading_proof.py",
                 "b177_meaning_regressions.py", "b177_reverse_kanji.py"):
        preserve(files / name, closure / "author/initial" / name)
    preserve(files / "b177-review-source-checks.json", closure / "author/supplemental-evidence.json")
    preserve(files / "b177-evidence/author-check-corrections.json", closure / "author/author-check-corrections.json")
    print("Preserved three original reports, exact traces, author evidence and the failed Grok serialization trace.")


def packet():
    head = git("rev-parse", "HEAD").decode().strip()
    assert not git("status", "--porcelain").strip()
    actual = set(git("diff", "--name-only", state["snapshot"], head,
                     "--", "kanji", "words").decode().splitlines())
    assert actual == changed, (actual, changed)
    for name in changed:
        before = yaml.safe_load(git("show", state["snapshot"] + ":" + name).decode().split("---", 2)[1])
        after = yaml.safe_load(git("show", head + ":" + name).decode().split("---", 2)[1])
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
        "FILE words/日の出.md\n" + git("show", head + ":words/日の出.md").decode("utf-8")])
    entries = ET.fromstring(git("show", head + ":docs/n1-sources/batch-177-jmdict.xml"))
    ids = {"1463790", "1176700", "1225420", "1279860", "1623070", "2229860", "1521960", "2013080"}
    assert len(entries) == 121
    chunks(packet_dir, "confirm-families", [
        ET.tostring(entry, encoding="unicode") for entry in entries if entry.findtext("ent_seq") in ids])
    manifest = json.loads((files / f"b177-manifest-{head[:12]}.json").read_bytes())
    assert manifest["snapshot"] == head and not manifest["missingOrMismatchedRuntimePaths"]
    chunks(packet_dir, "confirm-manifest", [
        json.dumps({key: value}, ensure_ascii=False, indent=1)
        for key, value in manifest.items() if key != "changes"]
        + [json.dumps(row, ensure_ascii=False, indent=1) for row in manifest["changes"]])
    for source, target in (
        (closure / "author/supplemental-evidence.json", "confirm-source-evidence.json"),
        (closure / "author/protocol-deviation.json", "confirm-protocol-deviation.json"),
        (files / "b177-local-proofs.json", "confirm-local-proofs.json"),
        (files / "b177-gates-review-fixes/audit.txt", "confirm-batch-audit.json"),
    ):
        assert source.stat().st_size < 20000, source
        preserve(source, packet_dir / target)
    reading = json.loads((files / "b177-word-reading-proof.json").read_bytes())
    chunks(packet_dir, "confirm-word-reading", [
        json.dumps({key: value}, ensure_ascii=False, indent=1)
        for key, value in reading.items() if key != "newTargets"]
        + [json.dumps({"newTarget": row}, ensure_ascii=False, indent=1) for row in reading["newTargets"]])
    before = json.loads((closure / "author/initial/b177-word-reading-proof.json").read_bytes())
    assert before.pop("snapshot") == state["snapshot"] and reading.pop("snapshot") == head
    assert before == reading
    equality = compare_initial()
    put(packet_dir / "confirm-quiz-equality.json", json.dumps({
        "initialSnapshot": state["snapshot"], "reviewedSnapshot": head,
        "unchangedRuntimeMetadata": sorted(changed), "outputs": equality,
        "wordReadingProofEqualExceptSnapshot": True,
        "limits": "Unchanged quiz models and metadata preserve the original bounded result. Two precisely qualified diagnostic additions and lint order changes are retained, not hidden. No arbitrary future pools or native execution."
    }, ensure_ascii=False, indent=2) + "\n")
    missing = ["gate-reading_exposure-1.txt", "gate-lint-1.txt",
               "b173_meaning_regressions-port-1.txt", "reading_exposure-port-2.txt",
               *[f"gate-word_quiz-{number}.txt" for number in (5, 6, 7, 9)]]
    for name in missing:
        preserve(packet_dir / name, packet_dir / ("confirm-original-" + name))
    ledger = json.loads(git("show", head + ":docs/n1-sources/batch-177-progress.json"))
    chunks(packet_dir, "confirm-ledger", [
        json.dumps({key: ledger[key]}, ensure_ascii=False, indent=1)
        for key in ("sourceOnlyReadingExceptions", "reviewCorrections", "supportMappings")])
    common = (
        f"Bounded confirmation of B177 revision {head}, against {state['snapshot']}. "
        f"The exact packet directory is {packet_dir}. Use that directory for every file path; "
        "do not omit its files component or guess paths at the session root. "
        "Your original complete report is retained in this session. Read ALL confirm-articles-*.txt "
        "(six changed articles), confirm-diff-*.txt and confirm-source-evidence.json completely. "
        "Reconcile your own findings as resolved, partially resolved, unresolved, withdrawn or optional, "
        "checking changed passages for regressions in your facet and scoped coverage. "
        "No other reports are supplied. Keep supplied author source rechecks distinct from your fresh access. "
        "Use exactly ONE tool call per response; wait for its result before any other call. No edits, commands or delegation."
    )
    specific = {
        "claude": "Check the actual expanded Daijisen moonlight phrase, passive に explanation, 沿 allocation and expectations example. Distinguish archaic standalone 江/こう from the character meaning and modern compounds; the initial Notes already gave 江/え. The 没 source-only marker is required by the existing auditor and is now explained; ordinary lexical spellings are not replaced with 没. Named author rechecks address the source-access limits without claiming independent fresh reviewer access.",
        "gpt": "Read EVERY confirm-* file completely, including all confirm-original-* copies. The initial local failures used incorrect out-of-packet paths, not these intended files. Reconcile the arithmetic directly: base warnings 59, four removed, retained 55; two additional spelling-reuse warnings give 57 total. The original snapshot's 55 was correct. Check the 日の出 link, new complete 1463790 family, unchanged metadata/quiz results, 121 families and exact manifest. The equality record retains one additional note-location warning (沈 moved to the reading table), one substring-only meta-scan observation (没す inside the sourced 没する), and lint ordering; it does not claim all diagnostic bytes unchanged. External source checks are supplied author evidence; state whether any consequential claim remains unresolved on that evidence.",
        "grok": "Check the shortened 没 rows and readable death uses, 江's visible inlet noun and precisely scoped archaic flag, the attested 欺く phrase and passive-particle explanation, plus the other revised passages. Your initial response at 18:09:54.615Z issued two simultaneous reads of kanji-沼.md; the failed trace is retained. Read the original kanji-沼.md once and confirm whether that duplicated read leaves any open concern, but issue only ONE tool call per response now. No later compliance retroactively repairs the initial deviation."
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
