B223 r2 delta re-review (correctness + scoped coverage), candidate d2421c059cdd446b60b10824903adb032975384c (parent 005a0353). Attempt 3. Every response in this attempt made exactly one direct tool call. There were no concurrent calls, wrappers, agents or background work, and no denials. Model: Claude Opus 5.5 (claude-opus-5.5).

## Verdicts
| Path | Correctness | Scoped coverage |
|---|---|---|
| kanji/磯.md | CLEAN | CLEAN |
| kanji/祐.md | CLEAN | CLEAN |
| kanji/禄.md | CLEAN | CLEAN |
| kanji/秦.md | CLEAN | CLEAN |
| words/磯.md | CLEAN | CLEAN |
| words/貫禄.md | CLEAN | CLEAN |
| words/先秦.md | CLEAN | CLEAN |
| kanji/先.md (retained) | CLEAN | CLEAN |
| kanji/貫.md (retained) | CLEAN | CLEAN |
| words/天佑.md (retained) | CLEAN | CLEAN |
| docs/n1-sources/batch-223-progress.json (ledger; via 17 diff and 24) | CLEAN | CLEAN |

## Actionable findings
None.

## Checks on the r2 changes
- **words/先秦.md: identity**
  - The headword, reading せんしん, single sense "pre-Qin period", historical tag and xref 秦 match JMdict 2249220 in 05.
  - The reading splits as 先 セン + 秦 シン, which matches 04 (秦 シン → 2249220 → words/先秦.md). 先 is also added as a reciprocal pair.
  - The 04 support rows for 秦 and 先 both carry the historical-term flag and no priority tags. That matches the 24 limit and is consistent with the history tags.
- **words/先秦.md: senses checked against the source (fresh fetch this turn, Kotobank 先秦-550267)**
  - Digital Daijisen gives a time division before the 221 BCE Qin unification, running from early Zhou through Spring and Autumn and Warring States. The article says the same.
  - Seisenban gives the feudal age before 始皇帝's 221 BCE unified empire, mainly Spring and Autumn and Warring States, with no settled upper limit. The article says the same.
  - Jitsū gives "before 始皇帝 of Qin". This is consistent.
  - The article's "Distinctive meaning" says the end is fixed at 221 BCE while the start differs. That is accurate.
- **words/先秦.md: history**
  - The king of 秦 became 始皇帝 at unification in 221 BCE. That is correct, and 24 records the support for it as declared headings, because the pinned JMdict has no 始皇帝 entry.
  - The order 先秦 → 秦 → 漢 is correct. Saying 西晋 came "much later" is correct, and its reading せいしん also contains しん.
  - "No country called 先秦" is correct.
- **words/先秦.md: examples, kana and translations**
  - Confucius and Mencius are correctly pre-Qin, so the 孔子・孟子 example is accurate.
  - The second example (pre-Qin to Han) is natural. Both kana lines and both translations are correct.
- **words/先秦.md: quiz exclusions**
  - 西晋, 皇帝, 丞相 and 時代 are sensible. 時代 is a semantic near-neighbour.
- **kanji/秦.md**
  - The シン row now teaches 先秦, and bare 秦 しん is marked as recognition only, not a practice word. That matches 04, where はた is source-only.
  - Common words lists the linked 先秦 first, then 秦 (しん) unlinked.
  - The Meaning line agrees with Digital Daijisen and Seisenban しん【秦】, which are declared in 04. The quiz still practises シン, which is consistent with curatedProjection.
- **kanji/先.md**
  - The セン row adds 先秦 せんしん and keeps all prior examples.
  - The Metadata line cites 2249220.
  - The diff in 03 and 17 is limited to these two hunks.
- **Removal of words/秦.md**
  - None of the shared files I read this turn links to words/秦.md. The 先秦 article's links to 秦 point to kanji/秦.md.
  - The はたしん mapping was removed from wordAdditionalReadings. 24 still lists only 心, 神 and 親 → しん.
  - The r1 conclusions that depended on words/秦.md (はたしん/すすむしん, 咸陽, 劉邦, three rulers and fifteen years) are moot, because that text no longer exists.
- **Ledger (17, 24)**
  - changedRetainedKanjiCards went from 1 to 2.
  - The 秦 reason, untaggedJustification, reciprocal pairs and wordQuizAudit (30) are updated, and three heading declarations were added.
  - The heading declarations total 22. My count of the 04 publisherHeadings entries is consistent with that.
  - 23 reports 7 paths and 18 cited sections, with none missing or unknown.
- **Unchanged since r1:** 貫.md, 天佑.md, 磯, 祐, 禄 and 貫禄. These I re-read in full this turn. I found no changes beyond what r1 covered, and the r1 conclusions still hold.

## O1–O5 reconciled, plus O6
- **O1 (貫禄, "pierce and stipend do not add up"): unresolved, still optional.** words/貫禄.md:27 is unchanged. Softening it to "do not obviously add up" would still be nicer, since Daijisen's third 禄 sense is illustrated by 貫禄 itself.
- **O2 (ありそ attribution): unresolved, optional.** 24 credits Kanjipedia and the Digital Daijisen 磯 kanji entry, while kanji/磯 credits Seisenban. This is cosmetic.
- **O3 (天佑's kanji list omits 祐; typing hint asks for 佑): unresolved, accepted.** 24 now explicitly documents it as intentional, and the 祐 link and the 天祐-2850533 citation are present.
- **O4 (しん ambiguity): resolved for this batch.** The bare 秦 しん word card is gone, and 24 records the r1 trial evidence and the change. The baseline 芯 behaviour is app-side and outside scope. 18 was not rerun, and 24 discloses that.
- **O5 (legacy lint): withdrawn.** It was never a finding.
- **O6 (new, very low, optional):** kanji/先.md is an N5 starter card, and its セン row now ends with an N1 historical term. Consider marking it as advanced, e.g. "(history)". This has no correctness impact.

## Read in this turn (one call each, serially)
- Kickoff correctness-delta-r2.txt and shared-read-list.json
- 00-readme.txt and 01-snapshot.json
- 02-articles-01.txt and 02-articles-02.txt, both in full
- 03-retained.diff
- 04-declarations.json in three ranges: 1-260, 261-520 and 521-786. The closing brace came back at 786.
- 05-selected-families.xml
- 23-citation-declarations.json and 24-ledger-limits.json
- 17-since-initial-review.diff in two ranges: 1-170 and 170-341

## Fetched fresh this turn
- Kotobank 先秦-550267: all three sections (Daijisen, Seisenban, Jitsū). Paraphrased above.

## Carried forward, not re-done this turn
These come from attempt 2 (r2) unless marked r1:
- The packet-wide grep for words/秦.md references (only 00 and 17 mention it).
- 15-links: 78 local links OK and external links returning 200.
- 10-gates: all 0 except legacy lint 1.
- 16-canonical-validator: 0 errors.
- 08-type-installed rows: 先進 absent from the deck, and しん, 秦, はたしん and 先進 marked Wrong for 先秦.
- The desktop-06.png render of 先秦, which looked clean.
- From r1: Kotobank 秦-81291, 磯-432684, 禄-663263 and 貫禄-471797, plus Kanjipedia 祐.

## Limits
- I did not re-open the gate outputs, 15, 16, 08, the renders or 06/family-packets in this turn; their results above are carried forward.
- 18 (preselection) was not rerun for r2, as disclosed in 24.
- I did not check Android app behaviour on a device.
- Other reviews and the writer's rationale were not opened.