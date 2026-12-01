"""Preserve original reviews and prepare a bounded B172 confirmation packet."""
import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path

from b172_panel import PROFILES, chunks

ROOT = Path.cwd()
FILES = Path(__file__).parent
STATE = json.loads((FILES / "b172-panel-state.json").read_bytes())
PACKET = Path(STATE["packet"])
RUNS = FILES / "b172-review-runs"
CLOSURE = ROOT / "docs/n1-reviews/batch-172-closure"


def write(path, text):
    assert not path.exists(), f"Preserve {path}"
    path.write_text(text, encoding="utf-8", newline="\n")


def archive():
    reports = CLOSURE / "reports"
    reports.mkdir(exist_ok=False)
    write(CLOSURE / ".gitattributes", "reports/* -text\npacket/** -text\nconfirmation-packet/** -text\n")
    rows, last = [], ""
    for name, (model, facet) in PROFILES.items():
        trace = json.loads((RUNS / f"{name}-initial-trace.json").read_bytes())
        assert trace["dispatchModels"] == trace["responseModels"] == [model]
        assert trace["maxConcurrentToolCalls"] == trace["maxToolRequestsPerResponse"] == 1
        assert len(trace["completeSharedArticlesVerified"]) == 25
        assert last < trace["firstCall"] <= trace["lastEvent"]
        last = trace["lastEvent"]
        report = RUNS / f"{name}-initial.md"
        assert hashlib.sha256(report.read_bytes()).hexdigest() == trace["reportSha256"]
        for suffix in (".md", "-trace.json"):
            shutil.copyfile(RUNS / f"{name}-initial{suffix}", reports / f"{name}-initial{suffix}")
        rows.append({"stage": "initial", "snapshot": STATE["snapshot"], "facet": facet,
                     "responseModel": model, "dispatchModels": trace["dispatchModels"],
                     "firstCall": trace["firstCall"], "finished": last,
                     "assistantResponses": trace["responses"], "unsuccessfulToolCalls": trace["unsuccessfulToolCalls"],
                     "report": f"reports/{name}-initial.md", "sha256": trace["reportSha256"],
                     "trace": f"reports/{name}-initial-trace.json", "rawLogSha256": trace["logSha256"],
                     "verifiedCompleteSharedArticles": 25})
    write(CLOSURE / "initial-provenance.json", json.dumps({
        "snapshot": STATE["snapshot"], "reports": rows,
        "limits": "Three verified distinct dispatch/response families; serial reviewers and tool calls. Exact returned-text coverage is observable, not proof of comprehension. Raw logs remain private session artifacts."
    }, ensure_ascii=False, indent=2) + "\n")
    author = CLOSURE / "author"
    native = FILES / "b172-native-Words.kt"
    lines = native.read_text("utf-8").splitlines()
    assert "val used = hashSetOf(target.reading)" in lines[256].strip()
    assert "used.add(r)" in lines[259] and "WordOption(it, it)" in lines[266]
    excerpt = "SOURCE stop-cran/kanji-cards-android@7b547e97af1ed611681a2ae58f92f34ddc352f8e\n"
    excerpt += "core/src/main/kotlin/io/github/stopcran/kanji/core/words/Words.kt\n"
    excerpt += "\n".join(f"{i + 1}: {lines[i]}" for i in range(255, 269)) + "\n"
    write(author / "native-reading-builder.txt", excerpt)
    source = {
        "nativeReadingSource": {
            "revision": "7b547e97af1ed611681a2ae58f92f34ddc352f8e",
            "url": "https://github.com/stop-cran/kanji-cards-android/blob/7b547e97af1ed611681a2ae58f92f34ddc352f8e/core/src/main/kotlin/io/github/stopcran/kanji/core/words/Words.kt#L256-L269",
            "fullFileSha256": hashlib.sha256(native.read_bytes()).hexdigest(),
            "observation": "ReadingOptions.build initializes used with target.reading. Every generated or corpus reading enters add(r), which appends only when used.add(r) succeeds; final WordOption key and displayed label are both that reading string. 勧める and 進める cannot supply two simultaneous すすめる labels.",
            "limit": "Exact native-source inspection, not a captured Android draw or device run."
        },
        "kakawaru": {
            "entry": "1589880",
            "observation": "Complete pinned entry: senses 1-3 have no spelling restriction; sense 4 has stagk 拘る. 拘わる is search-only. This does not support a frequency claim about which reading of 拘る is usual."
        },
        "kodawaru": {
            "entry": "1004480",
            "observation": "Senses 1 and 2, negative obsession and positive particularity respectively, are usually kana; the source-only clarification includes both. Sense 3 is dated and outside the explanation."
        },
        "shapeNotes": {
            "observation": "Modern visual comparisons, not etymology. 挙 has three short top strokes and lower 手; 奉 has a straight lower central vertical; 奏 ends in 天.",
            "relatedCards": ["kanji/挙.md", "kanji/奉.md", "kanji/奏.md"]
        },
        "limits": "Existing pinned families and inspected source code; no new dictionary pin, metadata reading, quiz key, word title, exclusion or support article."
    }
    write(author / "supplemental-evidence.json", json.dumps(source, ensure_ascii=False, indent=2) + "\n")
    shutil.copytree(FILES / "b172-gates-review-fixes", author / "review-fixes")
    for name in ("b172_confirmation.py", "b172-local-proofs.json"):
        shutil.copyfile(FILES / name, author / ("review-" + name))
    print("Archived three unchanged initial reports and bounded correction evidence.")


