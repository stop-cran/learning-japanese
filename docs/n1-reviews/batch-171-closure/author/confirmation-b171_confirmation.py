"""Preserve original reviews and prepare a bounded same-reviewer confirmation."""
import difflib
import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path

from b171_panel import PROFILES, chunks

ROOT = Path.cwd()
FILES = Path(__file__).parent
STATE = json.loads((FILES / "b171-panel-state.json").read_bytes())
PACKET = Path(STATE["packet"])
RUNS = FILES / "b171-review-runs"
CLOSURE = ROOT / "docs/n1-reviews/batch-171-closure"


def write(path, text):
    assert not path.exists(), f"Preserve {path}"
    path.write_text(text, encoding="utf-8", newline="\n")


def archive_initial():
    reports = CLOSURE / "reports"
    reports.mkdir(exist_ok=True)
    write(CLOSURE / ".gitattributes", "reports/* -text\n")
    rows = []
    last = ""
    for name, (model, facet) in PROFILES.items():
        trace = json.loads((RUNS / f"{name}-initial-trace.json").read_bytes())
        assert trace["dispatchModels"] == trace["responseModels"] == [model]
        assert trace["maxConcurrentToolCalls"] == trace["maxToolRequestsPerResponse"] == 1
        assert len(trace["completeSharedArticlesVerified"]) == 20
        assert last < trace["firstCall"] <= trace["lastEvent"]
        last = trace["lastEvent"]
        for suffix in (".md", "-trace.json"):
            shutil.copyfile(RUNS / f"{name}-initial{suffix}", reports / f"{name}-initial{suffix}")
        rows.append({"stage": "initial", "snapshot": STATE["snapshot"], "facet": facet,
                     "responseModel": model, "dispatchModels": trace["dispatchModels"],
                     "firstCall": trace["firstCall"], "finished": trace["lastEvent"],
                     "assistantResponses": trace["responses"], "unsuccessfulToolCalls": trace["unsuccessfulToolCalls"],
                     "report": f"reports/{name}-initial.md", "sha256": trace["reportSha256"],
                     "trace": f"reports/{name}-initial-trace.json",
                     "rawLogSha256": trace["logSha256"], "verifiedCompleteSharedArticles": 20})
    write(CLOSURE / "initial-provenance.json", json.dumps({
        "snapshot": STATE["snapshot"], "reports": rows,
        "limits": "Three distinct verified dispatch/response families and serial calls. Initial reports remain unaltered. Full returned-text hashes establish observable read coverage, not comprehension. Raw execution logs remain in the session; no private runtime instructions or fetched copyrighted page bodies are published."
    }, ensure_ascii=False, indent=2) + "\n")
    author = CLOSURE / "author"
    for name in ("b171-word-pairs-before.json", "b171-word-pairs-after.json", "b171-reverse-kanji.json",
                 "b171-rare-han-scan.json", "b171-joyo-recheck.json",
                 "b171_word_pair_check.py", "b171_reverse_kanji.py", "b171_manifest_evidence.py", "b171_trace.py"):
        shutil.copyfile(FILES / name, author / name)
    for phase in ("first-review-fixes", "quiz-review-fixes"):
        shutil.copytree(FILES / ("b171-gates-" + phase), author / phase)
    print("Archived three original reports, verified traces and bounded correction evidence.")


