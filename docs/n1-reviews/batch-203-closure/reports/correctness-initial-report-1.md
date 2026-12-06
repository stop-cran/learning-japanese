B203 FIRST BLIND REVIEW — CORRECTNESS + SCOPED COVERAGE (complete report)

## Snapshot
- Review snapshot 4dceeea9541e674633d5a7419694160651a6a6b7; accepted/selection base 32498175e80dfa17a5c3846d5a3c058bcd053bcd; contentVersion 31b7c75578fc1f07. Signed LOCAL candidate only; I make no publication claim (official delivery remains 1038/1228, 190 remaining).
- Packet inventory SHA256 6255DEFE…5536 and mechanical inventory SHA256 475E78F3…ec4b matched the expected values. Every listed shard hash matched (0 mismatches).
- Reviewer: Claude Opus 5.5 (self-reported; not independently verified). All tool calls were serial and read-only. I spawned no agents, wrote no files and did not touch any repository.

## Scope
Assigned facets: correctness and scoped coverage.
Not reviewed: comprehensibility, full consistency/quiz-safety engineering and visual rendering.

What I read in full (packet b203-packet-4dceeea9541e unless marked):
- Setup: snapshot.txt (packet and mech) and inventory.json.
- Scoped articles: common-01 (kanji 亮 伊 伍 伶 伽), common-02 (words 亮察 伊 伶人 伽藍), reused-01 (kanji 五 人 察 藍; words/五) and changed-01 (B203 diff).
- Rules: rubric-01, format-01, content-contract-01, the applicable part of content-contract-02 (word article and typing hints, lines 1–63) and mech n1-contract-01.
- Evidence: support-policy-01, source-record-01, frozen-01, primary-01, scope-01, pin-01, dictionary-index-01, families-01..04 (complete) and external-01.
- Comparison articles: comparison-13 (俳優, 囚人, 大人, 寺, 寺院, 役者, 彼, 明らか, 汲む), comparison-12 (五つ only) and comparison-14 (理解, 考慮, 藍 word).

Read partially or by grep:
- content-contract-03..09: headings only. These are grammar, conditional and link sections, which I judged not applicable.
- quiz-supportMappings, quiz-readingDispositions and article-bindings: grep for the untagged justifications and dispositions only.
- reused-01: grep for reading rows.

Not read:
- comparison-01..11, the rest of comparison-12, and comparison-14 after the 藍 word article (酌む, 観察, 邦人, 虞美人草).
- stroke-evidence and the other quiz-* shards.
- Mechanical target, lint and native files.
- Images and renders.

Source work:
- Supplied: I treated author observations (external-01, source-record) as supplied evidence, not as verification.
- Fresh retrieval, done by me this session:
  - Kanjipedia 伽 (0000643800): on カ・ガ・キャ; meanings ①とぎ, 看病, ②梵語の音訳 (伽羅キャラ, 阿伽アカ); 下つき 僧伽(ソウカ)・(ソウギャ); formation: phonetic compound, 人 + sound element 加.
  - Kanjipedia 亮 (0007159200): on リョウ; kun あきらか・すけ; ① bright/clear (examples 亮察, 亮然), ② すけ, the second of the four official ranks under the ritsuryō system; formation: phonetic compound, 儿 + abbreviated 京 for sound; kotoba entry ▲亮らか(あき－らか).
  - Kanjipedia 伍 (0002090300), meaning and formation section only: originally a five-man military unit, by extension a formation (隊伍); ② いつつ, used in place of 五 in financial instruments and similar documents; formation: compound with both meaning and sound, 人 + 五.
  - Weblio Digital Daijisen 楽人: main heading がく‐にん; がくじん redirects to it; らくじん is a separate word.
  - One fetch of a guessed kotobank URL returned an unrelated page and was disregarded.
- I did not freshly fetch Daijisen 伊/伍/伽藍/了察, Nikkoku, Kokugakuin or Hakusuisha.

## Verdicts
Correctness and scoped coverage are judged separately. Comprehensibility and full consistency remain UNREVIEWED for every file.

