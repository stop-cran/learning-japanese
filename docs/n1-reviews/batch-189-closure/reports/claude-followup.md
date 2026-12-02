# Snapshot
- Revision `ac362b4a642ba9f97fc14feae4636b61cddbd013`, confirmed against `672c445d6ca5cef8ba9adb2582fa33a734436013`.
- Reviewer: Claude Sonnet 5.5.
- Read serially, one call per response: all 6 article files, the comparison file, both diff files, the external file, the source-evidence index, families 1–9 and the frozen file.

# Scope
- **Reviewed:** correctness (readings, allocation, restricted senses, constructions, examples, formation claims) and scoped coverage.
- **Replayed in full:** the 10 new kanji, the 16 new words, the 11 reused cards and the 5 comparison articles.
- **Evidence checked:** the 13-article diff, all 211 JMdict families, frozen metadata and the attributed observations, including `originalCharacterEntries`.
- **Not reviewed:** comprehensibility, consistency and quiz safety.

# Verdicts
Correctness and coverage are the same for every article listed below.

| Article | Correctness / Coverage |
|---|---|
| kanji 舶 艇 艦 芳 菌 薫 藍 | CLEAN / CLEAN |
| kanji 茎 | CLEAN / CLEAN. The new なかご note matches 1695530 (spellings 中子/中心/茎, "core", "tang (of a sword)"). The link to 中心 (1424550) is correct. |
| kanji 薪 | CLEAN / CLEAN. It separates the standard-use table from valid まき and matches the 1365010 restrictions. |
| kanji 藤 | CLEAN / CLEAN. つづらふじ matches 2464550 sense 1 (usually kana, "Chinese moonseed"). 葛藤 かっとう matches 1208780. |
| words 競艇 | CLEAN / CLEAN. ボートレース matches 2004710 ("boat race", no restriction), and the article does not make it exclusive to motorboats. |
| words 船舶 | CLEAN / CLEAN. The 舟 tendency note matches 1602800 s_inf "舟 is often small and hand-propelled". |
| words 芳しい | CLEAN / CLEAN. See Finding 1. |
| words 薪 | CLEAN / CLEAN. 1365010 sense 1 is "usu. まき", and sense 2 (stagr たきぎ) is kindling. 薪能 matches 2146300 "noh theater performed at night by a fire". |
| words 薫風 | CLEAN / CLEAN. It matches 1247370 "balmy breeze; summer breeze". The translation no longer uses "kunpuu". |
| words 香る | CLEAN / CLEAN. 風薫る五月 is parsed as 風 (subject) + 薫る (attributive) + 五月, "May with its fragrant breeze". That is a noun phrase, as in the 0001737300 observation. 1589830 covers 薫る as a spelling. |
| words 細菌 芳香 | CLEAN / CLEAN. The new related entries 1293780 and 1283060 are accurate. |
| words 舶来 艦艇 艦隊 茎 菌類 薪炭 藍 藤 | CLEAN / CLEAN |
| Reused cards 態 来 炭 競 細 船 隊 類 風 香 香り | CLEAN / CLEAN. Only links and metadata changed, and there are no regressions. |
| Comparison articles 中心 最近 香水 船 舟 | CLEAN / CLEAN |

# Findings
**Original findings**
1. **芳しい example: RESOLVED.**
   - The new example 一輪の花が芳しい香りを放つ is attributed to Kanjipedia 0006341500 and has kana and a translation.
   - 1578885 sense 1 is "sweet-smelling; fragrant; aromatic", so the usage is supported.
   - The かぐわしい entry (2073750, usually kana) is correctly kept as a separate reading, and no frequency claim is made.
   - This rests on the author's attributed Kanjipedia observation, not my own retrieval.
2. **Optional 1, 薪 allocation: RESOLVED.** The article says まき is valid and drilled, and it drops the kindling-branch jargon.
3. **Optional 3, ボートレース: RESOLVED.**
4. **Optional 4, 舟 nuance: RESOLVED.**
5. **Optional 5, "kunpuu": RESOLVED.**
6. **Optional 2, 舶来 dated register: OPTIONAL.** JMdict 1475450 has no register tag. No learner claim was added, so this is not a defect.
7. **Optional 6, source-only readings: DISCLOSED.** The disclosure covers 茎 ケイ/キョウ, 薪 たきぎ, 藍 ラン and 藤 トウ/ドウ. The wording "no verified word example" does not assert that no such word exists.

**New or changed items:** the なかご comparison, the usually-kana つづらふじ, the 風薫る五月 parsing and the 薪能 translation are all correct. I found no new defects or regressions. The headers, frozen readings and metadata match the frozen file.

# Optional
- 舶来 could later get a dated-register note if a dictionary confirms one.

# Limits
- The Kanjipedia and original-character observations were supplied by the author. I did not fetch them again.
- I did not independently verify the formation claims (for example 舶/白 and 艦/監). They are hedged in the articles as a "Modern-shape mnemonic, not etymology".
- No frequency, native-speaker or device verification.
- The viewer shows no line numbers, so I cited passages instead.
- The other facets were not reviewed.
