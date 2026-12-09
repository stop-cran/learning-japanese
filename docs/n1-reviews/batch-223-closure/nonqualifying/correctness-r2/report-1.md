B223 delta re-review: correctness and scoped coverage. Candidate d2421c059cdd446b60b10824903adb032975384c (parent 005a0353…), packet b223-d2421c059cdd-blind. Model: Claude Opus 5.5 (claude-opus-5.5). Read-only; nothing was edited or posted.

PROCESS DISCLOSURE
One serial-read breach: in one response I issued two view calls together (23-citation-declarations.json and 24-ledger-limits.json). Every other call was a single call per response. No permission denials. Neither file carries a conclusion on its own: 23 is a 7-line match summary and 24 is the ledger-limits copy, which is also restated in the 17 diff, read serially. Count or discount this run as your rule requires.

RESULT
No actionable findings. All 10 paths and the progress ledger are CLEAN for correctness and CLEAN for scoped coverage.

VERDICTS
| Path | Correctness | Scoped coverage |
|---|---|---|
| kanji/磯.md | CLEAN | CLEAN (unchanged since r1; re-read in full) |
| kanji/祐.md | CLEAN | CLEAN (unchanged; re-read in full) |
| kanji/禄.md | CLEAN | CLEAN (unchanged; re-read in full) |
| kanji/秦.md | CLEAN | CLEAN |
| kanji/先.md (retained: changed passages) | CLEAN | CLEAN |
| kanji/貫.md (retained: changed passages) | CLEAN | CLEAN |
| words/磯.md | CLEAN | CLEAN (unchanged; re-read in full) |
| words/貫禄.md | CLEAN | CLEAN (unchanged; re-read in full) |
| words/先秦.md (new) | CLEAN | CLEAN |
| words/天佑.md (retained: changed passages) | CLEAN | CLEAN |
| docs/n1-sources/batch-223-progress.json (delta hunks in 17) | CLEAN | CLEAN |

CHECKS ON THE NEW AND CHANGED CONTENT

words/先秦.md
- Reading and kanji: せんしん = 先 セン + 秦 シン. This matches JMdict 2249220 in 05: one sense, "pre-Qin period (of China)", historical term, cross-reference to 秦, no priority tags.
- Meaning section, checked freshly against Kotobank 先秦-550267 (all three declared sections are present and match):
  - Digital Daijisen, せん‐しん【先秦】: a division of Chinese history, the time before Qin's unification in 221 BCE, from the start of Zhou to the Spring and Autumn and Warring States periods.
  - Seisenban, せん‐しん【先秦】: the period before 始皇帝 built the first unified empire in 221 BCE; it mainly means the Spring and Autumn and Warring States periods, and its upper limit is unsettled.
  - Jitsū, 【先秦】せんしん: before the First Emperor of Qin.
  - The article's paraphrases are accurate and short. Its "dictionaries differ on its start" line matches the difference between Daijisen (starts at early Zhou) and Seisenban (start unsettled).
- Historical claims: Qin unified China in 221 BCE, its king became 始皇帝 at unification, and Qin was followed by Han. These are correct and consistent with the Daijisen and Seisenban 秦 sections I checked in my previous turn (carried forward). 西晋 is much later, as stated.
- Examples:
  - 孔子 and 孟子 are pre-Qin thinkers, which is correct. 先秦から漢まで is natural. Kana and translations are correct.
  - Both examples use the target in its only sense and meet issue 60 point 4.
- Quiz exclusions [西晋, 皇帝, 丞相, 時代] are sensible; 時代 guards the "period" gloss.
- Homophones: 08-type-installed shows 先進 as absent from the deck and no other せんしん card, so the reading quiz has no collision.
- Render desktop-06.png was inspected: the layout is clean and the links render.

kanji/秦.md
- The シン row now links 先秦. Bare 秦 しん is explicitly recognition-only, which is consistent with the 04 readings entry (シン → 2249220 → words/先秦.md).
- Common words is reordered, and 秦 is listed without a link.
- "the state that unified China in 221 BCE" is correct.
- The はた row and the Notes are unchanged.

kanji/先.md
- The セン row gets the added link 先秦 せんしん, and the reading allocation is correct.
- The Metadata line adds JMdict 2249220. No other text changed (03 diff).

