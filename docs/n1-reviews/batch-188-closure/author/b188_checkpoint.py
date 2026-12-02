"""Prepare B188's issue checkpoint only from verified exact-commit delivery."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b182_checkpoint.py").read_text("utf-8")
source = source[:source.index('body = f"""')]
source = source.replace("b182", "b188").replace("B182", "B188").replace("batch-182", "batch-188")
source = source.replace("(1228, 848, 380)", "(1228, 908, 320)")
source = source.replace("(185, 195)", "(125, 195)")
source = source.replace("10575", "10806").replace("10576", "10807")
source = source.replace('len(closure["reports"]) == 6', 'len(closure["reports"]) == 7')
before = ('assert all(row["maxConcurrentToolCalls"] == row["maxToolRequestsPerResponse"] == 1\n'
          '           for row in closure["reports"])')
assert source.count(before) == 1
source = source.replace(before, '''
for row in closure["reports"]:
    expected = 0 if row["stage"] == "coverage" else (2 if row["stage"] == "initial" and row["responseModel"] == "claude-sonnet-5.5" else 1)
    assert row["maxConcurrentToolCalls"] == row["maxToolRequestsPerResponse"] == expected
    assert row["serialityCompliant"] == (expected <= 1)
''')
exec(compile(source, str(files / "b188-checkpoint-binding.py"), "exec"))
preserved = json.loads(
    (root / "docs/n1-reviews/batch-188-closure/author/b188-integration-evidence.json").read_bytes()
)["reviewedPaths"]
assert not git("diff", "--name-only", ledger["reviewedSnapshot"], head,
               "--", "manifest.json", *preserved)
acceptance = json.loads(
    (root / "docs/n1-reviews/batch-188-closure/author/b188-acceptance.json").read_bytes())
