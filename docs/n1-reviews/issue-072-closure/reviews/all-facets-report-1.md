Issue #72 independent review: five-card reading-choice repair

**Snapshot**
- Candidate: 3beafeb0a4cec1329794c5465416943a75e44b9a. Published base: 55f0e01814ffe56766b00faf4d07cfb8f56c6a4c. contentVersion: 741354f166d88a72.
- The worktree HEAD is the candidate (confirmed with `git rev-parse`), and `kanji/` has no local changes.
- The native Kotlin run and the 133-case source-bound model were executed at 75c1e0341e31475412485b23b58bdd06625c8e61, not at the final SHA.
- I checked final-binding.json: the reading and meaning input hashes are equal. 冠, 刈, 慕 and 鹿 are byte-identical; 惰 differs only by the removed duplicate sentence about 左, and the manifest changed. I count this as bound evidence, not as a fresh run at the final SHA.

**Scope**
- Read in full in the packet: snapshot, inventory, contract, learner.diff, articles-01 and articles-02 (all five target cards), comparisons-01..05 (all 15 cards), final-binding, starter-bounds (236 lines), native-reading (303 lines), dictionary-families.xml, external-sources, header-invariants, readability, render-results (330 lines), and all 120 rows of meaning-quartets (rows 2-121).
- Selector code: all of QuizBuilder.kt, KanjiReadings.kt lines 1-130 (the reading question builder, closeness scoring and fallback) and Words.kt lines 216-248 (`mutations`).
- Images: all ten (desktop-00..04 and mobile-00..04).
- Extra check in the worktree: I listed all 118 titles carrying the `starter` tag. The grep count was 118, which matches the snapshot.
- Facets: correctness, scoped coverage, comprehensibility and consistency/quiz safety.
- The reviewing model is not verifiably exposed to me, so a parent audit is required to record it.

**Verdicts**
All facets are CLEAN for all five articles (冠, 刈, 惰, 慕, 鹿) within this bounded scope:
- Correctness: CLEAN.
- Scoped coverage: CLEAN.
- Comprehensibility: CLEAN.
- Consistency and quiz safety: CLEAN.

**Findings**
None actionable.

Evidence for the verdicts:
1. **Reading quiz safety.** I traced the selector at KanjiReadings.kt lines ~96-120. Curated keys come first, then the best-closeness pass, then the deep fallback. Excluded keys are all target readings plus `mutations`. In the full Starter pool plus the target and any same-snapshot extras, with count 4, three keys always come before the pinned alternate:
   - 冠, 慕, 鹿: the three curated Starter keys fill all slots.
   - 刈: 分 and 父, then 語 かたる (closeness 4) ahead of 権 かり (closeness 3). 乃 has `quizKunyomi: []`, so it contributes no kun reading.
   - 惰: 左, then 内 ダイ and 男 ダン (closeness 3; 大 ダイ is also 3) ahead of 多 タ (closeness 2). `mutations` drops results shorter than 2 kana, so タ is not pre-excluded; the bound, not the exclusion list, keeps it out.

   No new curated reading equals any target reading, recorded or pinned. The native rows show all five old bad seeds fixed: 冠 seed 18, 刈+権 seed 23, 惰 seed 86, 慕+忍 seed 6 and 鹿+肉 seed 6.
2. **Meaning quiz safety.** New curated titles: study; cheap, peaceful; previous; ahead (in time); minute, part; father; left; flower; sun, day; big, large; shop; north; capital. None is a defensible answer for its target.
   - 刈 still has one random Starter fallback and 惰 has two. I checked all 118 Starter titles, not only the 120 sampled quartets. There is no "cut", "mow", "reap", "lazy" or "idle" title; the nearest is 休 "rest", which is not a defensible answer for "lazy; idle".
   - 冠, 慕 and 鹿 are deterministic in both sampled pools.
3. **Shape descriptions.** All are labeled as shape comparisons, with no etymology claims, and match the modern forms:
   - 冠: 学 has ⺍ over 冖. 安 has 宀. The 儿 legs of 先 match the legs of 元 inside 冠.
   - 刈: 分 is 八 over 刀. The lower crossing of 父 matches 刈's left side.
   - 慕: 花 has 艹, and 慕 is 艹 + 日 + 大 over a four-stroke 心.
   - 鹿: 店 is 广 + 占. 北 and the lower 比 share the 匕 right half, with different left halves. 京's 亠 lacks the left sweep of 广.
   - 惰: the existing mnemonic already teaches 左 over 月.
4. **Preservation.** header-invariants show titles, readings, quiz lists, `quiz_exclusions`, tags and identities unchanged. All old comparisons remain in the Notes: 冗, 完, 守; 切, 乃, 凹, 凸; 随, 慣, 怪; 募, 墓, 暮; 席, 庭, 底.
5. **Rendering.** Each new line or bullet renders as a single unbroken line on desktop and mobile. Readability is 2/2 for all five cards.

**Optional polish (not required)**
- In the 鹿 Notes, the 北 bullet ends with "their left sides differ". A short phrase saying how they differ would help a learner who cannot see it.
- The 冠 Notes block now packs four shape comparisons into consecutive lines. Splitting off the 学/安/先 sentence would ease scanning.
- Pre-existing and outside this delta: GFM shows hard line breaks mid-sentence in unchanged 刈 and 鹿 prose. The mobile Readings tables scroll horizontally (scrollWidth 609 against width 358), but the tables are unchanged.

**Limits**
- No fresh native or bound run at 3beafeb0; this rests on the final-binding input equality.
- The bound covers only the whole Starter pool plus the target and any same-snapshot extras, with four choices. It does not cover arbitrary or sparse pools, future content, omitted source readings, or phone and older-APK acceptance.
- The N2-stack meaning pool (where 乃 and 随 are absent) was not sampled.
- Not fetched again by me: Kanjipedia (惰 タ, 慕 しのぶ) and online JMdict. I used the pinned families and source records in the packet.
- Not read: check_n1_cumulative_exposure.py, meaning-delta.json (optional), KanjiReadings.kt beyond line 130, and the rest of Words.kt.
- The images are browser renders of GitHub Markdown, not native Android renders.

No consequential disagreement with the packet's claims.