| File | Correctness | Scoped coverage |
|---|---|---|
| kanji/亮.md | CLEAN | CLEAN (O1) |
| kanji/伊.md | CLEAN | CLEAN (O2) |
| kanji/伍.md | CLEAN | CLEAN |
| kanji/伶.md | CLEAN | CLEAN |
| kanji/伽.md | CLEAN | CLEAN |
| words/亮察.md | CLEAN | CLEAN |
| words/伊.md | CLEAN | CLEAN (O3) |
| words/伶人.md | CLEAN | CLEAN (O4) |
| words/伽藍.md | CLEAN | CLEAN |
| kanji/五.md (B203 edits) | CLEAN | CLEAN |
| kanji/人.md (B203 edits) | CLEAN | CLEAN |
| kanji/察.md (B203 edits) | CLEAN | CLEAN |
| kanji/藍.md (B203 edits) | CLEAN | CLEAN (O5) |
| words/五.md (B203 edits) | CLEAN | CLEAN |

For the retained articles, the verdict covers only the B203 edits and any contradictions with them. It does not blanket-reapprove inherited claims.

## Findings
No NEEDS FIX finding was established for either facet.

Key checks that passed:

1. Frozen KANJIDIC metadata (frozen-01) matches every new card exactly:

   | Kanji | Strokes | Radical | On | Kun | Quiz selection |
   |---|---|---|---|---|---|
   | 亮 | 9 | 亠 (no. 8) | リョウ | あきらか | リョウ |
   | 伊 | 6 | 人 (no. 9) | イ | かれ | イ |
   | 伍 | 6 | 人 (no. 9) | ゴ | いつつ | ゴ |
   | 伶 | 7 | 人 (no. 9) | レイ, リョウ | わざおぎ | レイ |
   | 伽 | 7 | 人 (no. 9) | カ, ガ, キャ, ギャ | とぎ | ガ |

   All other readings are marked source-only and are explained.

2. Support eligibility:
   - 伽藍 (1189470) is news2, which qualifies under the owner's news2/spec2 amendment.
   - 伊 (2252790) is spec1.
   - 亮察 (1614990, no ke_inf on 亮察), 伶人 (1556360) and the 伍 spelling inside 1268060 are untagged. Each has a written untaggedJustification in quiz-supportMappings, and no form carries an irregular, rare, outdated, ateji or gikun mark.
   - Reusing 五 for the exact 伍 spelling is sound. 1268060 binds 五 and 伍 to the same ご reading and sense 1. The s_inf ("伍 is used in legal documents") together with Kanjipedia's financial-documents note supports words/五.md:20–25 ("financial or other formal documents"). The outdated 伍つ spelling sits in a separate family (1268070) and is correctly described as outdated and not selected (kanji/伍.md:39).

3. Origin and phonetic claims match Kanjipedia, freshly checked for 亮, 伽 and 伍:
   - 亮: 儿 plus abbreviated 京 (kanji/亮.md:29–32).
   - 伍: 人 plus 五, originally a five-person unit (kanji/伍.md:28–31).
   - 伽: 人 plus 加 (kanji/伽.md).
   - "Kanjipedia … illustrates ギャ in 僧伽" (kanji/伽.md:65–66) is confirmed by the page's list of compounds (下つき), which shows 僧伽 (ソウカ)・(ソウギャ). The source record lists ギャ only as a reading-safety addition, so this claim was otherwise unevidenced; the fresh check resolves it.
   - すけ as a historical deputy-official title (kanji/亮.md:59–60) matches ② on the same page.

4. Word-level checks against the pinned families:
   - 伍長 = corporal (1268960).
   - 閼伽 あか (2223080), 伽羅 きゃら (1189460), 僧伽 そうぎゃ (1854000) and 僧伽藍摩 そうがらんま (2704540) all have the stated readings.
   - 日伊 にちい (1730230), 伊和 いわ (2847586), 伊語 いご (1155240) and 伊賀 いが (2845155) all match.
   - 伊太利 and 伊太利亜 (1021360) are ateji. words/伊.md:32–35 correctly keeps them out of practice.
   - Sense boundaries are kept intact:
     - Italy (sense 2) versus the Iga province (sense 1).
     - The numeral use versus the group/ranks use.
     - The gagaku musician versus the historical official post.
     - The whole-word temple meaning (JMdict sense 1) versus the suffix use (sense 2), with Daijisen cited for the free "temple buildings" use in words/伽藍.md:17–18.
   - 亮察 grammar (n, vs, vt) is supported. Its examples are explicitly metalinguistic and make no frequency claim.

