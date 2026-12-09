# B223 review reconciliation

B223 adds the kanji 磯, 祐, 禄 and 秦 and the words 磯, 貫禄 and 先秦. 祐 is taught through the retained word 天佑, which the dictionaries also spell 天祐. The retained kanji 先 links 先秦 on its セン row and adds JMdict 2249220 to its Metadata; the retained 貫 links 貫禄 on its カン row and in Common words; and the retained word 天佑 links 祐 and cites the Seisenban and Jitsū 天祐 sections. 禎 from the same source window is deferred: its two pinned families are 禎祥, with no qualifying support, and 嘉禎, an era name marked as a historical term.

Two candidates were reviewed, each a signed commit whose sole parent is the public head `005a03536c425a2603edc32d7209a152f1af3c51`:

- R1 `2c20fad360f10ba4b87be1e8dcaca818313f0055`;
- R2 `d2421c059cdd446b60b10824903adb032975384c`, which removed the word card for 秦 alone (しん), added 先秦 せんしん with reciprocal links from 秦 and 先, limited 秦 alone to recognition on the kanji card and declared three more Kotobank headings.

No file changed after the R2 reviews, and no integration merge was needed.

## Reviews and verdicts

Three blind reviewers, each from a different model family, worked one after another:

- **Correctness:** Anthropic, `claude-opus-5.5`. Initial report on R1, delta report on R2.
- **Consistency and quiz safety:** OpenAI, `gpt-6.1-sol`. Initial report on R1, delta report on R2.
- **Comprehensibility:** Google, `gemini-4-neon`. Initial report on R2.

Each of the three final reports assessed all ten paths on R2. All ten are CLEAN for correctness, consistency and quiz safety, comprehensibility and scoped coverage. No owner exception was needed.

- **しん offered for 心, 神 and 親 (consistency P2, resolved):** R1 taught 秦's シン through a word card for 秦 alone, read しん. That reading is also a JMdict reading of the retained 心, 神 and 親. Android's word reading options protect only the target's own reading and ignore quiz_exclusions (`Words.kt` lines 258 to 269 at Android `fb79ecd8`), so recorded two-card trials offered しん as a wrong choice for those three words in 128 of 128 seeds.
  - R2 removed the card and taught シン through 先秦 せんしん (JMdict 2249220), whose only sense is the pre-Qin period. Bare 秦 (しん) is now marked on the kanji card as recognition only.
  - The consistency delta report on R2 marked the finding resolved after its own scan of the full pinned JMdict found no retained word card read せんしん, and after reading the app's reading-option code. The correctness delta report found no regression and closed its matching optional note (O4).
  - The app behaviour is unchanged: the published word 芯 still makes しん a wrong option for 心, 神 and 親 in such pools. That is an app limitation inherited from the public parent, not a B223 finding.
- **Legacy lint (correctness O5, withdrawn):** The correctness reviewer noted the historical lint's tag-prefix and phonetic-key errors and did not count them as a finding, because the packet identifies that run as a legacy check rather than the current validator, and the canonical validator reports zero errors.

## Optional suggestions, not applied

Six optional suggestions were weighed against the cards and left unchanged; the two about 先's セン row are taken together:

- **貫禄's parts (O1):** The article says that "pierce" and "stipend" do not add up to the modern meaning. Daijisen's third 禄 sense, a person's weight or dignity, is illustrated by 貫禄 itself, so "do not obviously add up" would be more precise. The sentence names only the basic meanings of the two kanji and is not wrong.
- **ありそ attribution (O2):** kanji/磯.md credits the reading ありそ for 荒磯 to the Seisenban Nihon Kokugo Daijiten, while the ledger credits Kanjipedia and the Digital Daijisen 磯 kanji item. The reviewer checked that all three attest it.
- **天佑's kanji list (O3):** The retained 天佑 article lists the kanji 天 and 佑, and its typing hint asks for 佑. 祐 is linked through the documented spelling 天祐 in its Meaning section, not through its kanji list or a Type identity. Adding 祐 to the list would change the article's own spelling contract and typing behaviour.
- **An N1 word on an N5 card (O6):** 先 is an N5 starter card, and its セン row now ends with the history term 先秦. The correctness reviewer suggested marking it as advanced, and the comprehensibility reviewer suggested an inline gloss such as "pre-Qin" if the table format later expands; it judged the row acceptable as written. The row keeps its existing style, the linked article gives the meaning, and 先's level, readings and quiz declarations are unchanged.
- **Preselection screen:** The off-tree screen of the proposed words, run on the public parent before R1, included 秦 alone (しん) and showed its collision with 心, 神 and 親. It was not rerun for 先秦 and is not presented as rerun. The R2 whole-word screen, the consistency reviewer's own scan of the full pinned JMdict and the installed R2 trials cover 先秦 directly.

## Scope and evidence

**Shared sample.** The shared sample was:

- all seven new articles;
- the changed reading rows, Metadata line, Common words entry, citation and direct interactions on 先, 貫 and the word 天佑.

**Dictionary support.** 83 pinned JMdict families cover the five window kanji: 36 for 磯, 35 for 禄, six for 祐, four for 秦 and two for 禎. Nineteen more entries were checked as comparisons. They support three new word identities, the 天祐 spelling of the retained 天佑 and ten reading dispositions. 磯 carries the news1 and nf16 tags; 貫禄, the 天祐 spelling and 先秦 carry no frequency tags, and 先秦's only sense is marked as a historical term. 始皇帝 has no entry in the pinned JMdict, so the 先秦 article's history rests on declared Kotobank headings.

