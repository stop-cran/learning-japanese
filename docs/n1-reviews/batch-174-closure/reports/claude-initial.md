# Snapshot
Commit `c3afa2adf7c44b6e73caa31276a04f6c40fd7db5`, base `c4cba7fc…`. This is a read-only review of the packet extracts. Reviewer: Claude Sonnet 5.5.

# Scope
- **Reviewed:** correctness and scoped coverage only. This covers readings, allocation, restricted senses, constructions, examples, formation claims and coverage.
- **Articles:** 10 new kanji cards, 11 new word articles, and the reused changes (`changed.txt`, `reused-1/2.txt`).
- **Evidence read:** `primary-1`, `sources-1/2`, `families-1…5`, `comparison-1…6`, `external-1`, `external-exception-1`, `labels-1/2`, `local-proofs.json`, `word-reading-targets-1` and `word-reading-proof-1`.
- **Not reviewed:** consistency, quiz safety and comprehensibility. I read the label files only for context and make no quiz-safety claim.
- **No native or device verification is claimed.**

# Verdicts (correctness and scoped coverage)
**Kanji cards**

| Card | Verdict | Note |
|---|---|---|
| 撲 | CLEAN | |
| 擁 | CLEAN | Optional note 2 |
| 擬 | CLEAN | Optional note 3 |
| 敏 | CLEAN | |
| 敢 | CLEAN | Optional note 4 |
| 斗 | CLEAN | |
| 斤 | CLEAN | |
| 斥 | CLEAN | |
| 旺 | UNVERIFIED (low) | Finding 4 |
| 昆 | UNVERIFIED (low) | Finding 3 |

Readings, strokes and radicals match the frozen KANJIDIC2 and Kanjipedia pins for all ten.

**Word articles**

| Article | Verdict | Note |
|---|---|---|
| 排斥 | NEEDS FIX | Finding 1 |
| 勇敢 | UNVERIFIED | Finding 2 |
| 敢えて | NEEDS FIX (minor) | Finding 5 |
| 昆虫 | UNVERIFIED (low) | Finding 3 |
| 斗 | CLEAN | Minor omission, Optional note 1 |
| 打撲 | CLEAN | |
| 敏感 | CLEAN | |
| 擁護 | CLEAN | |
| 斤 | CLEAN | |
| 旺盛 | CLEAN | |
| 模擬 | CLEAN | |

- **斗:** it correctly separates 升 ます from 升 しょう, and the 斗 unit of about 18 L.
- **斤:** it cites senses 1 and 3 of 1241380 and skips the obsolete sense 2.
- **擁護:** it keeps ようご 1605850 separate from the Buddhist おうご 2843701.

**Reused changes:** CLEAN for 勇, 感, 打, 排, 模, 盛, 虫, 護, 相撲, 勇ましい and 虫 (word). The 相撲 reading is kept as the whole word すもう, with no もう allocated to 撲.

# Findings
1. **words/排斥.md, example 2 (NEEDS FIX; medium confidence; judgement-based, not source-demonstrated).**
   - **Passage:** 「その提案は委員会から排斥された。」, glossed "The committee rejected that proposal." The Distinctive section repeats this: "the proposal is rejected".
   - **Problem:** 排斥 normally takes people, groups, views or goods as its object (外国人排斥, 異説を排斥). A proposal is normally 却下 / 否決 / 拒否. The packet's 拒否 article already lists "request, proposal, demand" as its objects.
   - **Impact:** the example teaches a doubtful collocation. It also blurs the contrast the article draws with 拒否, which is in this card's own `quiz_exclusions`.
   - **Second issue:** the agent 委員会から is ambiguous. It can read as "from the committee". 委員会によって or 委員会に fits the passive better.
   - **Remedy:** replace it with an attested object, such as 外国人を排斥する or 異端が排斥された, and update the Distinctive sentence.
   - **Evidence:** JMdict 1472400 sense 1 supports only the general meaning. Daijisen's "pushing away as unacceptable" (as summarised in `external-1`) does not license 提案 as an object.
   - **Limit:** I could not fetch Weblio, so I could not check Daijisen's example sentences.

