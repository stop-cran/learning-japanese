# Snapshot

- **Revision under confirmation:** `cfc7bf0dc799106ad0c9a4b7e74d8421458232df`, against `dc3e6fc52425675cde4a7d0988366d3dfa035d3a`.
- **Files read:** `confirm-articles-1.txt` (six articles), `confirm-diff-1.txt` and `confirm-source-evidence.json`. Each exists only as the `-1` file.
- **Also read:** the in-packet `confirm-families-1.txt`, to check the JMdict entries now cited.
- **Not checked:** I did not read the confirmation manifest or inventory, so I cannot confirm from those files that the diff corresponds to the revision hash.

# Scope

My original facet only: correctness and scoped coverage. The six changed articles are 江, 没, 沿, 日没, 欺く and 沿う. I also checked the changed passages for regressions in that facet.

# Verdicts

All six are CLEAN for correctness and scoped coverage. I found no regression.

- **kanji/江:** CLEAN.
  - The Meaning paragraph now says the native noun 江 (え) means "inlet; bay". That matches JMdict 1279860.
  - The 長江 row now correctly identifies "the whole word 長江" as having the generic "long river" sense (JMdict 1623070, sense 2).
  - The new Notes bullet is accurate. Standalone 江/こう is an archaic noun for a large river (JMdict 2229860, sense 1 `archaic`), and コウ in 長江 is not archaic.
- **kanji/没:** CLEAN.
  - "没 (ぼつ) also names death" matches JMdict 1521960, sense 1 (unrestricted "death").
  - "没する (ぼっする) can mean 'die'" matches JMdict 2013080, sense 2 (unrestricted "to pass away; to die").
  - Confiscation matches JMdict 2013080, sense 4 (`stagk` 没する). Absence matches JMdict 1521960, sense 3 (prefix "lacking/without", `stagk` 没).
  - The source-only explanation and the 溺れる, 沈む and 無い guidance do not replace ordinary spellings with 没. The ない/な.い note is accurate.
- **kanji/沿:** CLEAN. The allocation is now stated correctly: 沿 writes そ and う is the kana ending. The -ぞ.い row was already correct.
- **words/日没:** CLEAN. The 日の出 link and the 1463790 citation are correct. JMdict 1463790 is 日の出, "sunrise", with 日の入り as its antonym.
- **words/欺く:** CLEAN.
  - The phrase 昼をも欺く月光 is well-formed Japanese. It fits the construction in JMdict 1225420, sense 2 (`s_inf` "in form Ａを欺くＢ", "to be as … as …").
  - The role labels are right: 月光 is B (described), 昼 is A (comparison), and も means "even".
  - The passive に explanation is correct: 見た目 is the source of the deception.
- **words/沿う:** CLEAN. The new example 期待に沿う結果になりました and its gloss fit JMdict 1176700, sense 3. The explanation that 期待に沿う modifies 結果 is accurate. The 添う remark in Distinctive meaning is now consistent with the example.

# Findings (reconciliation of my original items)

1. **欺く comparison construction (original Finding 1): RESOLVED.** `words/欺く.md` now gives the phrase, its reading and its gloss, and explains the roles of 月光, 昼 and も.
2. **沿 Notes wording (original Finding 2): RESOLVED.** The new text is "In 沿う (そう), 沿 writes そ, followed by the kana ending う."
3. **江 長江 row and archaic こう (original Finding 3): RESOLVED.**
   - The row is no longer ambiguous.
   - Standalone 江/こう is correctly marked archaic and cited (2229860).
   - The character-level meaning stays broad. The Notes already gave 江 (え) as inlet or bay, and the Meaning paragraph now repeats it.
4. **没 citation gap (original Finding 4): RESOLVED.** The IDs 1521960 and 2013080 were added to the metadata. The "die" sense is also now taught, and I verified it in the entries.
5. **沿う expectations coverage (original Finding 5): RESOLVED.** Sense 3 is now explicitly taught, with an example.
6. **No withdrawals and nothing left unresolved.**

# Optional (no action required)

- **欺く:** the passive example could also say the deceived person becomes the unmarked subject. The explanation is accurate as written.
- **沿う:** 〜に沿った+N is still not shown, and 期待に沿った結果 is also common. This was optional before.
- **日没:** 今日は日没が早い is unchanged and acceptable. 冬は日没が早い is more typical.
- **江:** the title "inlet; large river" is still character-level and unqualified. The Notes bullet now covers the archaic standalone use.
- **没:** the unrestricted sense 2 of JMdict 1521960 (rejection of a manuscript, `stagk` 没) is not mentioned. "Other uses concern confiscation or absence" is not exhaustive, so this is acceptable.
- **没 marker wording:** the 没 card says "source-only" while the 沿 and 江 cards say "source-only here". This is a style inconsistency only.
- **Original optional items, unchanged:** the 款, 槽, 沼 and 戸 optional notes from my original report still stand.

# Limits

- **Author rechecks, not my access.** `confirm-source-evidence.json` records the author's own fresh fetches. I had no fresh external access, because my earlier Weblio fetches were denied. These claims now rest on the author's rechecks plus the pinned JMdict families:
  - the Daijisen 欺く sense 2 quote 昼をも―・く月光
  - the 日没 headings にち‐ぼつ and にち‐もつ
  - the 水船 sense 2 licence for 水槽
  - the 約款 senses
  - the 沼 camera example
  - the 沿う sense 2 allowance for 添う
- **Independently confirmed by me:** the JMdict facts, the Japanese grammar and the diff text.
- **Items not about my report.** The lint-arithmetic and failed-local-request items in the source evidence do not concern my report. I made no lint-count claim, and my only denied requests were the two web fetches.
- **Not reviewed:** quiz, consistency and manifest facets.
- **Not provided:** no native-speaker or device verification, and no model ranking.
