B219 issue-#60 checkpoint v2 — consistency confirmation

Overall verdict: CLEAN. All four of my first-round suggestions are resolved. No new required finding or regression introduced by the edits. This confirms the comment's consistency against the specified evidence, not permission to post.

Per-changed-claim verdict (01-draft.md lines)

| Line | Revised claim | Verdict and evidence |
|---|---|---|
| 5 | 燿 hold: only entry containing it in the pinned dictionary; 黒燿石 obsidian/search-only; newspaper-frequency tags on 黒曜石 | CLEAN. I directly read the complete immutable pinned excerpt entry 1288210: 黒燿石 has search-only kanji form, 黒曜石 has written news2/nf46, the reading also has news2/nf46, and the English gloss is obsidian. Thus the sentence correctly identifies where the written priority belongs without denying separate reading priority. The published full-source scan record lists exactly [1288210] for 燿 over 219,335 scanned entries. I verified the excerpt and scan record, not a fresh exhaustive scan of the full gzip. “In the pinned dictionary” appropriately bounds the claim. |
| 7 | 以来's visible suffix label cues attachment after a starting point, illustrated by 卒業以来; 爾来 does not attach that way | CLEAN. 04.findings.irai-suffix-boundary agrees. Fresh immutable words/以来.md at 4ebe2623 has title “since; ever since”, tags [time, suffix, continuity], explicitly gives 卒業以来 “since graduation” and the matching translated example. It also notes standalone adverbial use; v2 does not deny that use or claim a universal ban on semantic overlap. The explanation is about this suffix-cued prompt, not all uses of 以来. Directed 以後/以降 acceptance and reverse rejection remain accurately unchanged. |
| 9 | “Android core importer” read released content packages | CLEAN. 02.content.providedPackagesAndroidCore binds the released commit, manifest, package index/four archives and core test outcome, with 2,110 kanji/5,873 words/zero problems. The more precise label avoids suggesting Room or a handset run. Other delivery numbers, SHAs and URLs remain unchanged and consistent. |
| 11 | No publication-blocking defect remained in the bounded review scope | CLEAN. Accurately distinguishes scoped publication disposition from the unresolved general custom-source defect; consistent with 04's reconciled CLEAN table and explicit nonblocking dei-protection residual. It no longer implies the underlying defect ceased to exist. |
| 11 | Linked PR #80 changed no kanji/word/stroke file; reviews not repeated | CLEAN. Link is the correct https://github.com/stop-cran/learning-japanese/pull/80. No broadened review claim. First-round immutable path/tree verification stands; these evidence files are byte-identical. |
| 11 | “Older lint script” still reports eleven errors and twenty-nine warnings | CLEAN. Same supported counts and seven-plus-four error breakdown as v1/04; no claim that legacy lint passed. |
| 11 | Two-card 爾+泥 wrong でい; full/N1-inclusive/Starter-plus-both safety; at least seven safe wrong readings precede it | CLEAN. Exact deck list matches 04's dei-protection decision. Eleven safe keys for full/N1-inclusive and seven for Starter-plus-both support the conservative common lower bound “at least seven”; optional 両/爽 donors only increase Starter counts to eight/eight/nine. This is safe-choice ordering, not seven options displayed on one four-choice question. The sentence says “before it would reach” and separately reports no occurrence in the trials, preserving that distinction. |
| 11 | Bound restricted to tested version/current content/four choices, not arbitrary custom decks/future content; older 九+句 exposes real く | CLEAN. The named Starter case supplies the mandatory Starter condition; the following sentence supplies version/content/choice and custom/future limits. The 九 witness remains explicitly inherited and unrepaired, consistent with 04. No new universal quiz-safety, handset or font claim. |

First-round optional suggestions

1. 以来 suffix cue and rejection rationale — RESOLVED, including a concrete published example.
2. Publication-blocking wording and explicit stocked-choice boundary — RESOLVED; both changes are present and preserve the genuine residual.
3. 燿 pinned-entry/family wording — RESOLVED; now bounded to the pinned dictionary and accurately names search-only spelling and priority placement.
4. PR #80 link and Android core importer terminology — RESOLVED; both present.

Findings: none. Consequently no severity/line/remedy entry is required. No additional optional wording change requested. The rewritten quiz explanation removes “pool/stocked pools” without changing the technical acceptance boundary.

Fresh evidence/binding verification

Read every file in <writer-files>\b219-checkpoint-v2-review-4ebe262370b9\ in full: 01-draft.md, 02-delivery.json, 03-accounting.json, inventory.json; 04-scope.json in nonoverlapping ranges 1–220, 221–440, 441–625 (EOF).

Independently recomputed all four inventory-bound files' byte counts, line counts and SHA-256 values; all matched:
- 01-draft.md: 3996 bytes / 11 lines / f5493c0ff8926cea63c2db70de541800e0526e2a74f3f73a37ea4fa8ed0af950.
- 02-delivery.json: 4149 bytes / 80 lines / dbb7fe269c54a1d327fbf8b7eae22269bf7ddce369cf83daa49fde6e7094881c.
- 03-accounting.json: 355 bytes / 11 lines / 55230b3a6e7dbcc7e9b7d91a307c69182457e8be68e8a9a0dd5d5c097359e1f9.
- 04-scope.json: 27605 bytes / 625 lines / dd5e6b6a5aa084df57f7fda72e41eb1d290926516c5fdbdbb4e778c1185f0864.

Direct byte comparisons confirm 02–04 are each identical to the first-round packet, and 01 differs. Thus first-round unchanged claims/evidence are carried forward without a new inferred delivery/review event.

Fresh immutable source checks at 4ebe262370b9b164f325a8d7c421dffc86140f5e: full words/以来.md; complete entry 1288210 extracted from docs/n1-sources/batch-219-jmdict.xml; published ledger dictionaryPackets, sources and deferredWindowRows sections, including recorded research.familyIdsByKanji and scan count. A shell output was initially display-truncated; I then read its entire saved output in nonoverlapping ranges 1–160, 161–320, 321–480, 481–640, 641–EOF. No truncated preview was counted as a complete read. The full XML excerpt was programmatically searched for containing entries, but only the complete matching entry was returned/read; I do not claim a fresh full-dictionary or full-XML manual read.

Limits: no remote HTTP/signature/CI/package re-verification, fresh full-gzip dictionary scan, selector/Type/import execution, source-publisher fetch, screenshot or handset inspection. Recorded trials and full-source scan remain accepted-as-recorded; first-round source/path checks are explicitly carried forward. This is not a new linguistic/article review or publication permission. No edits, posts, builds, issues or subagents; serial single calls, no denied call.