assert acceptance["actionableUnresolved"] == []
assert acceptance["acceptedReviewers"] == ["claude", "gpt", "grok"]
body = f"""## B188 published and verified

Delivered **肺 胆 胎 胞 胴 脅 脚 腸 膜 舗**, twenty new word articles and ten stroke files, with 19 reused-article changes.

- Content: [`{content}`](https://github.com/{repo}/commit/{content}), [exact CI {runs[content]['databaseId']}]({runs[content]['url']}).
- Durable receipt: [`{head}`](https://github.com/{repo}/commit/{head}), [exact CI {runs[head]['databaseId']}]({runs[head]['url']}).
- Both are owner-signed, GitHub-verified, fast-forward pushes as `stop-cran`; each exact SHA passed CI, immutable ZIP name/runtime-hash comparison and post-upload public-package verification.
- **908/1,228 frozen additions delivered = 902 N1 + six preserved N2; 320 absent = {joyo} Joyo + {names} name-use.** Four baseline members and 妖 remain separate. The overall assignment is not complete.

The [closure and reconciliation](https://github.com/{repo}/tree/{head}/docs/n1-reviews/batch-188-closure) preserve three blind initial reports, three original-reviewer confirmations and one non-evidentiary coverage attempt. Verified request/dispatch/response families are **Claude Sonnet 5.5** (correctness), **GPT-6.2 Sol** (consistency/quiz safety) and **Grok 4.7** (comprehensibility), each with separate scoped coverage. All 30 new articles returned fully in each initial review. **One initial Claude response issued two concurrent reads and remains noncompliant.** Its confirmation is a complete serial correctness replay, not a diff-only check. All other tool traces and all reviewer process intervals are serial. Each confirmation returned all 25 common payloads, including current articles and all 244 full dictionary families. **GPT returned72 of73 payloads, including all unfiltered labels.** A mistaken outside-packet path was denied; the bounded completion attempt made no tool calls and added no evidence. The strict73-file delivery gate remains failed for one unread derived pair checklist. Both complete mapping lists were read, and a fresh author audit verifies all39 reciprocal pairs and exact set equality. This redundant-extract limit is disclosed, not relabeled a complete read or independent linguistic review. Claude's broad “every confirm-*” wording is bounded by its25-file trace. Original failures and reports remain preserved; no denied request was retried and no permission was expanded. Hashes and returned ranges establish evidence delivery, not comprehension or native acceptance.

The direct **胴/額** safeguard addresses a sampled English “frame” alternative: full pinned 1454010 sense3 (drum frame) and1207500 sense1 (picture frame) support the label ambiguity, not Japanese synonymy. The actual initial/current regression checks both directions,400 full-pool and400 partial-pool draws with zero corrected forbidden hits; sparse fixtures retain fewer wrong choices rather than restore the excluded answer.

Other corrections remove implied compliance from **脅す**'s passive example; add a short cited person-intimidation clause from the actual Daijisen **おびやかす** entry to contrast with endangering; illustrate **胆**'s organ sense with **胆のう/たんのう** while separating courage and recognition-only branches; simplify **脚/腸** reading guidance; and align **行**'s アン summary with nonreligious tours. Eight missing comparison links and bounded optional wording were fixed. Character-source observations remain attributed author evidence, not successful independent web retrieval.

**細胞** remains recognition text, not a runtime word quiz: its valid alternate **さいほう** was generated as a wrong answer to **さいぼう**. The original unreviewed 21-word draft is preserved, and its solely dependent 細 backlink was restored to baseline. This is a selector limitation, not rarity, missing dictionary recognition or dropped kanji coverage. **膜** and **舗** retain the tested corrected distractors. Raw reading-options still exits1 for a static 膜/ばく over-approximation: the legacy analysis adds fallback tiers even after curated choices fill the slots. Exact modeled reachability covers six pools and22 one-holder cases, plus600 samples; raw failure remains visible. Exposure has zero production/Starter/non-name one-holder hits, ten latent collisions and no additional name-only one-holder cases. These are bounded ports, not arbitrary-pool or native certification.

The batch has **244 complete inspected pinned families,19 frozen reading rows,16 selected rows,15 card-scoped offered keys and39 reciprocal mappings** (23 support +16 supplementary). Alternate reuses **胆/きも→肝、脅かす/おどかす→おどかす、脚/あし→足** preserve primary identities, readings, levels and arrays. No new word has a guessed JLPT level. Current evidence covers39 word pairs (15,600 full and7,800 partial draws),20 word-reading targets (2,000 draws bound to all5,599 word files),46 complete label targets (4,600 draws;2,721 distinct word/title labels),34 kanji pairs and six reverse reading cases, with no new tested reverse collision.

Structural validation, exact-base audit, manifest, quiz safety and hard package checks passed. **The exact base has five lint errors and72 warnings; the reused draft retains those errors and69 warnings, plus three verified alternate-array warnings on new cards, for a raw combined5/72.** Missing-Metadata warnings on店,行 and足 were removed. The original source wording conflated remaining and base counts; a separate signed source-only correction and37 preserved partial packet files record the discovery. The exact auditor also caught an unrecorded 肝 EOF change; restoring its original newline fixed the mismatch. All {len(captures['files'])} captured evidence files were staged byte-for-byte; newly authored records passed the whitespace check.

Manifest **`{receipt['contentVersion']}`** has **{receipt['verifiedRuntimeHashes']:,} verified runtime hashes**. Four indexed packages contain {packages['files']:,} files including the manifest, totaling {packages['compressedBytes']:,} compressed bytes. The immutable receipt ZIP is {receipt['compressedBytes']:,} compressed / {receipt['retainedBytes']:,} retained bytes. Legacy warnings: `{warnings}`, informational under the December-1 owner decision; package/per-file/task-media/export-safety limits remain hard. [Publication evidence](https://github.com/{repo}/tree/{head}/docs/n1-reviews/batch-188-publication) and the [ledger](https://github.com/{repo}/blob/{head}/docs/n1-sources/batch-188-progress.json) are committed.

No native-speaker, phone, native-selector, arbitrary-pool or whole-set Android acceptance is claimed. No new checked rare Han occurs in these30 articles. Owner-directed font additions in [stop-cran/kanji-cards-android#147](https://github.com/stop-cran/kanji-cards-android/issues/147) follow all N1 authoring and final reconciliation, rather than rewriting the cards. Continuing sequentially with B189 after this verified checkpoint.
"""
out = files / "b188-issue-checkpoint.md"
assert not out.exists()
out.write_text(body, "utf-8", newline="\n")
print(json.dumps({"content": content, "receipt": head, "delivered": len(delivered),
                  "absent": len(absent), "joyoAbsent": joyo, "nameUseAbsent": names,
                  "checkpoint": str(out)}))