Removed words/秦.md
- The only remaining mentions are in 00-readme and the 17 diff.
- No article in 02/03 links it; 15-links checked 78 local links and all external URLs returned 200.
- The parent never had words/秦.md, so no retained file can link it.
- One conclusion from my previous turn relied on the removed card: the はたしん/すすむしん disambiguation. It is no longer taught, and 04 wordAdditionalReadings no longer carries 秦 → はたしん. The current text makes no dependent claim.

Ledger delta (17)
- The support row, readings row, required pairs (秦/先 → words/先秦.md), changedReusedPassages for 先.md, heading declarations (3 new 先秦 sections, matching the fresh fetch) and the word quiz audit (30 pairs) are consistent with the articles.
- The changed limits accurately describe r1 → r2.
- The heading-declaration count is 22. This is plausible: 19 + 3.

Gates and validator: 10-gates shows everything 0 except legacy lint 1, and 16-canonical-validator reports 0 errors.

RECONCILING O1–O5
- O1 (words/貫禄.md, How the kanji combine: "pierce and stipend do not add up"): unresolved, still optional. The text is unchanged. Daijisen's third 禄 sense (a person's weight or dignity) is illustrated by 貫禄 itself, so "the second kanji's sense of dignity contributes, but the whole is idiomatic" would be more precise. This is not an error, because the sentence names only the basic meanings.
- O2 (ありそ attribution): unresolved, still optional. kanji/磯.md credits Seisenban, while 24 credits Kanjipedia and the Daijisen kanji item. All three attest ありそ, per my earlier fresh checks, carried forward. Aligning the ledger wording would remove the apparent inconsistency.
- O3 (words/天佑.md kanji list [天, 佑] omits 祐; the typing hint asks for 佑): unresolved, but accepted as documented in the 24 limits.
  - The changed passage now links 祐 in the Meaning section and adds the Seisenban/Jitsū 天祐 citation.
  - The 04 heading てん‐ゆう【天祐・天佑】 supports it.
  - Still optional.
- O4 (しん option ambiguity with 心/神/親): resolved for this batch.
  - The bare 秦 しん word card is gone. 先秦's せんしん has no homophone card (08), and 先秦 typing trials reject しん/秦/はたしん/先進 as wrong spellings.
  - The 芯 baseline behaviour is app-side, recorded in 24, and not a content finding.
  - One limit remains: 18 (preselection) was not rerun; the candidate trials do cover 先秦.
- O5 (legacy lint): withdrawn as a finding, unchanged. Lint 1 is legacy and the canonical validator reports 0 errors.

OPTIONAL
- O6 (new, very low): kanji/先.md is an N5 starter card. Its セン row now ends with an N1-level history term. Consider placing 先秦 after a separator or marking it as an advanced example; the row as written is correct.

WHAT I READ, IN THIS TURN, IN FULL
- shared-read-list.json and 00-readme.txt.
- 01-snapshot.json.
- 02-articles-01.txt and 02-articles-02.txt.
- 03-retained.diff.
- 04-declarations.json, in ranges 1-260, 261-520 and 521-786; the closing brace was reached at 786.
- 05-selected-families.xml.
- 23-citation-declarations.json and 24-ledger-limits.json (the paired call noted above).
- 17-since-initial-review.diff, in ranges 1-170 and 170-341.
- Also: 15-links.json, 10-gates.json, 16-canonical-validator.txt, the 先秦 rows of 08-type-installed.tsv, a grep for words/秦.md references, 11-render-index lines 40-55, and render desktop-06.png.

FRESH SOURCE CHECK THIS TURN
- Kotobank 先秦-550267: the Digital Daijisen, Seisenban and Jitsū sections.

CARRIED FORWARD FROM MY PREVIOUS (ACCEPTED) TURN, NOT RE-FETCHED
- Kotobank 秦-81291 (Daijisen しん, the kanji item, はたしん; Seisenban しん).
- Kotobank 磯-432684, 禄-663263 and 貫禄-471797.
- Kanjipedia 祐 (Shin Jigen analysis).
- The earlier verdicts on the unchanged articles. Their text in 02 is identical to r1 apart from the 秦 edits shown in 17.

ACCEPTED AS RECORDED, NOT INDEPENDENTLY RE-RUN
- Gates, typing and selector trials, the 20 installed trials, package/ZIP checks and other renders.
- 18 (preselection), which was not rerun for 先秦.

LIMITS
- No device or handset acceptance.
- The family-packets, 06 and gate-word_quiz files were not re-read in this delta.
- The Kotobank fetch was a text-stripped capture, so its raw bytes cannot be compared with the declared sha256 values.