def packet():
    head = subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip()
    assert not subprocess.check_output(["git", "status", "--porcelain"]).strip()
    write(RUNS / "followup-snapshot", head + "\n")
    changed = subprocess.check_output(["git", "-c", "core.quotepath=false", "diff", "--name-only",
                                      STATE["snapshot"], head, "--", "kanji", "words"]).decode().splitlines()
    assert set(changed) == {f"kanji/{ch}.md" for ch in "拘拙拳拷据"}
    chunks(PACKET, "confirm-articles", [
        "FILE " + name + "\n" + subprocess.check_output(["git", "show", head + ":" + name]).decode("utf-8")
        for name in changed])
    diff = subprocess.check_output(["git", "-c", "core.quotepath=false", "diff", "--unified=3",
                                   STATE["snapshot"], head, "--", "kanji", "words"]).decode("utf-8")
    chunks(PACKET, "confirm-diff", diff.splitlines())
    for source, target in (
        (CLOSURE / "author/supplemental-evidence.json", "confirm-source-evidence.json"),
        (CLOSURE / "author/native-reading-builder.txt", "confirm-native-reading-builder.txt"),
        (FILES / ("b172-manifest-" + head[:12] + ".json"), "confirm-manifest.json"),
        (FILES / "b172-gates-review-fixes/audit.txt", "confirm-batch-audit.json"),
        (FILES / "b172-gates-review-fixes/meta_scan.txt", "confirm-metadata-scan.txt"),
    ):
        assert source.stat().st_size < 20000, source
        shutil.copyfile(source, PACKET / target)
    common = (
        f"Bounded confirmation of B172 revision {head}, against your original snapshot {STATE['snapshot']}. "
        "Your original complete report is retained in this session. Read ALL confirm-articles-*.txt (the five complete changed cards), "
        "confirm-diff-*.txt (actual teaching diff), and confirm-source-evidence.json. All other initial articles and quiz metadata are unchanged. "
        "Check revised passages and regressions in your assigned facet, including scoped coverage. "
        "Reconcile your original findings and optional observations as resolved, partially resolved, unresolved, withdrawn or optional. "
        "Do not repeat the entire initial review or invent expansion requirements. "
        "No edits, commands, delegation or other reviewer reports. One tool call per response, serially."
    )
    specific = {
        "claude": "No initial defect was established. Check that the five prose edits preserve source boundaries and do not introduce errors. The source-only 拘る explanation now separates こだわる and かかわる and includes the negative sense. It does not assert which reading of the written form is usual. The unillustrated humble-use aside was removed; shape cues were added to 拳; two ambiguous quiz-meta sentences were removed. Your optional 拷 wording point is addressed; other optional expansions are not added.",
        "gpt": "Resolve the two initial consequential evidence gaps. Read EVERY confirm-* file. confirm-manifest.json verifies the exact committed local Git archive's entire runtime manifest, with all changed entries. confirm-native-reading-builder.txt is the actual Android ReadingOptions.build at the named immutable revision: inspect string-level deduplication and final displayed label construction for the 勧める/進める -> すすめる case. No metadata or quiz fields changed in the five prose corrections. Do not equate exact source inspection with a native execution, or local Git archive verification with the future GitHub ZIP and package verification.",
        "grok": "Check all five original findings: 拘 now separates the two native readings and the spelling/sense restriction; 拳 gives meanings and visible shape cues; 拙 removes the unillustrated humble-use aside; 拷 removes the 'supposedly impossible' clause; 据 removes the unanchored excluded-readings sentence. No claim is made that 拘る is usually pronounced こだわる. Optional reused-card expansions remain outside this correction."
    }
    for name in PROFILES:
        write(PACKET / f"{name}-followup-task.txt", common + "\n\n" + specific[name] + "\n")
    inventory = {p.name: {"bytes": p.stat().st_size, "sha256": hashlib.sha256(p.read_bytes()).hexdigest()}
                 for p in sorted(PACKET.glob("confirm-*"))}
    write(PACKET / "confirmation-inventory.json", json.dumps({"snapshot": head, "files": inventory}, indent=1) + "\n")
    print(json.dumps({"snapshot": head, "changedTeachingArticles": len(changed), "confirmationFiles": len(inventory)}))


if __name__ == "__main__":
    {"archive": archive, "packet": packet}[sys.argv[1]]()
