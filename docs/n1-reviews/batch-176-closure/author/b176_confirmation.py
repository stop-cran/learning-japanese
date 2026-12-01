"""Preserve B176 review evidence and prepare bounded original-reviewer confirmations."""
import difflib
import hashlib
import json
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

from b176_panel import PROFILES, chunks

root = Path.cwd()
files = Path(__file__).parent
state = json.loads((files / "b176-panel-state.json").read_bytes())
packet_dir = Path(state["packet"])
runs = files / "b176-review-runs"
closure = root / "docs/n1-reviews/batch-176-closure"
changed = {f"kanji/{ch}.md" for ch in "枢某核桟棺楼橋鐘"} | {
    f"words/{word}.md" for word in ("枠", "某", "核", "栽培", "桟橋", "廃棄", "棟", "棺", "病棟")
}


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
        actual = (trace["maxConcurrentToolCalls"], trace["maxToolRequestsPerResponse"])
        assert actual == ((2, 2) if name == "claude" else (1, 1)), actual
        assert last < trace["firstCall"] <= trace["lastEvent"]
        last = trace["lastEvent"]
        for suffix in (".md", "-trace.json", "-receipt.json"):
            preserve(runs / f"{name}-initial{suffix}", closure / "reports" / f"{name}-initial{suffix}")
    deviation = {
        "snapshot": state["snapshot"],
        "allReviewerProcessesSerial": True,
        "initialToolSerialization": "Claude failed; GPT and Grok passed.",
        "claudeEvent": "2026-12-01T16:09:22.208Z",
        "concurrentReadPaths": ["words-桟橋.md", "external-1.txt"],
        "maximumConcurrentToolCalls": 2,
        "strictTraceAssertion": "Parallel reviewer tool calls: disclose and resolve",
        "disposition": "Retain the original failed trace, disclose the deviation, and require a strictly serial same-session confirmation including the affected article and source evidence. This cannot retroactively make the initial run compliant.",
    }
    put(closure / "author/protocol-deviation.json",
        json.dumps(deviation, ensure_ascii=False, indent=2) + "\n")
    for folder in ("b176-gates-review-fixes", "b176-gates-review-final", "b176-initial-author-proof"):
        for path in (files / folder).iterdir():
            preserve(path, closure / "author" / folder / path.name)
    for name in (
        "b176-local-proofs.json", "b176-reverse-kanji.json",
        "b176-review-meaning-regressions.json", "b176-corrected-validation.txt",
        "b176_confirmation.py", "b176_review_regressions.py", "b176_sync_review.py",
        "b176_review_sources.py", "b176_meaning_regressions.py",
    ):
        preserve(files / name, closure / "author" / name)
    preserve(files / "b176-review-source-checks.json", closure / "author/supplemental-evidence.json")
    print("Archived three initial reports, actual-model traces, the serialization deviation and corrections.")


