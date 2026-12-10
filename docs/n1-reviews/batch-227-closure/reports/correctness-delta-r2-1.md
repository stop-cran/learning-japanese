B227 R2 private recheck. Candidate 69cb08e3642560efc44fcd7fdfa9a89a3b400125, base d9f6ea3c7ac9b117e00784a333bde172c56fbc0d, predecessor (my R1) 2d6bd0ed3f26. Reviewer model: Claude Opus 5.5 (claude-opus-5.5).

VERDICTS (correctness / scoped coverage)
1. kanji/緋.md — CLEAN / CLEAN
2. kanji/翔.md — CLEAN / CLEAN
3. kanji/翠.md — CLEAN / CLEAN (was NEEDS FIX for coverage)
4. words/緋色.md — CLEAN / CLEAN
5. words/飛翔.md — CLEAN / CLEAN
6. words/翠玉.md — CLEAN / CLEAN (was NEEDS FIX for coverage)
7. kanji/玉.md — CLEAN / CLEAN (unchanged since R1)
8. kanji/色.md — CLEAN / CLEAN (unchanged since R1)
9. kanji/飛.md — CLEAN / CLEAN (unchanged since R1)
No actionable findings remain.

RECONCILING R1 FINDINGS AND NOTES
- F1 (翠, missing 翡翠 ひすい): RESOLVED.
  - The new Notes paragraph says 翡翠 (ひすい) means jade on a jewelry label, that 翠 supplies すい there, and that ひすい can also name the bird. This matches JMdict 2869691 (sense 1 "jade", sense 2 "kingfisher"), which is now cited in the metadata.
  - The かわせみ row now says the bird is usually written in kana (カワセミ), matching 1390090 (word usually written using kana alone).
  - The whole-word wording "all four kana belong to the whole word" is correct and supported by Daijisen かわ‐せみ【翡＝翠】.
- F2 (翠玉, register): RESOLVED.
  - The Meaning section now tells learners to learn エメラルド first for conversation and to recognize 翠玉 in written jewelry descriptions. It also notes that labels can use エメラルド.
  - Example 1 is now 「この指輪の説明には「翠玉」と書いてある。」, a written context. It is grammatical and natural, and the kana and translation are correct.
  - The GSJ M14677 specimen link is supported by 06b (緑柱石（エメラルド）). The card does not overclaim frequency, so the exhibit's stated limit is respected.
- L1 (緋 Kanjipedia meaning text): RESOLVED.
  - 06b characterScarlet gives 濃い赤色 and あかい絹, which supports both "red silk" in the title and "緋 can also mean silk dyed red".
  - The あか row was changed from "deep red" to "vivid red", which matches the Kanjipedia あか word page (鮮やかな赤色).
- L2 (緋色 tagged kango): WITHDRAWN. 06b quotes docs/content-format.md at the base commit: a mixed on+kun word starting with an on reading uses `kango`, and the body must say it is mixed. The 緋色 body says "The readings are mixed: the first is an on reading and the second a kun reading", so it complies.
- L3 (Kanjipedia 翔ぶ link): RESOLVED. 06b flyingSpelling verifies kotoba/0003420000 as heading 翔 ー ▲翔ぶ with reading と－ぶ.
- Optional suggestions:
  - 緋 あけ wording: ADOPTED ("In 緋色, read 緋 as ひ, not あけ").
  - Standalone 緋 (ひ): ADOPTED in both 緋.md (ヒ row) and 緋色.md, backed by JMdict 2857752.
  - 飛翔 "what flies": ADOPTED ("add する to use it as a verb: 鳥が飛翔する … 'a bird soars'"). The example is natural and consistent with the vs/vi entry 1485610.
  - The 玉.md metadata hyperlink was not adopted; it remains OPTIONAL and cosmetic.

REGRESSION CHECKS ON CHANGED PASSAGES
- Ichidan verb spelling (翔.md): "JMdict also lists an ichidan flying verb, written 翔ける or 翔る" is correct. JMdict 2872558 lists both keb forms, 翔ける and 翔る, under one ichidan entry, which notes it was "originally 五段 as 翔る". The godan sentence above it (Daijisen 動ラ五, past 翔った) is still accurate. The 駆ける contrast is unchanged and correct (1244720).
- Typed-word explanations:
  - (a) 緋色 has the new typing_hint ～色. The body note "緋 (ひ) can also mean 'scarlet' by itself. In this card's spelling exercise, write the compound ending in 色: 緋色." is accurate. It correctly separates the standalone noun 緋 (ひ) from the answer ひいろ.
  - (b) 翠玉 has typing_hint "羽 on the first kanji". The body says "the two-kanji term beginning with the character that has 羽 at the top, rather than エメラルド". This is consistent with the 翠 card ("羽 at the top").
  - Neither explanation is wrong or misleading.
- 翠 Notes paragraph: "there 翠 supplies すい" is correct (ひ + すい). Its claim that a reading can carry more than one meaning is hedged appropriately.
- No new errors in readings, selected vs source-only allocation, or source restrictions. The declarations in 04 are unchanged and still consistent with every card.
- Integration (06c): reciprocal links exist for all six pairs, and retained 玉/色/飛 hashes are unchanged from R1, which 09 confirms. Relative-link presence was not independently verified beyond the article text.

OPTIONAL (non-blocking)
- 翠玉 example 1 translates 「翠玉」 as "emerald", which hides the point that the description is written in kanji. Consider "…says 「翠玉」 ('emerald')."
- 玉.md metadata: the JMdict continuation reference still has no hyperlink.

MATERIAL READ AND LIMITS
- I read shared-read-list.json and then all thirteen entries fully, in order: 01-snapshot.json, 02-articles-01/02/03.txt, 03-retained.diff, 04-declarations.json, 05-relevant-families-01/02.xml, 06-publisher-evidence.json, 06b-source-exhibits.json, 06c-integration.json, 08-article-delta.diff and 09-revision-bindings.json.
- I had no access denials. I used no Git, commands, edits, other reviewers, other reports or live web lookups.
- Publisher claims were judged from the packet's extracted notes and exhibits, not from live pages.
- I did not inspect stroke JSON, the index, the preselection or donor files.
- Register judgments use dictionary tags and definitions, not frequency data.
- This is a private recheck, not acceptance of public delivery.