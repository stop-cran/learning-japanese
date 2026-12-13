Snapshot: cba1db225e096303244e221f6410727a71c06159
Model: Claude Opus 5.5 (claude-opus-5.5)

B239 r8 delta recheck, correctness and scoped coverage. Read-only, one tool call per response, no access denials.

## Summary
No actionable findings and no regressions. Every changed claim at r8 is supported. All 14 paths are CLEAN for both correctness and scoped coverage.

## Reconciliation of my r7 notes
- **O1 (字通's えいか on 栄華): resolved, by a different route.** r8 withdraws the 栄華 card instead of adding a clause. 栄華 is now plain recognition text in 栄耀 with only えいが. That is accurate, because DD, the Seisenban, Kanjipedia and JMdict give えいが, and the card no longer teaches 栄華 as a word.
- **O2 ("entries" before a single ID): resolved for 栄 and 華.** 1173880 is gone from both. 栄 keeps "entries 1481670", which is the r5 house wording. 雑 is unchanged and remains optional.
- **栄曜 not mentioned on 栄耀: optional, unchanged.**

## Check of the r7→r8 changes (08-article-delta.diff, r7-r8.diff, r5-r8-eiyo.diff)

**kanji/栄.md**
- The 栄華 link is removed from the エイ row and from Common words, and 1173880 is removed from Metadata.
- The 01 blob 4e1b9c6df equals the r5 blob, and r7-r8.diff shows the revert as 6ad8bbebb..4e1b9c6df.
- The 栄耀 row, the Common words line and the note that 栄耀's よう belongs to 耀 remain. No regression.

**kanji/華.md (outside the scopes)**
- The カ row, Common words and Metadata lose exactly the r7 additions. revision-sources records the file as equal to base 552bab5e.
- The text shown matches the base text I saw in r5-r7.diff. Correct.

**words/栄耀.md**
- typing_alternatives [栄華] is removed and the hint "Second kanji has 光 on the left." is restored. It matches r5 exactly (r5-r8-eiyo.diff).
- The link and the English gloss on 栄華 are removed from the Synonyms paragraph. The rest of the paragraph is the r5 text, and r5's inline sentence about the hint is not restored. I confirmed this against r5-r8-eiyo.diff.
- The new Typing quiz paragraph:
  - "the clue … also fits 栄華": supported. JMdict 1173880 has prosperity, splendor and luxury; DD 栄華 has 世に時めき、栄えること and ぜいたくをすること; 字通 glosses 栄耀 as 栄華.
  - "栄華 has no word card here, so the typing exercise does not accept it": consistent with the deletion of words/栄華.md, the removal of typing_alternatives, and the contract text that values must be word IDs with an article. That 栄華 is graded Wrong rests on the supplied Type witness; I did not run it.
  - "its spelling hint, which names 光, asks for 栄耀": true. 耀 is 光 plus 翟 per the Kanjipedia formation note (意符光), with 光 on the left.
  - "Digital Daijisen gives both words the senses of prospering and of living in luxury": supported. DD 栄耀 has 大いに栄えて、はぶりのよいこと and ぜいたくをすること; DD 栄華 has the two clauses above. I confirmed DD 栄華 live at r7 and DD 栄耀 at r4. At r8 I relied on the 06 and revision-sources captures.
- Dictionary line: it still cites JMdict 1173880 and DD 栄華. That is appropriate, because the Synonyms text still relies on them.

**words/栄華.md (deleted)**
- No remaining article in r7-r8.diff links to 栄華.md: the 栄, 華 and 栄耀 links are all removed.
- The supplied link check (190 internal links resolved) agrees. I did not rerun it.

**Ledger**
- **withdrawnRepairWords reason**
  - I verified `mutations("えいが")` = ["えいか"] by hand against native-reading-options.kt:
    - え and い have no voicing entry, are not in DOUBLING_NEXT and are not in LONG_O.
    - が voices to か.
    - が is the last index, so no っ is inserted.
  - build() always adds `generated.take(2)`, so every 栄華 reading question offers えいか. The claim is correct.
  - 字通's heading えいか（くわ）・えいが（ぐわ）: from the 06 capture and my r7 live check.
  - "DD, the Seisenban, Kanjipedia and JMdict give only えいが" agrees with the captured headings and jmdict-entries.xml.
  - The claim that no word-card field affects the generated options is consistent with the native build(): its input is only the target reading, the other cards' readings and hasReadingToLearn.
- **generatedReadingAudit**: I recomputed every list by hand from the native code, and all match.
  - 錯綜: さくそう gives the 6 listed forms, including さくそ from the う-drop after そ.
  - 聡明: そうめい gives ぞうめい and そめい.
  - 経綸: けいりん gives げいりん.
  - 栄耀: えいよう gives only えいよ, so えよう is never generated.
  - 錯雑: さくざつ gives the 5 listed forms (ざ→さ, つ→ず, っ before く).
  - The attested readings are correct:
    - 栄耀: えいよう and えよう (JMdict, DD えよう heading, and Kanjipedia's note that it is also read エヨウ). [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
    - The others have single readings.
  - "Only 栄華 generates an attested reading" holds for the captured headings and JMdict.
- **細胞 precedent**: JMdict 1295740 has さいほう. mutations("さいぼう") includes さいほう (ぼ→ほ), so the parallel holds.
- **typingRuleExceptions**: the record is factually accurate: compliant false, the rule cited at lines 235–238, and the owner follow-up. Whether the exception is acceptable is a consistency or owner matter, not correctness.
- **Counts**:
  - newWords 5, repair words 1, changedRetainedKanjiCards 5 (綜, 綸, 耀 and 聡 are new; the changed retained cards are 明, 栄, 経, 錯 and 雑).
  - The reciprocal scope drops from twelve to ten.
  - uniquePairCount drops from 53 to 40 when the 栄華 exclusion row (13 pairs) is removed.
  - All are internally consistent.
- **Limits text**: rewritten consistently. The stale r7 limit about 栄華's えいか is replaced.

**Scopes byte-identical to r7**
09 lists 綜, 綸, 耀, 聡, 錯綜, 聡明, 経綸, 錯雑, 明, 経, 錯 and 雑 as unchanged. My r7 verdicts carry forward. The 02 texts I read agree.

## Verdicts (correctness / scoped coverage)
| Path | Correctness | Scoped coverage | Basis |
|---|---|---|---|
| kanji/綜.md | CLEAN | CLEAN | carried from r7 |
| kanji/綸.md | CLEAN | CLEAN | carried from r7 |
| kanji/耀.md | CLEAN | CLEAN | carried from r7 |
| kanji/聡.md | CLEAN | CLEAN | carried from r7 |
| words/錯綜.md | CLEAN | CLEAN | carried from r7 |
| words/聡明.md | CLEAN | CLEAN | carried from r7 |
| words/経綸.md | CLEAN | CLEAN | carried from r7 |
| words/栄耀.md | CLEAN | CLEAN | rechecked at r8 |
| words/錯雑.md | CLEAN | CLEAN | carried from r7 |
| kanji/明.md | CLEAN | CLEAN | carried from r7 |
| kanji/栄.md | CLEAN | CLEAN | rechecked; identical to r5 |
| kanji/経.md | CLEAN | CLEAN | carried from r7 |
| kanji/錯.md | CLEAN | CLEAN | carried from r7 |
| kanji/雑.md | CLEAN | CLEAN | carried from r7 |

kanji/華.md is outside the scopes and is base-identical per revision-sources and the diff. I see no issue.

## Actionable findings
None.

## Optional suggestions
1. **Stale evidence sections in 06-publisher-evidence.json.** These are not in any article scope.
   - `nearSynonymRepairHeadings` (purpose: "Headings … behind the r6 word cards 錯雑 and 栄華").
   - `variantSpellingEvidence` (purpose: "Evidence for the r7 note on words/栄華.md …").
   - Both still describe an 栄華 card that r8 withdraws. Consider labelling them superseded at r8, or trimming them to what 栄耀's Synonyms text uses.
2. **Ledger wording "as B188 withdrew 細胞".** The quoted B188 line says 細胞 "is retained as recognition text, not a runtime word article". "Kept 細胞 as recognition text" would match the quotation exactly. I could not check whether B188 ever drafted a 細胞 article, so "withdrew" may be accurate.
3. **栄曜 on 栄耀.** Optional, unchanged from earlier passes.

## Material read
Each file was read in full, one call per file or range.
- **F\b239-cba1db225e09-blind\**
  - shared-read-list.json
  - 01-snapshot.json
  - 02-articles-01 through 07
  - 03-retained.diff
  - 04-declarations.json
  - 05-relevant-families-01.xml
  - 05-relevant-families-02.xml
  - 06-publisher-evidence.json, lines 1–400, 400–900, 900–1606 and 1349–1606 (whole file)
  - 08-article-delta.diff
  - 09-revision-bindings.json
- **F\b239-cba1db225e09-delta-evidence\**
  - revision-sources.json, lines 1–300 and 219–536 (whole file)
  - native-reading-options.kt
  - jmdict-entries.xml
  - r7-r8.diff, lines 1–250, 250–700 and 416–511 (whole file)
  - r5-r8-eiyo.diff

## Limits
- I opened no live pages in this pass and no images.
- I relied on live checks from earlier passes:
  - kotobank 栄華-442979 and 錯雑-509582 (r7);
  - the DD 栄耀 entry and the other r4 checks.
- Otherwise, the dictionary text above comes from the publisher captures in 06 and revision-sources (author-supplied).
- I verified the mutations by hand against the supplied native source excerpt. I did not run the app or the JVM harness, and I did not check the source against the Android repository.
- These supplied results are not independently verified:
  - Type grades (61 cases);
  - selector and reading witnesses;
  - lint (26 errors, 18 warnings);
  - the link check (190 internal, 63 external);
  - reciprocal pairs (2455→2453);
  - blob and byte equality claims for 華, except where the diffs show them.
- Whether the 栄耀 hint exception should stand is outside the correctness facet.