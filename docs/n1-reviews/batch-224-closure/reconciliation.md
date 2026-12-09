# B224 review reconciliation

B224 adds the kanji 稀, 稜, 穣 and 竣 and the words 稜線, 豊穣 and 竣工. 稀 is taught through the existing kana-primary article まれ, which already recorded the 稀 spelling; its spelling sentence now links the card, and its identity, reading, examples, empty kanji list and quiz exclusions are unchanged. The retained kanji 工 links 竣工 on its コウ row and in Common words and adds JMdict 1341260 to its Metadata; the retained 線 links 稜線 on its セン row, and the retained 豊 links 豊穣. 稔 from the same source window is deferred: in its nine pinned families the 稔 spellings of 実り and 実る are rare forms, 豊稔 is archaic, the technical terms are untagged and 藤稔 is a grape variety.

One candidate was reviewed: R1 `0d7cd4a40c5fa86d458028351cac489d23d5cb52`, a signed commit whose sole parent is the public head `f31da40f8cbaf522ada0a15c8e75bb4233a81b39`. No file changed after the reviews, and no integration merge was needed.

## Reviews and verdicts

Three blind reviewers, each from a different model family, worked one after another on R1:

- **Correctness:** Anthropic, `claude-opus-5.5`.
- **Consistency and quiz safety:** OpenAI, `gpt-6.1-sol`.
- **Comprehensibility:** Google, `gemini-4-neon`.

Each initial report assessed all eleven paths. All eleven are CLEAN for correctness, consistency and quiz safety, comprehensibility and scoped coverage. No fix round and no owner exception were needed.

- **Digital Daijisen label on 稀 (correctness F1, Low, withdrawn):** The reviewer's two fetches of Kotobank's 稀 page (472007) returned only the Seisenban Nihon Kokugo Daijiten and Jitsū sections, so it asked whether the card's Digital Daijisen label was still accurate. It noted that no claim in the card body depends on Daijisen. A writer refetch saved during adjudication contains both declared Digital Daijisen sections, まれ【×稀／▽希】 and き【稀】［漢字項目］, as well as the Seisenban and Jitsū sections. Kotobank's responses vary between fetches, and the ledger already verifies pages by heading. The label matches the declared sections and was kept.

## Optional suggestions, not applied

Six optional suggestions were weighed against the cards and left unchanged:

- **稜線's second sense (correctness O1):** Seisenban's second sense of 稜線 equals 稜's second sense, and its own attestation is a ceiling meeting a wall, so "the line where two surfaces meet" would be slightly broader than "two faces of a solid". The article follows the Digital Daijisen wording of 稜's second sense, the edge of a polyhedron, which the reviewer confirmed.
- **稜's first noun sense (correctness O2):** Digital Daijisen's first sense of the noun 稜 is simply a corner or edge, and the card cites only its second sense. The reviewer judged the card accurate as worded; it already gives Kanjipedia's corner-or-edge sense and JMdict's "edge; angle".
- **うすい in a two-card pool (consistency P3, latent):** Kanjipedia gives うすい as a kun reading of 稀, and the card explains it, but KANJIDIC2 does not list it, so it is not in the reading metadata. A recorded two-card pool of 稀 and 薄 offers うすい as a wrong kun choice for 稀 in 128 of 128 trials. The app draws reading options from the whole stack, and the N1, All, Starter plus 稀 and Starter plus 稀 plus one holder pools showed no exposure in 64 seeds each. The static ordering ranks 55 safe kun keys ahead of うすい in N1 and All, and 6 in Starter plus 稀 plus 薄 (ま, まえ, まさに, まず, まなぶ, まるい); a question needs three. Adding うすい would change the frozen KANJIDIC2 reading arrays that every card keeps, so the residual is recorded as a limit for reduced custom pools.
- **Holding 稔 (consistency coverage caution):** The reviewer read the nine pinned 稔 families and agreed that 稔り and 稔る are rare spellings whose priority tags belong to the 実 spellings. It noted that entry 2841057 includes the untagged 稔りの秋 without a rare or outdated flag, and that an absent frequency tag alone does not disqualify a spelling. Holding 稔 is a conservative selection, not proof that no unflagged candidate exists. The final reconciliation will assess 稔りの秋 explicitly.
- **Reading of 書きかえ字 (comprehensibility suggestion 1):** The reviewer suggested adding かきかえじ after 書きかえ字. The term directly follows its English gloss, substitute spelling, and is cited only as Kanjipedia's label for the relation between 稀 and 希; the gloss carries the teaching point.
- **いつ and みいつ (comprehensibility suggestion 2):** The reviewer suggested "read いつ / みいつ" where the Meaning section says "majestic authority, read みいつ". That sentence follows Kanjipedia's own label for the sense, and the reviewer found the Readings table, which distinguishes 稜威 (いつ) from 御稜威 (みいつ), clear.

## Scope and evidence

**Shared sample.** The shared sample was:

- all seven new articles;
- the changed reading rows, Common words entries, Metadata line and spelling sentence on 工, 線, 豊 and the word まれ, with their direct interactions.

**Dictionary support.** 63 pinned JMdict families cover the five window kanji: 31 for 稀, 16 for 稜, nine for 稔, four for 穣 and three for 竣. Twenty-one more entries were checked as comparisons. They support three new word identities, the reuse of まれ and sixteen reading dispositions. まれ carries ichi1, news1 and nf24 on the 稀 spelling and is marked as usually written in kana; 竣工 carries news2 and nf47; 稜線 and 豊穣 carry no frequency tags and are taught on their dictionary headings, not on a frequency claim. 竣功 appears only as JMdict's rarely used form of 竣工, and the outdated 豊穰 is not written in learner content.

