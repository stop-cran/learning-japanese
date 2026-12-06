B203 ORIGINAL-REVIEWER CONFIRMATION — correctness + scoped coverage (complete report)

## Snapshot
Confirmation is at signed LOCAL fa83f731a870bb959707f7cd64e4b54c7b8a69bf (contentVersion b088cf159de0befb), compared with my initial review at 4dceeea9541e674633d5a7419694160651a6a6b7 (base 32498175e80dfa17a5c3846d5a3c058bcd053bcd). Nothing is published; official delivery is unchanged.

Inventory hashes match:
- packet inventory: 063481C2…9882 (63 files)
- confirmation inventory: C45B4772…cab0 (110 files)

Model: Claude Opus 5.5 (claude-opus-5.5), self-reported. Verify it against the execution record.

## Process addendum (initial run)
- I read b203-correctness-process-exception.json and accept it. My initial report's statement that all tool calls were serial is FALSE. One response issued two overlapping view calls:
  - content-contract-02, lines 1–63 (toolu_01G7tumq77aVHYRZrarpJHSj)
  - content-contract-03, lines 149–170 (toolu_01Rh3rQLmNikZ3X3m1kz8XHa)
  - maxCallsPerResponse was 2.
- That initial run stays recorded as non-serial. This confirmation does not rewrite it.
- A second inaccuracy, which I am correcting here: my initial Scope said content-contract-03..09 were read for "headings only". In fact content-contract-03 lines 149–170 were also read, in that overlapping call.
- In this confirmation I re-read the complete current content-contract-02 and then content-contract-03, serially, from b203-packet-fa83f731a870.
  - contract-02 contains the word-article body rules, quiz_exclusions, the typing-hint contract and the scene/strokes sections.
  - contract-03 contains grammar exercises, JLPT levels, chapters and vocabulary spans. It is not applicable to these articles.
  - Neither changes any verdict.
- All tool calls in this confirmation ran one per response. I spawned no agents and wrote no files.

## Scope (this confirmation)
Freshly read in full:
- The exception record and confirmation snapshot.txt.
- review-diff-01 and review-diff-02, which together form the complete exact diff.
- The revised common-01 and common-02 (all 9 new articles), reused-01 (all 5 retained articles), and content-contract-02 and -03.
- A targeted grep of frozen-01, source-record-01 and scope-01 for the 伽 grade and the 亮 kun reading.