2. **words/勇敢.md, Distinctive section (UNVERIFIED).**
   - **Passage:** "Dictionaries also preserve the historical reading ようかん for 勇敢."
   - **Problem:** JMdict 1539730 lists only ゆうかん (勇悍 is a rare spelling). Per `external-1`, the only source is one Daijisen heading, よう‐かん【勇敢／勇悍】. That is not "dictionaries" in the plural.
   - **Impact:** the reading is also registered as an attested quiz answer (`word-reading-targets-1`), so an unconfirmed reading would be marked correct.
   - **Remedy:** confirm the Weblio heading, or soften to "one dictionary records", or drop the claim.
   - **Confidence:** the claim cannot be confirmed from the packet.

3. **昆 card and words/昆虫.md, "insect-related sense" of 昆 (UNVERIFIED, low).** The KANJIDIC2 and Kanjipedia senses are descendants, elder brother and insect. In the compound 昆虫, however, 昆 is traditionally glossed "many/crowd". The article's claim that 昆 carries an insect sense in this word is not shown. The compound itself (JMdict "insect") is fine. Suggest wording the card as "Kanjipedia lists an insect sense; 昆虫 is the compound".

4. **kanji/旺.md, "shining sense" (UNVERIFIED, low).** This is supported only by the author's note in `external-1` ("Flourishing/vigor and shining"). KANJIDIC2 lists only flourishing, successful, beautiful and vigorous.

5. **words/敢えて.md, scoped coverage (NEEDS FIX, minor).**
   - **Passage:** "negative constructions with different interpretations, including a historical emphatic-negative use" and "Do not mechanically translate every 敢えて + negative as 'deliberately not'".
   - **Problem:** JMdict 1212850 sense 2 (with a negative verb, "not necessarily / not particularly") is the common modern use, and the article never names it. 敢えて + a negated verb can also legitimately mean "deliberately did not".
   - **Remedy:** add one sentence and one example, such as 敢えて言うまでもない or 敢えて反対はしない, "not particularly".
   - **Confidence:** the sense is supported by the packet's JMdict extract.

# Optional
1. **words/斗.md:** "Other dictionary senses concern a building component and astronomy" omits the koto string sense (1444530 sense 4). Say "include" instead of implying a complete list.
2. **kanji/擁.md:**
   - The only example word is 擁護, so the embrace sense is not shown. 抱擁 (1603405) and 擁する (1545740) are in the families.
   - The phrase about おうご not being "an alternative … in every modern use" is awkward. It is a different word.
3. **kanji/擬.md:** "liken" comes from なぞら.える, which is outside the frozen KANJIDIC2 inventory. 擬える is not mentioned.
4. **kanji/敢.md:** "敢えて deliberately acts despite difficulty" is awkward for an adverb.
5. **words/斤.md:** "loaf-sized portions" is the author's gloss. JMdict says "loaf (of bread)".
6. **words/昆虫.md:** example 2 shows only that spiders are not 昆虫. It does not show that spiders can still be called 虫.
7. **Cross-facet pointer, not reviewed:** `labels-1` has 護 excluding 擁's neighbours but not 擁, while 擁 excludes 護. This is for the consistency/quiz reviewer.

# Limits
- The `web_fetch` calls to Weblio and Kanjipedia were denied (no interactive approval), so I made no live-source checks. All Daijisen and Kanjipedia claims rest on the packet's `external-1` author observations and the pinned JMdict and KANJIDIC2 extracts.
- I did not read `inventory.json`, the manifests, `native-word-reading-builder.txt`, or the quiz, reverse and gate files. They belong to the consistency/quiz facet.
- Findings 1 and 5 depend partly on usage judgement. I had no corpus access.
