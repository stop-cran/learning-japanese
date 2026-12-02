"""Prepare B189's issue checkpoint only from verified exact-commit delivery."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b182_checkpoint.py").read_text("utf-8")
source = source[:source.index('body = f"""')]
source = source.replace("b182", "b189").replace("B182", "B189").replace("batch-182", "batch-189")
source = source.replace("(1228, 848, 380)", "(1228, 918, 310)")
source = source.replace("(185, 195)", "(115, 195)")
source = source.replace("10575", "10842").replace("10576", "10843")
source = source.replace('len(closure["reports"]) == 6', 'len(closure["reports"]) == 7')
before = ('assert all(row["maxConcurrentToolCalls"] == row["maxToolRequestsPerResponse"] == 1\n'
          '           for row in closure["reports"])')
assert source.count(before) == 1
source = source.replace(before, '''
for row in closure["reports"]:
    expected = 2 if row["stage"] == "initial" and row["responseModel"] == "claude-sonnet-5.5" else 1
    assert row["maxConcurrentToolCalls"] == row["maxToolRequestsPerResponse"] == expected
    assert row["serialityCompliant"] == (expected == 1)
''')
exec(compile(source, str(files / "b189-checkpoint-binding.py"), "exec"))
preserved = json.loads(
    (root / "docs/n1-reviews/batch-189-closure/author/b189-integration-evidence.json").read_bytes()
)["reviewedPaths"]
assert not git("diff", "--name-only", ledger["reviewedSnapshot"], head,
               "--", "manifest.json", *preserved)
acceptance = json.loads(
    (root / "docs/n1-reviews/batch-189-closure/author/b189-acceptance.json").read_bytes())