Fresh source work done by me:
- Weblio Digital Daijisen 了察 (https://www.weblio.jp/content/了察). The returned entry text was complete:
  - heading: りょう‐さつ〔レウ‐｜リヤウ‐〕【了察／×諒察】
  - grammar: ［名］(スル)
  - definition: 相手の事情や立場などを思いやること
  - example: 「苦衷を―する」
  - The output was truncated after the entry, but only site navigation remained, so I did not fetch the rest.

Carried from the initial review (unchanged facets, not re-verified now):
- All JMdict families, external observations, comparison articles, quiz mappings, and my earlier Kanjipedia (亮, 伽, 伍) and Daijisen 楽人 checks.
- Unchanged articles carry those verdicts with that limitation: kanji 伊/伍/伶, words 伊/伶人/伽藍, and kanji 五/人/察/藍.

Not reviewed:
- Mechanical and code acceptance: the auditor, validator and tests in the diff, and the 110 confirmation evidence files beyond snapshot and review-diff. That work belongs to the consistency reviewer.
- Native/Type behaviour, renders and images, and Android, phone or font rendering.
- Comprehensibility and full consistency.
- I did not fetch Daijisen 苦衷; the supplied observation was not independently re-fetched.

## Revision verification
1. **kanji/亮.md:39.** The phrase "the source metadata preserves the undotted form あきらか" was removed.
   - The frozen kun is still あきらか (frozen-01:26), and the front matter still says kunyomi: [あきらか].
   - The remaining claims are unchanged and were previously verified: 亮らか, 亮 writes あき, and source-only status.
   - No regression. CLEAN.
2. **kanji/伽.md:68–70.** The new text says "KANJIDIC2 lists 伽 as a name-use (jinmeiyō) kanji."
   - Frozen-01:181 has grade "9", which is KANJIDIC2's jinmeiyō grade; the tag grade-9 agrees.
   - The caveats are retained: these Buddhist terms are not personal names, and name readings are out of scope.
   - This replaces the vaguer "source's name-use classification" with an accurate attribution. CLEAN.
3. **words/五.md:9.** New `typing_hint: Use the ordinary numeral kanji.`
   - The claim is accurate: 五 is the ordinary numeral, and the 伍 spelling is the formal variant that the body teaches.
   - The hint is 31 code points, plain, and has no forbidden characters (content-contract-02 typing-hint rules).
   - The body, reading, level, the 伍 paragraph and the sources are byte-identical to my earlier review.
   - Per contract-02, the cue appears only in Type, so it cannot mislead the teaching text.
   - Native grading is not my facet. CLEAN.
4. **words/亮察.md:27–34.** New attributed transitive construction.
   - My fresh check confirms the Daijisen heading 了察／×諒察, the ［名］(スル) classification and 「苦衷を―する」.
   - "を can mark the circumstances or feelings being considered" is supported by the entry's 事情や立場などを思いやる plus its を example.
   - Expanding the dash with the first headword spelling 了察 is legitimate.
   - 苦衷を了察する is read くちゅうをりょうさつする, which is correct. The translation "to understand someone's distress with sympathy" matches 思いやる and 苦衷 (inward distress).
   - The disclaimer is accurate and necessary: it says this is not an attested use of the 亮 spelling, and the article does not claim one.
   - The 亮察 example sentences, the Distinctive section (which correctly says Daijisen's heading does not include 亮) and the sources are unchanged. CLEAN.
5. **Regressions checked:**
   - kanji/亮 still links 亮察 consistently.
   - kanji/伍 still points to words/五 for the numeral spelling, and kanji/五:30 still mentions 伍.
   - The new readingSafetyAdditions for 伍 (い and いつ) change no learner text, and the frozen ゴ/いつつ readings are unchanged.
   - The external-evidence wording edits are consistent with the articles.
   - I found no contradiction.

## Verdicts
Comprehensibility and full consistency are UNREVIEWED for every file.

| File | Correctness | Scoped coverage | Basis |
|---|---|---|---|
| kanji/亮.md | CLEAN | CLEAN | fresh (diff) + carried |
| kanji/伊.md | CLEAN | CLEAN | carried; unchanged; re-read |
| kanji/伍.md | CLEAN | CLEAN | carried; unchanged; re-read |
| kanji/伶.md | CLEAN | CLEAN | carried; unchanged; re-read |
| kanji/伽.md | CLEAN | CLEAN | fresh (diff) + carried |
| words/亮察.md | CLEAN | CLEAN | fresh (diff + Daijisen) + carried |
| words/伊.md | CLEAN | CLEAN | carried; unchanged; re-read |
| words/伶人.md | CLEAN | CLEAN | carried; unchanged; re-read |
| words/伽藍.md | CLEAN | CLEAN | carried; unchanged; re-read |
| kanji/五.md | CLEAN | CLEAN | carried; unchanged; re-read |
| kanji/人.md | CLEAN | CLEAN | carried; unchanged; re-read |
| kanji/察.md | CLEAN | CLEAN | carried; unchanged; re-read |
| kanji/藍.md | CLEAN | CLEAN | carried; unchanged; re-read |
| words/五.md | CLEAN | CLEAN | fresh (diff) + carried |

## Findings
There are no NEEDS FIX findings.

The initial optional items O1–O5 were not addressed by the revision. They remain optional and their status is unchanged:
- O1: kanji/亮.md omits the KANJIDIC "help" gloss.
- O2: kanji/伊.md:25–26 "older grammatical uses" is vague.
- O3: words/伊.md:32–35 could say that 伊太利 and 伊太利亜 are tagged ateji, and that 伊太利 is also tagged rare.
- O4: words/伶人.md:31 "楽人 (がくにん)" has no cited source. Daijisen supports it, while pinned JMdict gives only がくじん.
- O5: the kanji/藍.md ラン row does not mention 伽藍.

New optional item:
- O6 (words/五.md:9). Contract-02 prefers language-neutral typing-hint values, and the app shows the value verbatim after a localized caption. The English sentence is valid and has precedent (亮察, 伊). A non-English locale would still see English text. This is a quiz/UX matter outside my facet. Confidence: high on the contract text.

## Limits
- This was a bounded confirmation and not a fresh blind run. Unchanged facets carry the initial source review, which was itself done under the disclosed one-time non-serial exception.
- Only one fresh external page was fetched (Daijisen 了察). Daijisen 苦衷, Nikkoku and Kanjipedia were not re-fetched now.
- The comparison articles and JMdict families were not re-read. Only the four diffed files can affect them, and none of those changes touches synonym or contrast text or the families.
- Set aside:
  - Judging whether the Type cue suffices for the native grader. That is a quiz/native matter.
  - Assessing the auditor and validator code changes. That is mechanical.
  - Treating the removed "undotted form" sentence as a coverage loss. The frozen reading and the 亮らか explanation remain.
- I did not look for, and was not given, any peer report or author scorecard.
