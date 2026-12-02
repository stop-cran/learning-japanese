"""Prepare B182's issue checkpoint only from verified immutable delivery."""
import json
import os
import subprocess
from pathlib import Path

root = Path.cwd()
files = Path(__file__).parent
repo = "stop-cran/learning-japanese"


def read(*args):
    return subprocess.check_output(args, cwd=root).decode("utf-8").strip()


def git(*args):
    return read("git", "-c", "core.longpaths=true", "-c", "core.quotepath=false", *args)


os.environ["GH_TOKEN"] = read("gh", "auth", "token", "--user", "stop-cran")
assert read("gh", "api", "user", "--jq", ".login") == "stop-cran"
head = git("rev-parse", "HEAD")
assert not git("status", "--porcelain")
assert head == git("rev-parse", "origin/main") == git("ls-remote", "origin", "refs/heads/main").split()[0]
ledger = json.loads((root / "docs/n1-sources/batch-182-progress.json").read_bytes())
assert ledger["runtimePublished"] and not ledger["accounting"]["overallN1TaskComplete"]
content = ledger["publication"]["commit"]
assert content != head
receipts, runs = {}, {}
for commit in (content, head):
    record = json.loads((files / f"b182-verified-{commit[:12]}.json").read_bytes())
    receipt = json.loads(Path(record["receipt"]).read_bytes())
    assert record["commit"] == receipt["commit"] == commit
    assert receipt["packages"]["verifiedPublicDownload"] and receipt["packages"]["verifiedAfterUpload"]
    assert receipt["allPublishingBudgetsPassed"]
    receipts[commit] = receipt
    run = json.loads(read("gh", "run", "view", record["runId"], "--repo", repo,
                          "--json", "databaseId,headSha,conclusion,url"))
    assert run["headSha"] == commit and run["conclusion"] == "success"
    runs[commit] = run
assert receipts[content]["manifestSha256"] == receipts[head]["manifestSha256"]
source = json.loads((root / "docs/n1-sources/source-index.json").read_bytes())
pending = [row for row in source if row["statusAtFreeze"] == "pending"]
tree = set(git("ls-tree", "-r", "--name-only", head).splitlines())
delivered = [row for row in pending if row["article"] in tree]
absent = [row for row in pending if row["article"] not in tree]
assert (len(pending), len(delivered), len(absent)) == (1228, 848, 380)
joyo = sum(int(row["metadata"]["grade"]) <= 8 for row in absent)
names = len(absent) - joyo
assert (joyo, names) == (185, 195)
receipt = receipts[head]
packages = receipt["packages"]["packageSummary"]
assert receipt["verifiedRuntimeHashes"] == 10575 and packages["files"] == 10576
closure = json.loads((root / "docs/n1-reviews/batch-182-closure/provenance.json").read_bytes())
assert len(closure["reports"]) == 6
assert all(row["maxConcurrentToolCalls"] == row["maxToolRequestsPerResponse"] == 1
           for row in closure["reports"])
