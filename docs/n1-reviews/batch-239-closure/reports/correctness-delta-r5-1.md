Snapshot: bb724476fd9be98366cbc34a4405789103594ebe
Model: Claude Opus 5.5 (claude-opus-5.5)
Facet: correctness and scoped coverage. This is a delta recheck against r4 7319917ece33fd879383b69fce9aab3d56174344 on base 552bab5ec40907b5f043731c5e25b06347e92c80.

## Reconciliation of r4 items

**F1 (kanji/綜.md, gloss of 綜麻): RESOLVED.**
The Notes now read: 綜麻 read へそ, "bobbin; reel," which Kanjipedia defines as a coil of spun thread.
- JMdict 2848510, as pinned in jmdict-entries.xml, has the forms 巻子 and 綜麻 with the reading へそ and glosses bobbin, reel and spool. "Bobbin; reel" is a faithful subset.
- Kanjipedia kotoba 0004284900 has 紡いだ糸を環状に巻きとった束. This is in 06 kanjipediaWords and in the short clause in revision-sources, with capture sha 4cbec5ff…. "A coil of spun thread" is a faithful rendering.
- The unsupported "for the loom" is gone.

**F2 (words/栄耀.md, 栄耀栄華を極める): RESOLVED.**
- The phrase is now attributed to Digital Daijisen only. Weblio's 栄耀栄華 entry has the example with 極める in kanji (06 headedSections; short clause, capture 741404d7…). [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
- The card adds "Kanjipedia writes the verb in kana, 栄耀栄華をきわめる". Kanjipedia kotoba 0000390300 has the example with きわめる in kana (06 kanjipediaWords; short clause, capture b5cdaeed…). [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
- The translation "to live at the height of wealth and splendor" is unchanged and faithful.

**Optional notes (聡明's また、そのさま; 経綸's しょうか line): OPTIONAL. No change was made and none is needed.**

## Regression check of the changed passages (08-article-delta.diff = r4-r5.diff, article part)

**kanji/綜.md.** Only the F1 sentence changed. No regression: the surrounding あぜ, まじ.える/おさ and へ claims are byte-identical.

**words/錯綜.md.**
- `typing_hint: Second kanji has 糸 beside 宗.` is supported.
  - Kanjipedia 綜 has 形声。糸と、音符宗(ソウ) (short clause, capture 429fd6f5…; 06 characterEntries formationMarker 音符宗(ソウ)).
  - 字通 has 声符は宗.
  - The hint excludes 錯雑, since 雑 has no 糸 or 宗. It also excludes 紛糾's 糾 and the look-alike 縦, which have 糸 but not 宗.
- The new sentence is accurate:
  - 錯綜 and 錯雑 share 錯.
  - 糸 "thread" is the standard gloss.
  - 雑 "miscellaneous" matches the card title of kanji/雑.md, which revision-sources lists under cardTitles.
  - 錯雑 is in JMdict 1298430 (complication, intricacy).

**words/聡明.md.**
- `typing_hint: first kanji in 14-stroke form` is supported. KANJIDIC2 gives 聡 14 strokes (04-declarations; kanjidic2Strokes).
- The hint distinguishes 聡 from 聰, which 字通's 聡 heading gives as 旧字 17画 (06 headedSections, kotobank 聡-551730). No stroke count is claimed for 聰.
- "the older spelling 聰明, written with the older form of 聡" is supported:
  - JMdict 1596470 marks 聰明 &oK;.
  - Digital Daijisen heads 聡〔聰〕.
  - 字通 has 旧字.
  - The 06 glyphImages identify 11964a.gif as 聰, the older form of 聡. That identification is author-supplied.
- No regression to the Pillow Book or news2 sentence.

**words/栄耀.md.**
- `typing_hint: Second kanji has 光 on the left.` is supported.
  - Kanjipedia 耀 has 意符光(ひかり)と、音符翟(テキ)→(エウ) (short clause, capture 7fe63d24…; 06 formationNote 意符光（ひかり）).
  - In the glyph, 光 stands on the left and 翟 on the right. This agrees with the 耀 card's unchanged statement that radical 羽 is at the upper right.
  - The hint excludes 華.
- The new sentence is accurate: 光 "light" is the standard gloss, and 華 "flower; splendor" is a subset of kanji/華.md's title "flower; splendor; showiness" (cardTitles).
- The F2 rewrite keeps the translation and grammar intact.

**Ledger (docs/n1-sources/batch-239-progress.json).**
- 綸子's new wording, "is not selected as evidence of a regular リン allocation for 綸", is accurate. Its supporting facts are unchanged: Digital Daijisen's note that りん (of 綾) and ず (of 子) are 唐音, which I confirmed live in r4, and the JMdict spelling 綾子. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
- The 栄耀 reason and untaggedJustification now say the Type prompt "shows the English title, tags and a spelling hint but not the reading". This is consistent with the new typing_hint and with the contract described in revision-sources.
- Everything else in both fields is byte-identical.

**Verdict: no new claim is unsupported, and there are no regressions.** The rest of the 06 evidence, re-read for this pass, is identical in substance to r4, including the same 33 rejectedSupportCandidates (now with the 綸子 wording) and the held row 耶. 09-revision-bindings confirms 4 changed scopes and 8 unchanged.

## Verdicts (correctness / scoped coverage)

| Path | Correctness | Scoped coverage | Basis |
|---|---|---|---|
| kanji/綜.md | CLEAN | CLEAN | F1 resolved |
| kanji/綸.md | CLEAN | CLEAN | carried forward from r4; byte-identical |
| kanji/耀.md | CLEAN | CLEAN | carried forward from r4; byte-identical |
| kanji/聡.md | CLEAN | CLEAN | carried forward from r4; byte-identical |
| words/錯綜.md | CLEAN | CLEAN | |
| words/聡明.md | CLEAN | CLEAN | |
| words/経綸.md | CLEAN | CLEAN | carried forward from r4; byte-identical |
| words/栄耀.md | CLEAN | CLEAN | F2 resolved |
| kanji/明.md | CLEAN | CLEAN | carried forward; byte-identical |
| kanji/栄.md | CLEAN | CLEAN | carried forward; byte-identical |
| kanji/経.md | CLEAN | CLEAN | carried forward; byte-identical |
| kanji/錯.md | CLEAN | CLEAN | carried forward; byte-identical |

## New actionable findings

None.

## Optional suggestions (non-blocking)

1. **Hint capitalization.** 聡明's hint, "first kanji in 14-stroke form", is lower case with no full stop, while 錯綜 and 栄耀 use "Second kanji has … ." This matches the mixed published precedents (遥拝's "first kanji in 12-stroke form", 友誼's "second kanji has 言 on the left"), so it is purely cosmetic.
2. **The 栄曜 spelling.** The Seisenban heads 栄耀 as 【栄耀・栄曜】 (06 headedSections, kotobank 栄耀-443399), but the card does not mention 栄曜. The new hint, 光 on the left, would also exclude 栄曜 (曜 has 日 on the left). That is acceptable, because the card teaches the JMdict spelling. A one-clause mention is optional and is outside the changed-claim scope.

## Material read (all directly viewed, one call each, no access denials)

**Blind packet** (F\b239-bb724476fd9b-blind\), read in full:
- shared-read-list.json
- 01-snapshot.json
- 02-articles-01.txt to 02-articles-06.txt
- 03-retained.diff
- 04-declarations.json
- 05-relevant-families-01.xml
- 05-relevant-families-02.xml
- 06-publisher-evidence.json, lines 1–450, 450–900, 900–1420 (to the end, line 1411)
- 08-article-delta.diff
- 09-revision-bindings.json

**Delta evidence** (F\b239-bb724476fd9b-delta-evidence\), read in full:
- revision-sources.json
- jmdict-entries.xml (2848510, 1298430, 1298440, 1596470, 1173880, 1173980, 1794740)
- r4-r5.diff

## Limits

- **No live pages were checked in this pass.** The Kanjipedia 綜麻, Kanjipedia 栄耀栄華, Weblio 栄耀栄華 and Kanjipedia 綜/耀 formation clauses rely on author-supplied evidence: the 06 publisher captures and the hashed short clauses in revision-sources. The r4 live checks still stand: Kanjipedia 竜 and 陶 search results, and Weblio 綸子 and 聡明.
- **Supplied claims I did not verify:**
  - the gates/lint byte-identity
  - the link check (173 relative and 61 external)
  - the 48-case Type harness and its 27 changed hint cells
  - the selector byte-identity
  - the typing-hint display contract
- **Files I did not read:** typing-contract.md, b239-r5-revision-comparison.json and b239-r5-revision-allowed.json. They are not required reads.
- **No images inspected:** no render images and no glyph GIFs.
- **The 聰 = 17 strokes figure** comes from 字通's heading text in 06, not from KANJIDIC2.