def packet():
    head = git("rev-parse", "HEAD").decode().strip()
    assert not git("status", "--porcelain").strip()
    actual = set(git("diff", "--name-only", state["snapshot"], head,
                     "--", "kanji", "words").decode().splitlines())
    assert actual == changed, (actual, changed)
    assert not list(runs.glob("*-followup.jsonl"))
    put(runs / "followup-snapshot", head + "\n")
    chunks(packet_dir, "confirm-articles", [
        "FILE " + name + "\n" + git("show", head + ":" + name).decode("utf-8")
        for name in sorted(changed)])
    chunks(packet_dir, "confirm-diff", git(
        "diff", "--unified=3", state["snapshot"], head, "--", "kanji", "words"
    ).decode("utf-8").splitlines())
    comparisons = ("箱", "峰", "終了", "育苗", "私", "外科", "岸", "墓", "実", "くるり")
    chunks(packet_dir, "confirm-comparison", [
        "FILE words/" + word + ".md\n"
        + git("show", head + ":words/" + word + ".md").decode("utf-8")
        for word in comparisons])
    old_entries = ET.fromstring(git("show", state["snapshot"] + ":docs/n1-sources/batch-176-jmdict.xml"))
    entries = ET.fromstring(git("show", head + ":docs/n1-sources/batch-176-jmdict.xml"))
    old_ids = {entry.findtext("ent_seq") for entry in old_entries}
    ids = {entry.findtext("ent_seq") for entry in entries} - old_ids
    assert len(entries) == 139 and len(ids) == 20
    ids |= {"1003010", "1160750", "1205510", "1205700", "1294910", "1303650",
            "1320810", "1448350", "1472030", "1519690", "1519700", "1562610",
            "1577180", "1631840", "1809380", "1955980", "2216570", "2221960"}
    chunks(packet_dir, "confirm-families", [
        ET.tostring(entry, encoding="unicode")
        for entry in entries if entry.findtext("ent_seq") in ids])
    meaning = json.loads((files / "b176-review-meaning-regressions.json").read_bytes())
    records = [{key: value for key, value in meaning.items() if key != "targets"}]
    for row in meaning["targets"]:
        tier = row["currentModeledTier"]
        records.append({key: value for key, value in row.items() if key != "currentModeledTier"} | {
            "currentModeledTierCount": len(tier),
            "currentModeledTierSha256": hashlib.sha256(
                json.dumps(tier, ensure_ascii=False, sort_keys=True).encode()).hexdigest(),
            "fullTierArchive": "author/b176-review-meaning-regressions.json"})
    chunks(packet_dir, "confirm-meaning", [json.dumps(row, ensure_ascii=False, indent=1) for row in records])
    manifest = json.loads((files / f"b176-manifest-{head[:12]}.json").read_bytes())
    assert manifest["snapshot"] == head and not manifest["missingOrMismatchedRuntimePaths"]
    chunks(packet_dir, "confirm-manifest", [
        json.dumps({key: value}, ensure_ascii=False, indent=1)
        for key, value in manifest.items() if key != "changes"]
        + [json.dumps(row, ensure_ascii=False, indent=1) for row in manifest["changes"]])
    for source, target in (
        (closure / "author/supplemental-evidence.json", "confirm-source-evidence.json"),
        (closure / "author/protocol-deviation.json", "confirm-protocol-deviation.json"),
        (files / "b176-local-proofs.json", "confirm-local-proofs.json"),
        (files / "b176-word-reading-proof.json", "confirm-word-reading-proof.json"),
        (files / "b176-gates-review-final/audit.txt", "confirm-batch-audit.json"),
    ):
        assert source.stat().st_size < 20000, source
        preserve(source, packet_dir / target)
    ledger = json.loads(git("show", head + ":docs/n1-sources/batch-176-progress.json"))
    chunks(packet_dir, "confirm-ledger", [
        json.dumps({key: ledger[key]}, ensure_ascii=False, indent=1)
        for key in ("sourceOnlyReadingExceptions", "supportMappings", "quiz", "changedReusedPassages")
        if key in ledger])
    for name in ("reading_exposure", "reading_options"):
        chunks(packet_dir, "confirm-" + name,
               (files / "b176-gates-review-fixes" / (name + ".txt")).read_text("utf-8").splitlines())
    old = (files / "b176-gates-initial/word_quiz.txt").read_text("utf-8").splitlines()
    new = (files / "b176-gates-review-fixes/word_quiz.txt").read_text("utf-8").splitlines()
    chunks(packet_dir, "confirm-word-options-diff",
           list(difflib.unified_diff(old, new, fromfile="initial-options", tofile="corrected-options", n=4)))
    common = (
        f"Bounded confirmation of B176 revision {head}, against {state['snapshot']}. "
        "Your original complete report is retained in this session. Read ALL confirm-articles-*.txt "
        "(17 changed articles), confirm-diff-*.txt and confirm-source-evidence.json completely. "
        "Reconcile your own findings as resolved, partially resolved, unresolved, withdrawn or optional "
        "and check changed passages for regressions in your facet and scoped coverage. "
        "No other reports are supplied. Keep author source rechecks distinct from your own access. "
        "Use exactly ONE tool call per response, serially; no edits, commands or delegation."
    )
    specific = {
        "claude": "Recheck the precise Daijisen headings: the construction board is under さんばし sense 2, not さんきょう. The initial footer already cited Daijisen; revised prose now explicitly identifies source and reading. Keep JMdict's unrestricted さんきょう pier reading. Check the revised 核 sense citation, source-only qualification and other changed passages. Your initial trace contains one response with two simultaneous reads (words-桟橋.md/external-1.txt). That historical deviation is retained; make every confirmation tool call strictly serial.",
        "gpt": "Read EVERY confirm-* file completely. Check all four newly protected pairs in both orientations, including the precise 育苗 family and displayed broad/narrow labels. The counterfactual restores actual initial exclusions. All newly sampled options remained in old modeled tiers; no new cutoff labels appeared. Inspect partial pools leaving two wrong choices, navigation, exact manifest evidence, 139 complete families, 14 reused passages and documented source-only dispositions. These apply the existing Large card expansions permission, not a new selected-support exception. Preserve the old 病/ヘイ and 卯/ぼう limitations.",
        "grok": "Check the clarified 枢 mechanism/hinge vocabulary, 核 fruit pit/さね distinction, 桟/たな note, learner-facing 棺 wording, 鐘's word-versus-kanji practice distinction and 橋's voiced はし→ばし. さんきょう remains a valid pier reading; do not adopt the initial suggestion that it is wrong. Verify the construction-walkway reading against the named author source recheck. Extra examples and wider outside-table coverage remain optional."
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
