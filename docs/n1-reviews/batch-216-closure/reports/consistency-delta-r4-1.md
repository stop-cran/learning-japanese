B216 R4 blind consistency/quiz-safety and scoped-coverage confirmation — immutable `662575376b650df1c9635dc4b012f9eaf12918ab`, single parent `795ec6458867d66bee851f262d380f2b4cdd8dd3`. Both R2 findings close; no new in-scope NEEDS FIX. The first 11 rows are full scope; the last seven cover only B216 edits and direct interactions.

| path | consistency and quiz safety | scoped coverage |
|---|---|---|
| `kanji/欣.md` | CLEAN | CLEAN |
| `kanji/欽.md` | CLEAN | CLEAN |
| `kanji/毅.md` | CLEAN | CLEAN |
| `kanji/毬.md` | CLEAN | CLEAN |
| `kanji/汐.md` | CLEAN | CLEAN |
| `words/欣然.md` | CLEAN | CLEAN |
| `words/欣求.md` | CLEAN | CLEAN |
| `words/欽定.md` | CLEAN | CLEAN |
| `words/毅然.md` | CLEAN | CLEAN |
| `words/毬果.md` | CLEAN | CLEAN |
| `words/潮汐表.md` | CLEAN | CLEAN |
| `kanji/定.md` | CLEAN | CLEAN |
| `kanji/果.md` | CLEAN | CLEAN |
| `kanji/求.md` | CLEAN | CLEAN |
| `kanji/潮.md` | CLEAN | CLEAN |
| `kanji/然.md` | CLEAN | CLEAN |
| `kanji/表.md` | CLEAN | CLEAN |
| `words/潮.md` | CLEAN | CLEAN |

**Resolved — `words/欽定.md` (R2 medium; Type).** The cue “First kanji has 金 left of 欠.” narrows the written form before entry in the pinned Android screen path. An uncued “establishment by royal decree” could reasonably elicit 勅定: the headed [Digital Daijisen 勅定／勅諚](https://kotobank.jp/word/勅定-569290) includes what the sovereign personally established, beyond the “imperial decree” gloss of JMdict 1430560. The article now acknowledges that overlap and distinguishes the reading and first kanji; 勅令 remains a separate negative. Raw 23 earlier and cue-only projection, and 08 installed and declaration-stripped controls, all give 欽定 `Exact`, きんてい `KanaOnly`, and 勅定, 勅諚, ちょくじょう and 勅令 `Wrong`; only the projection and installed have the cue. That is an appropriate change to the prompt, not a grading change or a claim that the other word is invalid. The 1881 Iwakura proposal and the Qing imperial compilation remain distinct examples; 編纂した matches the latter use.

**Resolved — `words/欣求.md` (R2 low; coverage).** The new title “earnest Buddhist aspiration,” 悟りを欣求し (the monk seeks enlightenment and continues training) and retained 極楽往生を欣求する (the song conveys someone’s wish for Pure Land rebirth) teach different objects and grammatical contexts. The headed [Daijisen/Nikkoku 欣求](https://kotobank.jp/word/欣求-505899), Nikkoku’s Dōgen citation in 出家功徳 and the Jōdo dictionary’s Pure Land expression support the distinction; JMdict 1950980 supports the transitive する construction and 1878190 the narrower compound. `kanji/欣.md` and `kanji/求.md` now teach the same broader scope while preserving ごん／ぐ. `kanji/汐.md` limits ‘poetic’ to the sea senses of source-only うしお, not the culinary abbreviations in 2866951; selected しお still goes to primary 潮 (1428620). The `words/欣然.md` copy change leaves both literary adverbial uses and the Type cue intact.

**Meaning controls.** In raw 22 TSVs, for each of 祈る, 願う, 願い, 希望, 望む, 望み and 憧れる, the earlier-local and new-title/no-new-guards arms expose the peer in all 64 seeds in each of four cells (both targets × both directions). The intermediate proposed guards suppress the first six at 0/64; 憧れる still appears at 64/64. Installed R4 suppresses all seven at 0/64 per cell. Existing 求める stays at zero; unguarded 開眼 remains at 64/64 in every cell. Its shown title “awakening; Buddhist consecration” and JMdict 1202590 senses 1 and 4 distinguish attainment/rite from aspiration; its continued appearance is not a missed synonym. I read the ten complete repair families: the seven guards cover specific nearby wish/hope/longing senses, not interchangeable translations in every context (e.g. 憧れる is intransitive, 欣求する transitive). 求める overlaps the original source roster, so this supplement is not ten additional roster entries. These are calibrated four-card option exposures, not proof every exposed option is ambiguous or that those pools occur on a device.

**Correction to R2 report.** Exact 欽＋銀 (`On きん`, pool 2) is 128/128 unavailable, zero wrong alternatives, in both 18 selected preselection and 20 installed sparse evidence. I previously conflated it with the separate padded `Starter+target+銀` arm (64 trials); zero wrong alternatives in the two-card arm does not mean a safe question was generated. Exact 汐＋背 and 汐＋関 instead generate all 128 with no flagged alternatives. Installed 毬 Kun is empty/unavailable, not a safe generated question; rejected まり／いが against 傘 or 球 surface valid かさ／たま as wrong 128/128, and rejected まり appears in the reverse 球 control. Those are not installed On きゅう results. The earlier rejected 剛毅 projection similarly remains distinct from installed 毅然 and the bounded current 強気 arms.

**Evidence and limits.** Fresh R4 read: all 13 common files, cumulative R2→R4 diff and immediate-prior diff, exact 08/22/23 controls, ten-family XML and 20 current sparse rows. Read-only Git confirmed sole parent, tree, 31 paths, 18 article SHA-256s, manifest SHA-256 and version `ed0a10e2640805c5`, and exactly six article changes plus manifest/progress since R2. Signature header is present; I did not authenticate the signer. All six reviewed Type/meaning TSV hashes and the repair-family XML hash match the bindings. R2 was the full original common/deep read, including all 87 pinned source families, source restrictions, 15 reciprocal prose pairs and broader bounded meaning/reading/Type trials; unchanged extra slices were not all reread in R4. Source roster files are unchanged from R2; progress still says `runtimePublished:false`, so the previously checked 1,102 delivered/126 remaining are public baseline, and 121 remaining is conditional on publishing the five draft kanji. JVM/packaging/gates are recorded evidence, not reruns. Auxiliary lint remains nonzero (19 errors/28 warnings); observed parser/tag vocabulary mismatch and pre-existing retained reading-row omissions are not regressions in this scope. Request-only captures are not phone evidence. No assertion about arbitrary pools, native scheduling, IME, device rendering, or publication acceptance.

**Optional follow-up (not a blocker):** Preserve ‘unavailable’ distinctly in future sparse reports; if device acceptance is required, capture one actual pre-entry 欽定 Type cue and submission rather than relying on request-only previews. Read-only review; nothing published.