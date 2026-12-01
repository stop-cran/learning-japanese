"""Preserve original reviews and prepare one bounded same-reviewer confirmation."""
import hashlib
import json
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

from b175_panel import PROFILES, chunks

root = Path.cwd()
files = Path(__file__).parent
state = json.loads((files / "b175-panel-state.json").read_bytes())
packet_dir = Path(state["packet"])
runs = files / "b175-review-runs"
closure = root / "docs/n1-reviews/batch-175-closure"
changed = {f"kanji/{ch}.md" for ch in "是非司素朱"} | {
    f"words/{word}.md" for word in
    ("暁", "暫定", "朱印", "不朽", "軍曹", "御曹司", "ぜひとも", "結晶")
}


def git(*args):
    return subprocess.check_output(["git", "-c", "core.quotepath=false", *args])


def put(path, text):
    assert not path.exists(), path
    path.write_text(text, "utf-8", newline="\n")


def preserve(source, destination):
    payload = source.read_bytes()
    if destination.exists():
        assert destination.read_bytes() == payload, destination
    else:
        destination.parent.mkdir(exist_ok=True, parents=True)
        destination.write_bytes(payload)


def evidence():
    last = ""
    for name, (model, _) in PROFILES.items():
        trace = json.loads((runs / f"{name}-initial-trace.json").read_bytes())
        assert trace["dispatchModels"] == trace["responseModels"] == [model]
        assert len(trace["completeSharedArticlesVerified"]) == 20
        assert trace["maxConcurrentToolCalls"] == trace["maxToolRequestsPerResponse"] == 1
        assert last < trace["firstCall"] <= trace["lastEvent"]
        last = trace["lastEvent"]
        for suffix in (".md", "-trace.json"):
            preserve(runs / f"{name}-initial{suffix}", closure / "reports" / f"{name}-initial{suffix}")
    for folder in ("b175-gates-review-fixes", "b175-gates-review-final"):
        for path in (files / folder).iterdir():
            preserve(path, closure / "author" / folder / path.name)
    for name in ("b175-local-proofs.json", "b175-reverse-kanji.json",
                 "b175-reverse-kanji-initial.json", "b175-meaning-regressions.json",
                 "b175-review-meaning-regressions.json", "b175-before-word-exclusions.json",
                 "b175-formatting-proof.json", "b175-tool-tests.txt",
                 "b175_confirmation.py", "b175_review_regressions.py", "b175_sync_review.py"):
        preserve(files / name, closure / "author" / name)
    preserve(files / "b175-review-source-checks.json", closure / "author/supplemental-evidence.json")
    print("Archived three serial original reports, exact traces and bounded correction evidence.")


