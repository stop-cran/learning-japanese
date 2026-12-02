"""Prepare B187's issue checkpoint only from verified immutable deliveries."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b182_checkpoint.py").read_text("utf-8")
source = source[:source.index('body = f"""')]
source = source.replace("b182", "b187").replace("B182", "B187").replace("batch-182", "batch-187")
source = source.replace("(1228, 848, 380)", "(1228, 898, 330)")
source = source.replace("(185, 195)", "(135, 195)")
source = source.replace("10575", "10766").replace("10576", "10767")
exec(compile(source, str(files / "b187-checkpoint-binding.py"), "exec"))
preserved = json.loads(
    (root / "docs/n1-reviews/batch-187-closure/author/b187-integration-evidence.json").read_bytes()
)["reviewedPaths"]
assert not git("diff", "--name-only", ledger["reviewedSnapshot"], head,
               "--", "manifest.json", *preserved)
acceptance = json.loads(
    (root / "docs/n1-reviews/batch-187-closure/author/b187-acceptance.json").read_bytes()
)
assert acceptance["actionableUnresolved"] == []
assert acceptance["acceptedReviewers"] == ["claude", "gpt", "grok"]
body = f"""## B187 published and verified

Delivered **羅 翁 耐 聖 聴 肖 肝 肢 肥 肪**, twenty new word articles and ten stroke files, with 21 reused-article changes.

- Content: [`{content}`](https://github.com/{repo}/commit/{content}), [exact CI {runs[content]['databaseId']}]({runs[content]['url']}).
- Durable receipt: [`{head}`](https://github.com/{repo}/commit/{head}), [exact CI {runs[head]['databaseId']}]({runs[head]['url']}).
- Both are owner-signed, GitHub-verified, fast-forward pushes as `stop-cran`; each exact SHA passed CI, immutable ZIP name/runtime-hash comparison and post-upload public-package verification.
- **898/1,228 frozen additions delivered = 892 N1 + six preserved N2; 330 absent = {joyo} Joyo + {names} name-use.** Four baseline members and 妖 remain separate. The overall assignment is not complete.

The [closure and reconciliation](https://github.com/{repo}/tree/{head}/docs/n1-reviews/batch-187-closure) retain three blind initial reviews and three original-reviewer confirmations. Verified request/dispatch/response families are **Claude Sonnet 5.5** (correctness), **GPT-6.2 Sol** (consistency/quiz safety) and **Grok 4.7** (comprehensibility), each with separate scoped coverage. All 30 new articles returned fully in each initial review. Each confirmation received all 24 common payloads, including current articles and all 244 full dictionary families; GPT received all 69 confirmation payloads and the unfiltered meaning labels. All reviewer processes and tool requests were serial. Initial failed calls (Claude 1, GPT 21, Grok 2) remain preserved; denied requests were not retried. Exact hashes and returned ranges establish evidence delivery, not comprehension or native acceptance.

Two direct meaning guards address actually sampled alternatives: **肝/臍** and **肝心/主要**. Complete pinned comparison families support overlapping displayed English meanings, not unrestricted Japanese synonymy or transitive exclusion groups. An exact initial/current regression covers four directions, 800 full-pool and 800 partial-pool draws with zero corrected forbidden hits; sparse fixtures retain two wrong choices rather than restore excluded answers.

Other corrections remove the rare qualifier from ordinary **太る** (only **肥る** is rare), distinguish **試聴** as another word with the same reading, restore practical **聞く** examples and qualify official **聴く** questioning, add the anatomical/formal cue for **四肢**, broaden **経典** beyond Buddhist scriptures, and replace editorial jargon with recognition/practice guidance. **肥** now distinguishes the grouping stem **こ** from the retained raw row **こ.える** and queued/displayed answer **こえる**; its selected rows and queue count did not change.

**耐震工事** has no exact headword in the inspected pin. It is now explicitly taught as the productive combination 耐震 + 工事; the school sentence remains author-written, not a quotation or externally attested sentence, and no absolute engineering guarantee is claimed. Kanjipedia-only observations remain author-attributed; independent reviewer retrieval was unavailable. The 羅 standard-reading field is ラ, with additional outside-table readings separately recorded, not a claim that the complete entry has no other readings. The original reports and their limitations are preserved.

The batch has **244 complete inspected pinned families, 25 frozen reading rows, 16 selected rows, 14 distinct card-scoped offered keys and 41 reciprocal mappings** (23 support + 18 supplementary). Alternate-spelling reuses **たえる/耐える、聞く/聴く、太る/肥る** preserve original identities, levels, primary readings and kanji arrays. Search-only **聴す** remains recognition-only, not a support mapping. No new word has a guessed JLPT level.

Corrected evidence covers 29 word pairs (11,600 full-pool and 5,800 partial-pool draws), 20 word-reading targets (2,000 draws bound to all 5,579 word files), 47 full label targets (4,700 samples and 1,888 indexed word/title records), 39 kanji pairs and 22 reverse reading checks. No new collision was found in the bounded current or reverse cases. Raw reading options report zero problems; exact exposure separately retains six latent collisions and two additional name-only one-holder cases, not certification of arbitrary future pools.

Structural validation, exact-base audit, manifest, quiz safety and package checks passed. **Eleven inherited lint errors and 64 warnings remain: 62 inherited plus two source-verified alternate-array warnings on 耐 and 聴.** The exact base had 11 errors and 69 warnings. The current auditor verifies those alternate spellings and selected senses without changing primary arrays or suppressing the legacy output. The intermediate failure after changing the literal source-only row marker is preserved; restoring that required marker retained the plain-English teaching. The first delta adapter's stale batch reference stopped at its assertion and was corrected before the successful regression. All {len(captures['files'])} captured evidence files were staged byte-for-byte; newly authored records passed the whitespace check.

Manifest **`{receipt['contentVersion']}`** has **{receipt['verifiedRuntimeHashes']:,} verified runtime hashes**. Four indexed packages contain {packages['files']:,} files including the manifest, totaling {packages['compressedBytes']:,} compressed bytes. The immutable receipt ZIP is {receipt['compressedBytes']:,} compressed / {receipt['retainedBytes']:,} retained bytes. Legacy warnings: `{warnings}`, informational under the December-1 owner decision; package/per-file/task-media/export-safety limits remain hard. [Publication evidence](https://github.com/{repo}/tree/{head}/docs/n1-reviews/batch-187-publication) and the [ledger](https://github.com/{repo}/blob/{head}/docs/n1-sources/batch-187-progress.json) are committed.

No native-speaker, phone, native-selector, arbitrary-pool or whole-set Android acceptance is claimed. No new checked rare Han occurs in these 30 articles. The user-directed font additions in [stop-cran/kanji-cards-android#147](https://github.com/stop-cran/kanji-cards-android/issues/147) follow all N1 authoring and final reconciliation, rather than rewriting the cards. Continuing sequentially with B188 after this verified checkpoint.
"""
out = files / "b187-issue-checkpoint.md"
assert not out.exists()
out.write_text(body, "utf-8", newline="\n")
print(json.dumps({"content": content, "receipt": head, "delivered": len(delivered),
                  "absent": len(absent), "joyoAbsent": joyo, "nameUseAbsent": names,
                  "checkpoint": str(out)}))