**Readings.** Four readings are practised: いそ on 磯, ユウ on 祐, ロク on 禄 and シン on 秦. キ on 磯, ウ and たすける on 祐, さいわい and ふち on 禄 and はた on 秦 are explained as source readings only, and 秦 read alone as しん is for recognition.

**Links.** All eight mapped kanji–word pairs link both ways: 磯, 祐, 天, 佑, 禄, 貫, 秦 and 先 to their words.

**Evidence handling.** A reviewer's link to evidence does not imply the reviewer personally read every external source. Kotobank's raw responses differ between fetches, so the dictionary pages were checked by heading and source terms, not byte identity. The batch declares 22 Kotobank headings, each hashed from a page capture saved on 2026-12-09.

**Quiz safety.** The installed checks covered 52 kanji and 30 word meaning-exclusion pairs. The curated distractors are:

- 機, 幾 and 碑 for 磯;
- 祝, 右 and 石 for 祐;
- 緑, 録 and 禍 for 禄;
- 奏, 泰 and 春 for 秦.

Selector trials ran against Android core `fb79ecd8` on 2,125 kanji and 5,888 words. None of their meaning-exclusion or reading checks failed. Each Type stage ran 47 inputs. Removing the targets' declarations changed no grade; it only removed the retained 天佑's hint "Use the spelling with 佑." from its seven rows. Typing 天祐 for 天佑 is graded Wrong in both stages, which O3 records.

Small-pool trials on R2 ran 92 kanji arms with no hit. The 30 word arms had four hits, all inherited from the public parent and reproduced in a control run on a commit with the parent's identical manifest: in a two-card pool, 句 makes く a wrong option for 九, and the published 芯 makes しん a wrong option for 心, 神 and 親, each in 128 of 128 trials. B223 neither introduced nor fixed them.

The reverse kanji screen, over 2,121 retained kanji, found no new ordinary or name-only reading collision. The whole-word screen scanned 219,335 JMdict entries against 5,885 retained words and found no retained word that the new readings いそ, かんろく or せんしん could newly answer.

**Reviewer evidence limits.** The two delta reviewers on R2 read the shared-read list and every file it names, one call at a time, and each freshly fetched Kotobank's 先秦 page. The consistency reviewer also scanned the full pinned JMdict and read the pinned Android reading-option code. The comprehensibility reviewer read the same files one call at a time, accepted the link, example, reciprocity, rare-glyph, validator and gate results as recorded, and fetched no external page.

The correctness reviewer's first turn on R1 and its first delta turn on R2 each issued two view calls in one response. Both turns are kept as nonqualifying attempts and compose no verdict; the reviewer repeated each turn serially in the same session, and those repeats are the counted reports. The counted delta turn carried forward, without re-running them, the earlier turn's checks of links, gates, the validator, Type rows, one render and a search for references to the removed card. The consistency delta turn was first captured without its link to the earlier stage and was recaptured from the same session; the report text is identical.

On R1, the correctness reviewer freshly fetched Kotobank's 磯, 秦, 禄 and 貫禄 pages and Kanjipedia's 磯, 祐, 禄 and 秦 pages, and the consistency reviewer fetched Kanjipedia's 祐 page and Kotobank's 天祐 page. The consistency reviewer's fetch of Kotobank's 秦 page returned encyclopedia history rather than the declared dictionary sections, and it claimed no recheck of those headings.

The receipts record screenshot requests, not confirmed pixel exposure:

- comprehensibility: 16 requests;
- consistency: three in the initial review and three on R2;
- correctness: none in the counted reports, and one in the nonqualifying delta turn.

**Validation and delivery limits.** The canonical validator reported zero errors, and the suite passed 528 tests.

Historical lint reported 8 errors and 7 warnings:

- Seven errors object to the phonetic key and structure tags on the four new kanji, and one to the inherited tags on 貫. The current authoring rules support those declarations.
- One warning is the variant spelling 天祐 used on 祐 for the headword 天佑. The other six come from the retained N5 card 先, which is outside the N1 index and had no quiz fields on the parent either, and its unchanged linked words 先月, 先頭 and 真っ先.

The metadata scan lists 18 whole-run gaps, all on retained 先 (11) and 天 (7) lines and identical to the parent. The historical quiz-safety check reported zero errors and 51 warnings, each an exclusion not mentioned in Notes (磯 15, 祐 18, 禄 16, 秦 2).

The examples are not quotations, and dictionary pages support readings, senses and register, not frequency. None of the ten articles contains a rare glyph.

The authoring ledger verified 2,326 required pairs, including all 810 frozen pairs. The four **locally built** packages hold 11,550 files and 39,390,763 compressed bytes. The local archive verified 11,549 runtime hashes with no legacy warnings.

The 20 browser page captures of the ten articles, six far-edge table captures and four contact sheets are not handset, font or scheduling checks, and no Android import receipt was produced for B223. Public signatures, CI, the served ZIP and downloads belong to the later publication receipts.

B221 cites six Kotobank sections on its kanji pages without a heading declaration in its record. That remains a separate maintenance item; B223 did not reverify them.

After publication, 1,135 of the 1,228 frozen additions will have cards (1,129 N1 and six preserved N2 placements) and 93 name-use rows will remain; the other four of the 1,232 source rows were pre-existing members. This batch does not complete issue 60.