def packet():
    head = subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip()
    assert not subprocess.check_output(["git", "status", "--porcelain"]).strip()
    write(RUNS / "followup-snapshot", head + "\n")
    changed = subprocess.check_output(["git", "-c", "core.quotepath=false", "diff", "--name-only",
                                       STATE["snapshot"], head, "--", "kanji", "words"]).decode().splitlines()
    chunks(PACKET, "confirm-articles", [
        "FILE " + name + "\n" + subprocess.check_output(["git", "show", head + ":" + name]).decode("utf-8")
        for name in changed])
    diff = subprocess.check_output(["git", "-c", "core.quotepath=false", "diff", "--unified=3",
                                   STATE["snapshot"], head, "--", "kanji", "words"]).decode("utf-8")
    chunks(PACKET, "confirm-diff", diff.splitlines())
    for source, target in (
        (CLOSURE / "author/supplemental-evidence.json", "confirm-source-evidence.json"),
        (CLOSURE / "author/review-families.xml", "confirm-word-families.xml"),
        (FILES / "b171-word-pairs-after.json", "confirm-word-pairs.json"),
        (FILES / ("b171-manifest-" + head[:12] + ".json"), "confirm-manifest.json"),
        (FILES / "b171-gates-confirmation/audit.txt", "confirm-batch-audit.json"),
        (FILES / "b171-gates-confirmation/meta_scan.txt", "confirm-metadata-scan.txt"),
    ):
        assert source.stat().st_size < 20000, source
        shutil.copyfile(source, PACKET / target)
    reverse = json.loads((FILES / "b171-reverse-kanji.json").read_bytes())
    chunks(PACKET, "confirm-reverse-meaning", [json.dumps(row, ensure_ascii=False, indent=1) for row in reverse["meaningFallbackPrompts"]])
    chunks(PACKET, "confirm-reverse-reading", [json.dumps(row, ensure_ascii=False, indent=1) for row in reverse["reverseReadingChecks"]])
    write(PACKET / "confirm-reverse-summary.json", json.dumps(
        {key: value for key, value in reverse.items() if key not in {"meaningFallbackPrompts", "reverseReadingChecks"}},
        ensure_ascii=False, indent=2) + "\n")
    before = (FILES / "b171-gates-initial/word_quiz.txt").read_text("utf-8").splitlines()
    after = (FILES / "b171-gates-quiz-review-fixes/word_quiz.txt").read_text("utf-8").splitlines()
    chunks(PACKET, "confirm-word-option-diff", list(difflib.unified_diff(before, after, fromfile="initial", tofile="revised", lineterm="")))
    manifest = json.loads((PACKET / "confirm-manifest.json").read_bytes())
    common = (
        f"Bounded confirmation of B171 revision {head}, against your original snapshot {STATE['snapshot']}. "
        "Your original complete report is retained in this session. Read ALL confirm-articles-*.txt (complete changed articles) "
        "and confirm-diff-*.txt (the actual teaching diff), plus confirm-source-evidence.json. "
        "The original twenty-article initial sample is unchanged except for that diff. "
        "Confirm the relevant revised passages and check for regressions in your original facet. "
        "The author fetched the cited character entries and official table: 曲 character sense 7 (script, example 戯曲), "
        "抹 sense 3 (grind into powder, example 抹茶), and physical Joyo page 124's 一把（ワ）/三把（バ）/十把（パ）. "
        "This is supplied evidence, not a claim that you freshly fetched those pages. Names-source evidence for 山本 "
        "is separate from JMdict's non-name homograph; its JMdict-only scanner flag is explicitly retained in confirm-metadata-scan.txt. "
        "The original body examples, frozen metadata, selected quiz keys and membership are preserved. "
        "List each original finding and important optional observation as resolved, partially resolved, unresolved, withdrawn or optional, "
        "with concise evidence. Give updated assigned-facet and scoped-coverage verdicts and precise residual limits. "
        "Do not repeat a full initial review or invent new expansion requirements. "
        "No edits, commands, delegation or other reviewer reports. One tool call per response, serially."
    )
    specific = {
        "claude": "F1/F2 now have exact cited-heading evidence; F3 uses a separate verified name citation. The KANJIDIC2 date is reattached to its source. The precept gloss, 曲 bridge, 養 constituent inventory, and 抹 sense reference were clarified. 暴露 is narrowed to the disclosure examples instead of a specialist-usage aside; no physical-use rule is asserted. The old ざれる sense and ひろう vowel-length explanation are clearer.",
        "gpt": "Four new one-sided direct exclusions block 把握-抑制, 把握-支配, 扶養-応援 and 扶養-維持 symmetrically. Read confirm-word-pairs.json, confirm-word-families.xml and confirm-word-option-diff-*.txt. The source/date fixes are in the diff. The manifest evidence verifies all "
               + str(manifest["verifiedRuntimeHashes"]) + " committed runtime hashes from a local Git archive and gives every changed manifest entry; read confirm-manifest.json and confirm-batch-audit.json. This is not a live-loader or future remote-ZIP claim. Read confirm-reverse-summary.json and bounded reverse meaning/reading files: no new cards enter the eleven legacy meaning fallback ties, and no new non-name reading collision was established in the specified inventory/pools. One name-only 納/ろ case is explicit, not hidden. State remaining inventory/port limits without treating unperformed Android acceptance as performed.",
        "grok": "The 戒 precept gloss now includes a reading and plain explanation; 曲 has a direct script-sense bridge; 養 names 扶 in its constituent inventory. 暴露 now confines its teaching to the two disclosures and dictionary spelling recognition, without the unillustrated specialist aside. Exact supplied character and Joyo evidence resolves the source-access questions without pretending you fetched those pages. The old ざれる sense and ひろう vowel-length explanation were also clarified."
    }
    for name in PROFILES:
        write(PACKET / f"{name}-followup-task.txt", common + "\n\n" + specific[name] + "\n")
    inventory = {path.name: {"bytes": path.stat().st_size, "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}
                 for path in sorted(PACKET.glob("confirm-*"))}
    write(PACKET / "confirmation-inventory.json", json.dumps({"snapshot": head, "files": inventory}, indent=1) + "\n")
    print(json.dumps({"snapshot": head, "changedTeachingArticles": len(changed), "confirmationFiles": len(inventory)}))


if __name__ == "__main__":
    {"archive": archive_initial, "packet": packet}[sys.argv[1]]()
