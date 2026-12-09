B223 blind correctness and scoped-coverage review of candidate 2c20fad360f10ba4b87be1e8dcaca818313f0055 (parent 005a03536c425a2603edc32d7209a152f1af3c51). Read-only. Packet inventory sha c499dfc6…fa271a8.

OVERALL: Correctness has no blocking findings. Scoped coverage is CLEAN for 8 paths and UNVERIFIED for one narrow item on kanji/祐.md. One low-severity process item: gate-lint exits 1.

VERDICT TABLE (correctness / scoped coverage)
| Path | Correctness | Scoped coverage |
|---|---|---|
| kanji/磯.md | CLEAN | CLEAN |
| kanji/祐.md | CLEAN (Shin Jigen claim that 右 gives both sound and meaning is UNVERIFIED) | CLEAN (ユウ is practiced only through the 天祐 spelling of words/天佑.md; acknowledged and gated) |
| kanji/禄.md | CLEAN | CLEAN |
| kanji/秦.md | CLEAN | CLEAN |
| words/磯.md | CLEAN | CLEAN |
| words/貫禄.md | CLEAN | CLEAN |
| words/秦.md | CLEAN | CLEAN |
| kanji/貫.md (retained) | CLEAN | CLEAN |
| words/天佑.md (retained) | CLEAN | CLEAN |

FINDINGS
F1 (Low, process; confidence high)
- Where: gate-lint.txt. 10-gates.json records lint=1.
- Evidence: 8 errors.
  - Each of 磯, 祐 and 禄 has two errors: an "unknown key phonetic" error and a "tags expected prefix structure-unclassified" error.
  - 秦 and the retained kanji/貫.md each have a tags-prefix error.
  - 16-canonical-validator reports 0 errors.
  - The retained, already-published 貫 fails the same way, which suggests this lint script has a stale schema rather than a content defect.
- Consequence: a nonzero gate sits in the packet. If it is not a documented baseline, a reader cannot tell it from a real regression.
- Remedy: record in the ledger that the lint script predates the phonetic key and the structure tags, citing the baseline 貫 failure. Otherwise, run lint at the parent to show an identical baseline.
- Not fresh: I did not run lint at the parent myself.

No other actionable findings.

OPTIONAL (non-blocking)
O1 words/貫禄.md: the line saying the parts "pierce" and "stipend" do not add up is in mild tension with the Daijisen 禄 kanji sense of innate dignity (which itself cites 貫禄). That sense is quoted on kanji/禄. Consider softening it to say the compound's meaning is not obvious from the parts.
O2 words/天佑.md:
- Its kanji list stays [天, 佑] and its typing hint still asks for 佑.
- 04 requires the 祐↔天佑 reciprocal pair, and 19 records it.
- gate-lint warns that the 天佑 example on 祐 does not declare 祐.
- This is acceptable as documented. Adding 祐 to the kanji list would make the reverse link machine-visible, but would change the typing contract, so it remains the owner's call.
O3 gate-quiz_safety: 18 warnings say exclusions on 祐 (佑, 助, 扶 and others) are "not mentioned in Notes". This is cosmetic only.
O4 words/秦.md: the しん option ambiguity is recorded in 20-sparse-binding limits. Word options are deduplicated by reading and ignore quiz_exclusions, so 心, 神 and 親 can share しん. This is an app-side issue that baseline 芯 shares, so no content fix is possible.

FRESH CHECKS (performed this session)
- Kotobank 磯:
  - Daijisen and Seisenban いそ: a stony or rocky shore, with 磯遊び and 磯釣り. This supports the words/磯 gloss and register.
  - Seisenban そ【磯】 lists 荒磯 read ありそ, and the Daijisen kanji item gives it as a difficult reading. This supports the kanji/磯 ありそ note.
  - Kanji item: on キ, kun いそ.
- Kotobank 秦:
  - Daijisen しん supports all of the following, which match words/秦: unification by 政 (始皇帝) in 221 BCE, capital 咸陽, fall to 劉邦 in 207 BCE after three rulers and about 15 years, and the 前秦, 後秦 and 西秦 states.
  - Seisenban しん gives the dates of those three states and the "China" usage.
  - Daijisen はた: an immigrant clan heading the 秦部 cloth-workers, which matches kanji/秦.
  - Daijisen and Seisenban はたしん: used to distinguish 秦 from 晋. This matches words/秦.
- Kotobank 貫禄: Daijisen gives dignity felt from physique and bearing, a teasing use about weight, and 貫禄がつく/ある. This matches words/貫禄 and its euphemism note.
- Kotobank 禄: the Daijisen kanji item has three senses (divine fortune, stipend, innate dignity), plus 余禄, 福禄 and 俸禄. This supports the kanji/禄 "adds a third" claim. Jitsū classifies 禄 as 形声.
- JMdict (05 and family packets):
  - 貫禄 1215110: 貫録 is search-only; sense 2 is euphemistic corpulence.
  - 天佑 1598520 includes 天祐.
  - 磯 1955820 is news1/nf16; 礒 is search-only.
  - 秦 2100140 has しん and はたしん, historical, 221–207 BCE.
  - 扶持 1496970 is a rice stipend to samurai. This matches kanji/禄 line 147.
- Quiz evidence:
  - gate-word_quiz meaning tiers are on topic (geography/people/history) and the exclusions are sensible. 皇帝 is excluded for 秦, and 地位 and 威張る for 貫禄.
  - Reading look-alikes: いぞ and いそう; がんろく, かんろうく and かんろぐ; じん.
  - kanji-reading-01, 20-current-kanji and 09-reverse-kanji show 祐 ゆう is drawable in every pool with 0 failures. The new holders 祐 and 秦 create no new drawability (newlyDrawable false throughout). newNonNameReadingCollisions is empty.

ACCEPTED AS RECORDED (not independently re-derived)
- Kanjipedia pages: none fetched. This includes the Shin Jigen 祐 sound-and-meaning claim and the Kanjipedia 磯 ありそ citation in 24.
- 15-links: 71 local links and external URLs returning 200. I spot-read the list but did not open each target.
- 23 citation declarations: 16 sections, none missing. I checked only the publisher headings listed above.
- Renders (b223-2c20fad360f1-render): not opened.
- 18-preselection controls and the bodies of the 09 meaning-fallback trials: bounded reads only.
- No handset or native-app run.
- The 磯遊び shellfish/crab paraphrase was not freshly verified.

WHAT I READ
- In full: shared-read-list.json, 00-readme, 01-snapshot, 02-articles-01 and 02 (all 9 articles), 03-retained.diff, 05-selected-families.xml, 23, 24, 15-links, 10-gates, gate-lint, 16-canonical-validator.
- 04-declarations.json in ranges 1-200, 201-400, 401-600 and 601-725, all fully returned.
- gate-word_quiz lines 1-181.
- 09-reverse-kanji lines 1-140 and 830-950.
- Grep extracts for 祐 from kanji-reading-01, 20-current-kanji, 20-sparse-binding, gate-reading_exposure, gate-reading_options and gate-quiz_safety.
- Grep for 扶持 and samurai across the packet.
- Kotobank pages 磯-432684, 秦-81291 (PowerShell text extraction, because web_fetch dropped the dictionary sections), 貫禄-471797 and 禄-663263.
- Not opened: 06, family-packets beyond the grep hits, 07, 08, 11, 13, 14, 19 body, 21, 22, the other gates, and the render directory.