**Readings.** Four readings are practised: まれ on 稀, リョウ on 稜, ジョウ on 穣 and シュン on 竣. キ, ケ and まばら on 稀, ロウ, いつ and かど on 稜, わら and ゆたか on 穣, and ドウ, わらわ, わらべ and おわる on 竣 are explained as source readings only. Kanjipedia's うすい for 稀 and みのる for 穣 are explained in the card bodies but are not in the reading metadata.

**Links.** All seven mapped kanji–word pairs link both ways: 稀 to まれ, 稜 and 線 to 稜線, 穣 and 豊 to 豊穣, and 竣 and 工 to 竣工.

**Evidence handling.** A reviewer's link to evidence does not imply the reviewer personally read every external source. Kotobank's raw responses differ between fetches, so the dictionary pages were checked by heading and source terms, not byte identity. The batch declares 20 Kotobank headings, each hashed from a page capture saved on 2026-12-09.

**Quiz safety.** The installed checks covered 40 kanji and 27 word meaning-exclusion pairs. The curated distractors are:

- 程, 稲 and 稚 for 稀;
- 陵, 税 and 秩 for 稜;
- 壌, 譲 and 稼 for 穣;
- 俊, 峻 and 唆 for 竣.

Selector trials ran against Android core `fb79ecd8` on 2,129 kanji and 5,891 words. None of their meaning-exclusion or reading checks failed. Each Type stage ran 44 inputs, and removing the targets' declarations changed no grade. 豊穰, 竣功, しゅん工 and りょう線 are graded Wrong, as are 稀 and 希 typed for まれ, whose identity is the kana spelling.

Small-pool trials on R1 ran 290 kanji arms with one hit, the 稀 and 薄 pool described under P3. The 30 word arms had four hits, all inherited from the public parent and reproduced in a control run on the parent manifest: in a two-card pool, 句 makes く a wrong option for 九, and the published 芯 makes しん a wrong option for 心, 神 and 親, each in 128 of 128 trials. B224 neither introduced nor fixed them.

The reverse kanji screen, over 2,125 retained kanji, found no new ordinary or name-only reading collision and no new meaning option. The whole-word screen scanned 219,335 JMdict entries against 5,888 retained words and found no retained word that the new readings りょうせん, ほうじょう or しゅんこう could newly answer.

**Reviewer evidence limits.** All three reviewers read the shared-read list and every file it names, one call per response, with no overlapping calls.

- The correctness reviewer freshly fetched Kanjipedia's 稀, 稜, 穣 and 竣 pages and Kotobank's 稀, 稜, 稜線, 穣, 竣, 竣工 and 豊穣 pages, and read the issue's point 4 contract. It read the three JMdict family packets only in part (123 of 742, 93 of 779 and 35 of 442 lines) and did not read the quiz, typing or render evidence.
- The consistency reviewer freshly fetched Kanjipedia's 稀 page and Kotobank's 稜線, 豊穣 and 竣工 pages and read the pinned Android reading, meaning and typing code. It read five larger diagnostic files in part. During an accounting check it opened the candidate ledger, whose selection and support reasons repeat material in the shared packet; it opened no separate writer rationale and no other reviewer's report. It disclosed this itself, so its report is counted as a disclosed, not pristine, blind review.
- The comprehensibility reviewer read the content format and the issue's point 4 contract, accepted the link, example, reciprocity, rare-glyph, validator and gate results as recorded, and fetched no external page.

The receipts record screenshot requests, not confirmed pixel exposure:

- comprehensibility: 17 requests;
- consistency: five;
- correctness: none.

**Validation and delivery limits.** The canonical validator reported zero errors, and the suite passed 528 tests.

Historical lint reported 9 errors and 18 warnings:

- Eight errors object to the phonetic key and structure tags on the four new kanji, which the current authoring rules support. The ninth is the inherited missing グ row on 工, present on the parent.
- One warning is the まれ example on 稀, whose article keeps its empty kanji list. Nine come from the retained 工, 線 and 豊, which are outside the N1 index and had no quiz fields on the parent either. Eight come from unchanged reused words without a JMdict id or Dictionary line.

The metadata scan lists six whole-run gaps, all on retained 工 and 線 lines and identical to the parent. The historical quiz-safety check reported zero errors and 39 warnings, each an exclusion not mentioned in Notes (稀 6, 稜 10, 穣 11, 竣 12).

The examples are not quotations, and dictionary pages support readings, senses and register, not frequency. No new article contains a rare glyph; the retained 線 keeps its inherited U+2EAF on line 24.

The authoring ledger verified 2,333 required pairs, including all 810 frozen pairs. The four **locally built** packages hold 11,561 files and 39,407,774 compressed bytes. The local archive verified 11,560 runtime hashes with no legacy warnings.

The 22 browser page captures of the eleven articles, seven far-edge table captures and four contact sheets are not handset, font or scheduling checks, and no Android import receipt was produced for B224. Public signatures, CI, the served ZIP and downloads belong to the later publication receipts.

B221 cites six Kotobank sections on its kanji pages without a heading declaration in its record. That remains a separate maintenance item; B224 did not reverify them.

After publication, 1,139 of the 1,228 frozen additions will have cards (1,133 N1 and six preserved N2 placements) and 89 name-use rows will remain; the other four of the 1,232 source rows were pre-existing members. This batch does not complete issue 60.
