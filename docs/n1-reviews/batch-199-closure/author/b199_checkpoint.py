"""Post a deduplicated B199 checkpoint only after both publication heads are verified."""
import json
import math
import os
import subprocess
from pathlib import Path

F = Path(__file__).parent
repo = "stop-cran/learning-japanese"
read = lambda *args: subprocess.check_output(args).decode().strip()
os.environ["GH_TOKEN"] = read("gh", "auth", "token", "--user", "stop-cran")
assert read("gh", "api", "user", "--jq", ".login") == "stop-cran"
head = read("git", "rev-parse", "HEAD")
assert not read("git", "-c", "core.longpaths=true", "status", "--porcelain")
assert read("git", "ls-remote", "origin", "refs/heads/main").split()[0] == head
ledger = json.loads(Path("docs/n1-sources/batch-199-progress.json").read_bytes())
assert ledger["runtimePublished"]
verified = json.loads((F / ("b199-verified-" + head[:12] + ".json")).read_bytes())
content = ledger["publication"]["commit"]
assert content != head and verified["commit"] == head
subprocess.run(["git", "merge-base", "--is-ancestor", content, head], check=True)
receipt = json.loads(Path(verified["receipt"]).read_bytes())
assert ledger["accounting"]["publishedPendingRecordsWithCards"] == 1018
assert ledger["accounting"]["undelivered"] == 210
assert receipt["verifiedRuntimeHashes"] == 11189
assert receipt["contentVersion"] == "863bba5d5ea68add"
provenance = json.loads(Path("docs/n1-reviews/batch-199-closure/provenance.json").read_bytes())
counts = provenance["responseCounts"]
confirmations = "/".join(str(counts[facet]["confirmation"])
                         for facet in ("correctness", "consistency", "comprehensibility"))
marker = "<!-- n1-b199-publication:" + head + " -->"
body = f"""{marker}
B199 is published: **陣 陪 陳 陵 陶 隆 隷 雅 雌 霊**, fifteen new word articles and thirteen updated retained kanji.

- Content/closure: [{content[:12]}](https://github.com/{repo}/commit/{content}); contributor receipt: [{head[:12]}](https://github.com/{repo}/commit/{head}).
- [Receipt-commit CI](https://github.com/{repo}/actions/runs/{verified['runId']}); [immutable publication evidence](https://github.com/{repo}/tree/{head}/docs/n1-reviews/batch-199-publication); [original reviews, confirmations and reconciliation](https://github.com/{repo}/tree/{head}/docs/n1-reviews/batch-199-closure).
- Every newly pushed commit has a valid GitHub signature attributed to stop-cran. Both publication heads passed exact CI, immutable ZIP and anonymous indexed-package verification; **11,189 runtime hashes** match. ContentVersion `{receipt['contentVersion']}`. The receipt commit changes no runtime content.
- Three actual response-model families reviewed separate facets: Opus correctness, GPT consistency/quiz safety and Gemini comprehensibility, with scoped coverage separate. Same-reviewer confirmations have {confirmations} responses respectively, one tool request per response and no overlap. One initial Opus response overlapped two views: that deviation, its serial reread and erratum remain preserved, not retroactively called compliant. There was no cross-reviewer tool overlap.
- Five underlying required fixes are closed: guard the context-free 陳列–展覧会 exhibition overlap; acknowledge independently attested noun/な-adjective uses of みやび; repair 審 and 器 companion notes; allocate 御's み- in 御霊. The original 陶器 spelling-order criticism was withdrawn after actual dictionary evidence: entry order does not prove frequency. Its neutral rewrite and the 霊 reading qualifications remain optional improvements.
- Correctness confirmation used actual bound source caches: six complete headed dictionary inspections, one complete Kanjipedia page, targeted reading/meaning/formation excerpts for the other nine characters and three formation images. Two unbound variant images were verified by accompanying text only. Full proprietary entries are not published. Consistency confirmation read all fifteen new-target label projections: 1,893 distinct rows representing 5,874 target-label relations, plus all ten new kanji choice sets. These are bounded source/selector checks, not exhaustive old-corpus or custom-pool certification.
- All21 reading dispositions remain (15 selected/six recognition-only);15 offered keys are card-qualified, not globally unique kana. All28 required reciprocal mappings remain. The actual one-edge correction removes the three partial-pool co-presence witnesses and adds no newly modeled or sampled labels; broader proofs cover42 word and103 kanji direct pairs. Co-presence is not a wrong-answer count.
- Fresh corrected desktop/mobile pages and reading-table right edges were inspected by the writer and original comprehension reviewer. This is GFM/headless Edge evidence, not Android/phone/native-font/touch or native-speaker acceptance.
- Raw legacy lint remains **27 errors/29 warnings**, and `reading_options` remains red on three candidate-superset cases; bounded reconciliations are retained. The source-audit failure before recording four retained edits, strict bibliography-title findings and inherited whole-file 審 readability failure are preserved with separate corrected/contextual evidence, not relabeled green.

Frozen additions delivered: **1,018/1,228 =1,012 N1 +6 retained N2**. **210 remain:15 Joyo +195 name-use**; four pre-existing source members and 妖 are separate. No new priority exception. The overall mission is unfinished.

Next, at this accepted clean boundary: the separate #73 `typing_hint` validator/docs/deck repair against the accepted [stop-cran/kanji-cards-android#153](https://github.com/stop-cran/kanji-cards-android/issues/153) contract and exact app-content checks, then remaining N1 batches. Rejected shared-tag commits stay private. Font work in [stop-cran/kanji-cards-android#147](https://github.com/stop-cran/kanji-cards-android/issues/147) remains after final N1 coverage.
"""
draft = F / ("b199-checkpoint-" + head[:12] + ".md")
if draft.exists():
    assert draft.read_text("utf-8") == body
else:
    draft.write_text(body, "utf-8", newline="\n")
issue = json.loads(read("gh", "api", f"repos/{repo}/issues/60"))
last = max(1, math.ceil(issue["comments"] / 100))
comments = []
for page in range(max(1, last - 1), last + 1):
    comments.extend(json.loads(read("gh", "api",
        f"repos/{repo}/issues/60/comments?per_page=100&page={page}")))
found = [comment for comment in comments if marker in comment["body"]]
assert len(found) <= 1
pending = F / ("b199-comment-pending-" + head[:12] + ".json")
if found:
    result = found[0]
else:
    assert not pending.exists(), "Uncertain prior post: inspect live comments before retrying."
    pending.write_text(json.dumps({"commit": head, "marker": marker}), "utf-8")
    result = json.loads(read("gh", "api", f"repos/{repo}/issues/60/comments", "-f", "body=" + body))
assert result["user"]["login"] == "stop-cran" and result["body"] == body
record = {"commit": head, "commentId": result["id"], "url": result["html_url"],
          "account": result["user"]["login"]}
(F / ("b199-checkpoint-" + head[:12] + ".json")).write_text(
    json.dumps(record, indent=2) + "\n", "utf-8")
print(json.dumps(record))