def packet():
    head = git("rev-parse", "HEAD").decode().strip()
    assert not git("status", "--porcelain").strip()
    raw_changed = set(git("diff", "--name-only", state["snapshot"], head,
                          "--", "kanji", "words").decode().splitlines())
    semantic = {name for name in raw_changed
                if git("show", state["snapshot"] + ":" + name).replace(b"\r\n", b"\n")
                != git("show", head + ":" + name).replace(b"\r\n", b"\n")}
    assert semantic == changed and raw_changed - semantic == {"kanji/結.md"}, (semantic, raw_changed)
    assert not list(runs.glob("*-followup.jsonl"))
    put(runs / "followup-snapshot", head + "\n")
    chunks(packet_dir, "confirm-articles", [
        "FILE " + name + "\n" + git("show", head + ":" + name).decode("utf-8")
        for name in sorted(changed)])
    chunks(packet_dir, "confirm-diff", git(
        "diff", "--ignore-space-at-eol", "--unified=3", state["snapshot"], head,
        "--", "kanji", "words").decode("utf-8").splitlines())
    chunks(packet_dir, "confirm-comparison", [
        "FILE words/" + word + ".md\n"
        + git("show", head + ":words/" + word + ".md").decode("utf-8")
        for word in ("時", "覚悟", "これ", "この", "ここ")])
    ids = {"1239280", "1254870", "1270470", "1304450", "1315840",
           "1328480", "1400370", "1610700", "2020680", "2273940"}
    entries = ET.fromstring(git("show", head + ":docs/n1-sources/batch-175-jmdict.xml"))
    chunks(packet_dir, "confirm-families", [
        ET.tostring(entry, encoding="unicode")
        for entry in entries if entry.findtext("ent_seq") in ids])
    meaning = json.loads((files / "b175-review-meaning-regressions.json").read_bytes())
    records = [{key: value for key, value in meaning.items() if key != "targets"}]
    for row in meaning["targets"]:
        tier = row["currentModeledTier"]
        records.append({key: value for key, value in row.items() if key != "currentModeledTier"} | {
            "currentModeledTierCount": len(tier),
            "currentModeledTierSha256": hashlib.sha256(
                json.dumps(tier, ensure_ascii=False, sort_keys=True).encode()).hexdigest(),
            "fullTierArchive": "author/b175-review-meaning-regressions.json"})
    chunks(packet_dir, "confirm-meaning", [json.dumps(row, ensure_ascii=False, indent=1) for row in records])
    manifest = json.loads((files / f"b175-manifest-{head[:12]}.json").read_bytes())
    assert manifest["snapshot"] == head and not manifest["missingOrMismatchedRuntimePaths"]
    chunks(packet_dir, "confirm-manifest", [
        json.dumps({key: value}, ensure_ascii=False, indent=1)
        for key, value in manifest.items() if key != "changes"]
        + [json.dumps(row, ensure_ascii=False, indent=1) for row in manifest["changes"]])
    for source, target in (
        (closure / "author/supplemental-evidence.json", "confirm-source-evidence.json"),
        (files / "b175-local-proofs.json", "confirm-local-proofs.json"),
        (files / "b175-word-reading-proof.json", "confirm-word-reading-proof.json"),
        (files / "b175-formatting-proof.json", "confirm-formatting.json"),
        (files / "b175-gates-review-final/audit.txt", "confirm-batch-audit.json"),
    ):
        assert source.stat().st_size < 20000, source
        preserve(source, packet_dir / target)
    for name in ("reading_exposure", "reading_options"):
        chunks(packet_dir, "confirm-" + name,
               (files / "b175-gates-review-fixes" / (name + ".txt")).read_text("utf-8").splitlines())
    import difflib
    old = (files / "b175-gates-author-safe/word_quiz.txt").read_text("utf-8").splitlines()
    new = (files / "b175-gates-review-fixes/word_quiz.txt").read_text("utf-8").splitlines()
    chunks(packet_dir, "confirm-word-options-diff",
           list(difflib.unified_diff(old, new, fromfile="initial-options", tofile="corrected-options", n=4)))
    common = (
        f"Bounded confirmation of B175 revision {head}, against {state['snapshot']}. "
        "Your original complete report is retained in this session. Read ALL confirm-articles-*.txt "
        "(13 semantically changed articles), confirm-diff-*.txt and confirm-source-evidence.json. "
        "The diff ignores only end-of-line whitespace; confirm-formatting.json proves three "
        "baseline CRLF restorations have identical normalized content, including the otherwise "
        "unchanged 結 card and auditor. Reconcile your own findings as resolved, partially resolved, "
        "unresolved, withdrawn or optional and check changed passages for regressions in your facet "
        "and scoped coverage. No other reports are supplied. Keep author source rechecks distinct "
        "from your own access. One tool call per response, serially; no edits, commands or delegation."
    )
    specific = {
        "claude": "Check the supported noun treatment of 暫定, narrowed kana wording and the precise Daijisen visitor-seal evidence. words/ぜひとも.md never contained the normally-kana claim attributed to it; its separately revised English gloss now matches the selected pin. Verify the revised human-subject 不朽 example, 結晶's が example, explicit 曹司 citation and sourced current-JSDF warning. Do not demand optional extra outside-table readings or conflate a supplied source confirmation with your own fresh fetch.",
        "gpt": "Read EVERY confirm-* file completely. Check 暁/時 in both directions, stale-note and navigation fixes, the adopted 110-family count and unchanged identities/levels/readings. The ten-pair proof restores actual initial tags as well as exclusions; only 暫定's tag changed. Its new modeled option 覚悟 is included with its actual article. Other newly sampled labels remained in old modeled tiers, so do not equate finite sample changes with new reachability. Inspect the complete forward/reverse option diff, exact manifest evidence and preserved baseline limits. Auditor logic is unchanged from your initial review; only its inherited line endings were restored.",
        "grok": "Check the exact Daijisen sense-1 evidence for the historically qualified 軍曹 ordering and the separately verified current-JSDF rank names. Inspect 朱's learner-facing あか/あけ note, the concrete が example on 結晶, and all other revised passages for clarity regressions. The long recognition tables and metalinguistic 朕 examples remain scoped editorial choices, not claims of performed phone testing or a newly invented historical quotation."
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