assert acceptance["actionableUnresolved"] == []
assert acceptance["acceptedReviewers"] == ["claude", "gpt", "grok"]
body = f"""## B189 published and verified

Delivered **舶 艇 艦 芳 茎 菌 薪 薫 藍 藤**, sixteen new word articles and ten stroke files, with eleven reused-article changes.

- Content: [`{content}`](https://github.com/{repo}/commit/{content}), [exact CI {runs[content]['databaseId']}]({runs[content]['url']}).
- Durable receipt: [`{head}`](https://github.com/{repo}/commit/{head}), [exact CI {runs[head]['databaseId']}]({runs[head]['url']}).
- Both are owner-signed, GitHub-verified, fast-forward pushes as `stop-cran`; each exact SHA passed CI, immutable ZIP name/runtime-hash comparison and post-upload public-package verification.
- **918/1,228 frozen additions delivered = 912 N1 + six preserved N2; 310 absent = {joyo} Joyo + {names} name-use.** Four baseline members and 妖 remain separate. The overall assignment is not complete.

The [closure and reconciliation](https://github.com/{repo}/tree/{head}/docs/n1-reviews/batch-189-closure) preserve three blind initial reports, three original-reviewer confirmations and one source-coverage addendum. Verified request/dispatch/response families are **Claude Sonnet 5.5** (correctness), **GPT-6.2 Sol** (consistency/quiz safety) and **Grok 4.7** (comprehensibility), each with separate scoped coverage. Every initial review returned all26 new articles. One initial Claude response issued two concurrent reads and remains noncompliant; its confirmation is a complete serial correctness replay. All other tool traces and all process intervals are serial. Claude returned all21 common payloads, and GPT all69 confirmation payloads. Grok returned20 of21, then completed the skipped middle of one family file through a bounded full-file addendum: the union is21, not a fresh21-file pass. All211 families are supplied in that verified scope. Original unsuccessful calls remain preserved. One initial GPT mistaken parent path was denied twice without returning resource content; earlier blanket no-retry wording is corrected. No denied URL was retried and no permission expanded. Hashes/ranges establish delivery, not comprehension or native approval.

Before initial review, new **艇** made valid **態/てい** reachable as a wrong choice in a Starter-plus-holder pool. The recorded replacement trio **月/北/小** prevents it in the inspected cases while retaining 態's original comparison prose, frozen readings, curation and six meaning exclusions. The original53-path draft and rejected six-choice intermediate are preserved; the current auditor's exactly-three replacement contract was not weakened.

Review corrections clarify **茎/なかご** versus **中心/ちゅうしん**, link **最近** and **香水**, explain overlapping **まき/たきぎ** uses without dictionary jargon, and parse **風薫る五月** as a seasonal noun phrase. **芳しい/かんばしい** now uses one short attributed Kanjipedia fragrance model, not an unsupported rarity/frequency claim. Full2464550 verifies the usually-kana **つづらふじ** plant sense separately from conflict **かっとう**; it was already supplied but not located initially. Optional refinements stay within actual source senses. All thirteen corrected article headers are unchanged; no selector inputs, support identity, membership or reciprocal mapping changed during review correction.

The batch has **211 complete inspected pinned families,19 frozen reading rows,13 selected rows/keys and29 reciprocal mappings**. **薫風** is an explicit untagged fallback after the pinned inventory found no qualifying non-search-only 薫 spelling. **薫る→香る** retains the primary `[香]` array; rare **薫り→香り** is a separate recognition-only qualification. Source-only readings, including unverified non-name examples for **茎/キョウ** and **藤/ドウ**, remain explicit. No JLPT level is guessed for new words.

Bounded evidence covers33 word pairs (13,200 full/6,600 partial draws),16 word-reading targets (1,600 draws;5,615 manifest-bound word files),39 unfiltered label targets (3,900 draws;3,668 distinct labels),26 kanji pairs and eight reverse reading checks. No new tested non-name reverse collision remains; new **蒔/まき** and **鮎/あい** exposures are explicitly name-only. Raw reading options has zero problems. These are Python ports and bounded pools, not native or arbitrary-pool certification.

Structural validation, exact-base audit, manifest and hard package checks passed. **Raw legacy lint remains20 errors/40 warnings:**18 obsolete fixed-structure/optional-phonetic schema diagnostics, one verified alternate-array warning, and2 errors/39 warnings retained from the exact base. The base had2 errors/43 warnings; added references resolve four warnings on来,船,風,類. The first confirmation build's wrong39-base assertion stopped before review; its33 partial outputs are preserved. The final gate checks all21 common payloads, including external/frozen records. All {len(captures['files'])} captured evidence files were staged byte-for-byte.

Manifest **`{receipt['contentVersion']}`** has **{receipt['verifiedRuntimeHashes']:,} verified runtime hashes**. Four indexed packages contain {packages['files']:,} files including the manifest, totaling {packages['compressedBytes']:,} compressed bytes. Receipt ZIP: {receipt['compressedBytes']:,} compressed / {receipt['retainedBytes']:,} retained bytes. Legacy warnings: `{warnings}`, informational under the December-1 owner decision; package/per-file/task-media/export-safety limits remain hard. [Publication evidence](https://github.com/{repo}/tree/{head}/docs/n1-reviews/batch-189-publication) and the [ledger](https://github.com/{repo}/blob/{head}/docs/n1-sources/batch-189-progress.json) are committed.

No native-speaker, phone or whole-set Android acceptance is claimed. No new checked rare Han occurs in these26 articles. Owner-directed font additions in [stop-cran/kanji-cards-android#147](https://github.com/stop-cran/kanji-cards-android/issues/147) follow all N1 authoring and final reconciliation. Continue sequentially with B190 only after this verified checkpoint.
"""
out = files / "b189-issue-checkpoint.md"
assert not out.exists()
out.write_text(body, "utf-8", newline="\n")
print(json.dumps({"content": content, "receipt": head, "delivered": len(delivered),
                  "absent": len(absent), "joyoAbsent": joyo, "nameUseAbsent": names,
                  "checkpoint": str(out)}))