5. Retained articles: none of the B203 lines in kanji/五, 人, 察, 藍 or words/五 contradicts the new articles or the pinned families. The comparison articles I read (寺, 寺院, 俳優, 役者, 彼, 明らか, 汲む, 理解, 考慮, 藍 word, 五つ) agree with the new synonym and contrast claims.

## Optional (none blocks the verdicts)
- **O1** (kanji/亮.md:24–27, scoped coverage). The frozen KANJIDIC meanings are "clear, help". The card covers only clear/bright. Kanjipedia also lists only the clarity meaning and すけ, so this is not an error. A one-line note that KANJIDIC also glosses "help" would complete the source coverage. Confidence: medium.
- **O2** (kanji/伊.md:26, scoped coverage). "older grammatical uses" is vague. It most likely refers to Kanjipedia's ただ/これ particle-like (助字) sense, which I did not freshly verify. Naming it (for example, "a literary particle これ/ただ") would make the claim checkable. Confidence: low–medium.
- **O3** (words/伊.md:32–35, scoped coverage). 伊太利 and 伊太利亜 are called "dictionary-recognized". JMdict marks both ateji and 伊太利 also rarely used. Saying "ateji, rare" would be more exact; the card already excludes them from practice. Confidence: high on the tags.
- **O4** (words/伶人.md:35, provenance). "楽人 (がくにん)" is correct: the fresh Daijisen check shows がくにん as the main heading, with がくじん cross-referenced to it. However, the only pinned family, JMdict 1607710, binds 楽人 to がくじん only, and the same spelling also reads らくじん, "carefree person" (2687060). The article cites no source for this reading. Adding "(also がくじん)" and a Daijisen citation would close the gap. Confidence: high.
- **O5** (kanji/藍.md:34 versus :45). The Readings row for ラン still illustrates only 藍色 らんしょく. The B203 Notes now link 伽藍 and say "藍 supplies ラン". Both lines keep ラン source-only, so they do not contradict each other. Mentioning 伽藍 in the row would align the two. Confidence: high.

## Limits
- The Daijisen, Nikkoku, Kokugakuin and Hakusuisha claims rely on the supplied external-01 observations. I did not fetch them myself, except Daijisen 楽人. These cover:
  - The Daijisen heading 了察／諒察 and the Nikkoku heading 諒察・了察・亮察.
  - Daijisen sense 1 Iga / sense 2 Italy for 伊.
  - Daijisen 伍 sense 2.
  - Daijisen buildings sense for 伽藍.
  - Daijisen historical-post sense and the Kokugakuin shrine use for 伶人.
  - The Hakusuisha dictionary title.

  The cards' wording is consistent with those observations, and I judged them low-risk. They are still supplied evidence, not my verification.
- I did not freshly fetch the Kanjipedia pages for 伊 and 伶. The さか.しい and わざおぎ readings, the cleverness sense, and the "older grammatical uses" basis rest on the source-record.
- Coverage gaps: comparison-01..11 and the remaining articles in comparison-12/14 were not read; I chose the applicable comparison articles by FILE headers. The mechanical lint, target, native-witness and stroke-evidence files were not used. No images or renders were inspected, so I make no browser, Android, phone or font claim.
- Considered and set aside:
  - Treating "formal documents" as conflicting with JMdict's "legal documents". Kanjipedia's 金銭証書 note and the qualified wording resolve it.
  - Flagging the title "court musician" against the body's "not only palace" text. It matches the JMdict gloss and the body qualifies it.
  - Flagging the identical りょうさつ reading lines in words/亮察.md example 2. That is a comprehensibility matter, outside my facets.
  - Calling the 伽藍 free-noun "buildings" example unsupported. Daijisen, as supplied, plus 大伽藍 and 七堂伽藍 cover it.
  - Treating the missing current-API values as contradictions. Per instructions, the frozen metadata takes precedence.
- I did not look for other reviews or author reports.
