B204 CORRECTNESS — CORRECTIVE ADDENDUM (original reviewer), snapshot 0633ae36089d0a86b6a6ca195966d195c9daff58, contentVersion 53ee7b2312be6034. Additive only: correctness-report-1.md, correctness-report-2.md and my confirmation report stand unchanged; this corrects and completes them.

PROCESS CORRECTIONS
1. Initial review (33545cd8): exception stands as recorded — max 3 calls/response, 5 overlapping calls, 7 pairs, 8 affected reads. My "all reads serial" claim there was false.
2. Confirmation round (0633ae36): my statement "every call in this confirmation round was serial" is FALSE. Per b204-correctness-confirmation-process-exception.json: at 09:16:38.607Z four views (source-record-02, external-01, pin-01, stroke-evidence-01) began together — max 4 calls/response, 3 overlapping calls, 6 overlapping pairs; 26 responses. This is a second, separate exception; neither is erased.
3. This addendum: one tool request per response, each result assessed before the next. One view of sources\source-record-02.txt failed (path does not exist — not a permission denial); I then ran a single glob, which found it at the packet root, and viewed it. All other files were read on the first attempt.

FILES COMPLETED IN THIS ADDENDUM (fresh, full)
- process-exception.json
- packet: common-01.txt (6 kanji: 佑 倖 倭 偲 匡 叡), reused-01.txt (人 天 射 心 正 知), source-record-02.txt, external-01.txt, pin-01.txt, stroke-evidence-01.txt (the four were re-read serially here, at the packet root rather than a sources\ subfolder)
- confirmation: snapshot.txt (all 14 lines), prose-comparison-01..08 in order = all 51 body-linked articles: 伺 位 佐 供 俵 個 倍 偉 / 側 偽 助 匠 叔 叙 / 右 吉 和 委 巨 幸 思 / 慕 憶 扶 援 有 / 督 矯 / 祥 福 臣 英 訂 賢 修正 / 助ける 幸せ 幸運 忍ぶ 忘れる 思い出す 恩恵 援助 / 日本 明らか 知恵 知能 知識 矯正 訂正 邦人.
Carried (not reread): common-02 word articles and review-diff-01..04 (read fully in the confirmation round); support-alternative families, hiei-* evidence, owner tag policy and the fresh kotobank 比叡山-118873 fetch (confirmation round); the complete dictionary families from the initial round (no reread requested).

COVERAGE CORRECTION
My confirmation implied the 44 then-unread linked comparison articles had been "checked initially." That is inaccurate: the initial report left comparisons UNVERIFIED, and any earlier support for those claims came from dictionary families or general knowledge, not from inspecting the linked articles. That gap is now closed by actually reading all 51. A second overstatement: I said the 匠 card "confirms" 斤. The 匠 article does not name 斤; it gives radical 匚 (no. 22) and 6 strokes, which is consistent with 匚 (2) + 斤 (4). The 斤 identification rests on standard character analysis. F1 remains RESOLVED on that basis.

ASSESSMENT OF THE NEWLY READ EVIDENCE
- common-01: the current kanji text matches the diff. Shape claims check out: 委 = 禾 over 女 (委 card), 韋 in 偉, 表 in 俵, 固 (box around 古) in 個, 則 in 側, 為 in 偽, 司 in 伺, and 叔-group above 目 in 督 (督 card). 匡's interior is distinct from 匠/巨/臣. The 字通 phonetic attribution matches external-01.
- reused-01: each of the six retained additions (倭人, 天佑, 射倖心 ×2, 匡正, 叡知) has the correct reading and gloss. Inherited prose is out of scope.
- source-record-02 / external-01: formation notes and source summaries match the article attributions. 偲: サイ is attributed to KANJIDIC2 and シ to Kanjipedia. 匡: the Kanjipedia HTTP 500 is disclosed. 叡知: Daijisen × is described as the non-Joyo mark. These are supplied observations, not my own fetches.
- pin-01: the JMdict 2026-12-01 gzip SHA matches dictionaryGzipSha256, and KANJIDIC2 frozen 2026-11-02 matches every card.
- stroke-evidence-01: dictionary and KanjiVG path counts are 7/10/10/11/6/16, matching the frontmatter. I did not view stroke images.
- prose comparisons: every B204 claim pointing to these articles is consistent with them. 忍ぶ itself says 偲ぶ is a separate JMdict entry (1321590). 扶ける is treated as a rare spelling, in parallel with 佑ける. 幸せ is the usual spelling. 英 has its own "outstanding" sense, which supports keeping 英知/叡知 as a whole-word relationship only. 日本 gives にほん/にっぽん. 明らか is the usual あきらか. 矯正/訂正/修正 distinctions match 匡's comparison. 邦人 is distinct from 倭人. No contradiction and no regression found.

VERDICTS (unchanged in outcome; evidence basis now complete for the comparison facet)
- Correctness: CLEAN.
- Scoped coverage (correctness-assigned claims, including the 51 linked comparisons): CLEAN.
- Not assessed: native/Android execution, render/stroke images (none viewed), lint.
- New findings: none.

DISPOSITIONS (unchanged)
- F1: RESOLVED, with the basis corrected as above.
- F2: WITHDRAWN as a defect; remains OPTIONAL.
- 叡 lower-left wording: OPTIONAL.

UNTAGGED SUPPORTS (unchanged)
- 天佑: ACCEPT.
- 射倖心: ACCEPT.
- 匡正: ACCEPT.
- 叡知: ACCEPT, bounded to the demonstrated Hiei blocker (ひえいさん served as wrong 114/128) under the current owner policy. 比叡山 (news2) remains an eligible competitor; my statement about it after a fix is a hypothetical preference, not an owner waiver.

LIMITS
- Kanjipedia was not freshly fetched for 佑/倖/倭/偲.
- The Hiei harness is source-sliced, not device-run.
- No images were viewed.
- Families were not reread in this addendum.
- No model identity is claimed; provenance is for independent verification.