captures = json.loads((root / "docs/n1-reviews/batch-182-closure/capture-inventory.json").read_bytes())
warnings = json.dumps(receipt["legacyZipWarnings"], ensure_ascii=False)
body = f"""## B182 published and verified

Delivered **班 瑠 璃 甲 疎 疫 疾 痘 痢 痴**, fifteen new word articles and ten stroke files, with twenty-two reused-article changes.

- Content: [`{content}`](https://github.com/{repo}/commit/{content}), [exact CI {runs[content]['databaseId']}]({runs[content]['url']}).
- Durable receipt: [`{head}`](https://github.com/{repo}/commit/{head}), [exact CI {runs[head]['databaseId']}]({runs[head]['url']}).
- Both are owner-signed, GitHub-verified, fast-forward pushes to `main` as `stop-cran`. Each exact SHA passed CI, immutable ZIP name/runtime-hash comparison and post-upload public-package verification.
- **848/1,228 frozen additions delivered = 842 N1 + six preserved N2; 380 absent = {joyo} Joyo + {names} name-use.** Fresh tree/source accounting agrees with the receipt. Four baseline members and 妖 remain separate; the overall assignment is not complete.

Six reports comprise three blind initial reviews and three original-reviewer confirmations. Actual request/dispatch/response families agree: **Claude Sonnet 5.5** correctness, **GPT-6.2 Sol** consistency/quiz safety, **Grok 4.7** comprehensibility; all include separate scoped coverage. All 25 new articles were returned fully to each initial reviewer. All reviewer processes and tool requests were serial. Initial failed calls (Claude 3, GPT 20, Grok 6), original reports, optional suggestions and supplied-source limitations are retained in the [closure and reconciliation](https://github.com/{repo}/tree/{head}/docs/n1-reviews/batch-182-closure).

Review repairs add direct **瑠璃/紺** and **疫病/天然痘** meaning guards, without asserting dictionary synonymy. The **音痴** quiz label is now musical **tone-deafness**; general field-ineptness remains qualified as compound-ending use. 音痴/稚拙 still draws as a pair, with distinct musical/general-skill labels; the remedy is not a reachability claim. Other changes simplify source-only rows for recognition, add the 然/ネン example, correct comparison IDs and navigation, and replace an unverified 装甲 relative-clause illustration with dictionary-supported 装甲する.

The initial word-reading proof header incorrectly named the base commit despite using draft targets. That original is preserved. Its replacement runs on the clean reviewed candidate, separates base/candidate and binds **all 5,488 word files** to the exact candidate manifest: 15 targets, 1,500 draws, no problems. The focused actual-initial meaning proof has 1,200 full-pool and 800 partial-pool draws; the all-24-pair counterfactual is separate (9,600 full / 4,800 partial). All 1,624 distinct modeled-tier labels were supplied without semantic filtering for confirmation. Conservative tiers and samples do not certify every future pool.

Author checks also retain the three-state **日/ニチ → ち** repair: JMdict records colloquial day readings んち/ち; adding existing visual comparison 目 prevents the newly exposed Starter+痴 fallback without changing readings. The pre-render standalone 班 draft was retired after its suffix ぱん, recorded in sense information, exposed a word-reading inventory gap. Original drafts/proofs are preserved, not reclassified as passed. Current new-target and reverse checks report no new non-name collisions; the 塁/る reverse case is explicitly nanori-only.

The batch has **160 complete inspected pinned families, 21 frozen reading rows, 12 card-scoped offered readings (11 global normalized strings) and 36 reciprocal support pairs**. No canonical identity/reading/level was changed and no new word JLPT level was guessed. **璃 remains 15 strokes in frozen metadata and animation versus 14 in the inspected Kanjipedia entry**; the difference is disclosed, its cause unresolved. Source-only rows retain recognition teaching without audit jargon.

Validation, exact-base audit, manifest, reading/quiz gates and package checks passed. **19 inherited lint errors and 95 inherited warnings remain**; only the existing 然/ネン missing-row error was removed, and new-article lint is clean. The final two link/citation-only edits preserve every selector input: earlier all-pair/kanji/reverse samples carry forward by equality, not as fresh execution. Word-reading and focused meaning cases were rerun on the final candidate. All {len(captures['files'])} captured evidence files were staged byte-for-byte; newly authored records passed the whitespace check.

Manifest **`{receipt['contentVersion']}`** has **{receipt['verifiedRuntimeHashes']:,} verified runtime hashes**. Four indexed packages contain {packages['files']:,} files including the manifest, totaling {packages['compressedBytes']:,} compressed bytes. The immutable receipt ZIP is {receipt['compressedBytes']:,} compressed / {receipt['retainedBytes']:,} retained bytes. Legacy warnings: `{warnings}`, informational under the December-1 owner policy; package/per-file/task-media/export-safety limits remain hard. [Publication evidence](https://github.com/{repo}/tree/{head}/docs/n1-reviews/batch-182-publication) and [ledger](https://github.com/{repo}/blob/{head}/docs/n1-sources/batch-182-progress.json) are committed.

No native-speaker, phone, native-selector or whole-set Android acceptance is claimed. [stop-cran/kanji-cards-android#147](https://github.com/stop-cran/kanji-cards-android/issues/147) remains a separate compatibility limit. Continuing with B183 after this verified checkpoint.
"""
out = files / "b182-issue-checkpoint.md"
assert not out.exists()
out.write_text(body, "utf-8", newline="\n")
print(json.dumps({"content": content, "receipt": head, "delivered": len(delivered),
                  "absent": len(absent), "joyoAbsent": joyo, "nameUseAbsent": names,
                  "checkpoint": str(out)}))
