B216 blind correctness + scoped-coverage review — candidate a6993a36d6298ad71786036d7e7d71f902670bf9 (parent 795ec64…). Read-only; nothing edited or published. No access denials.

PER-PATH VERDICTS (correctness / scoped coverage)
New (full scope, all read in full):
- kanji/欣.md — CLEAN / CLEAN (only prose inherits the 欣求 narrowing; see F1, optional)
- kanji/欽.md — CLEAN / CLEAN (one verification limit: L1)
- kanji/毅.md — CLEAN / CLEAN
- kanji/毬.md — CLEAN / CLEAN
- kanji/汐.md — CLEAN / CLEAN
- words/欣求.md — NEEDS FIX (Low) / CLEAN
- words/欣然.md — CLEAN / CLEAN (optional O2)
- words/欽定.md — CLEAN / CLEAN (optional O1)
- words/毅然.md — CLEAN / CLEAN
- words/毬果.md — CLEAN / CLEAN
- words/潮汐表.md — CLEAN / CLEAN
Retained (I checked the edited passages and their direct interactions via the diff):
- kanji/定.md (テイ/欽定) — CLEAN / CLEAN
- kanji/果.md (カ/毬果) — CLEAN / CLEAN
- kanji/求.md (グ row/欣求) — CLEAN / CLEAN (the row gloss inherits F1, optional)
- kanji/潮.md (チョウ/潮汐表) — CLEAN / CLEAN
- kanji/然.md (ゼン/欣然・毅然) — CLEAN / CLEAN
- kanji/表.md (ヒョウ/潮汐表) — CLEAN / CLEAN
- words/潮.md (typing_hint "朝 on the right; two kana."; 汐 named as another しお spelling) — CLEAN / CLEAN

FINDINGS
F1 [Low, confidence high] words/欣求.md title + examples.
- Problem: the title "yearning for rebirth in the Pure Land" narrows the word to the 欣求浄土 collocation. Digital Daijisen and 日国 define ごんぐ broadly: joyfully or earnestly seeking the Buddhist way, or seeking from the heart. JMdict 欣求 gives "earnest aspiration (to go to paradise)", with paradise in parentheses as the typical object. Both examples (浄土を欣求する心 / 極楽往生を欣求する人) have Pure Land objects, so the two examples do not show two different uses.
- Consequence: learners get a gloss that is too narrow, and the article does not clearly meet the agreement point 4 requirement for two meaningful examples.
- Remedy: retitle to something like "earnest, joyful aspiration (esp. for rebirth in the Pure Land)", in line with the 欣.md table, and make one example broader, e.g. 仏道を欣求する. Optionally soften the 欣.md prose ("the joy with which someone seeks rebirth in the Pure Land") and the 求.md グ-row gloss in the same way.
- Evidence: JMdict 欣求; kotobank 欣求 (Daijisen/日国).

OPTIONAL
- O1 words/欽定.md:
  - For compiling 四庫全書, 編纂した is more idiomatic than 編集した.
  - 「一八八一年の案」 is vague; naming 岩倉具視の意見書 (Meiji 14) would be clearer. The NDL description page confirms the 欽定憲法 proposal.
  - The work's own title is 『欽定四庫全書』, though the current wording is acceptable.
- O2 words/欣然.md:
  - Both examples use the same 欣然と + verb pattern. A 欣然たる example or a 応じた/引き受けた example would add variety. 迎えた is acceptable.
  - "Read the と together with the description" is a little unclear.
- O3 kanji/汐.md: うしお is described only as poetic, but JMdict 2866951 also has the culinary abbreviation senses. This is minor.

VERIFIED (selected)
- 欣:
  - 欣ぶ is search-only in JMdict よろこぶ, and 喜び has no 欣 spelling; both claims in the article are correct.
  - Kanjipedia (Shin Jigen) gives 欠 plus the phonetic 斤.
  - 欣然 is a taru-adjective/to-adverb, also written 忻然.
- 毅:
  - 毅い is search-only in 強い, under the "strong-willed" sense.
  - 剛毅/豪毅 is formal/literary.
  - Shin Jigen gives a phonetic analysis, while 字通 gives 会意; the article's account of differing analyses is accurate.
  - 毅然 is a taru-adjective/to-adverb.
- 毬:
  - いが, かさ and 毬栗 are usually written in kana.
  - 手毬 is also written 手鞠/手まり, and まり is written 鞠/毬/球, with 球 irregular.
  - 毬果 is an alternative spelling of 球果.
  - Shin Jigen gives 毛 plus the phonetic 求, and the kotobank heading is a Daijisen 漢字項目 plus 字通.
- 汐:
  - Kanjipedia/Shin Jigen gives 形声, with 水 plus the phonetic 夕 (セキ), and the readings しお・うしお.
  - Daijisen has a 漢字項目 せき【汐】 and 字通 gives 声符夕, so the source labels are correct.
- 欽:
  - Daijisen 漢字項目 gives つつしむ, with 欽定・欽慕 as examples.
  - 字通 gives 形声 with 声符金 and the extra reading ギン, which supports the 18-control skip of the 銀 pairing.
  - 欽定 means "by imperial authority", 欽定憲法 is correct, and 欽慕 is correct.
- 潮汐表: the Daijisen and 日国 headings match, and the examples are natural.
- The "Shin Jigen, as cited by Kanjipedia" label follows an existing repository convention: 25 kanji files use it at the base commit.
- The 18 quiz controls are sound:
  - 毬 kun projections were rejected because of the 球/傘 alternative-reading wrong options.
  - The 毬 on question is generated and safe.
  - 欽/銀 is correctly unavailable.
- The distractor convention matches the inherited 潮/朝 precedent.

LIMITS
- L1: Kanjipedia 欽 (0001623300) returned HTTP 500 twice; this was a server error, not an access denial. The Shin Jigen analysis (欠 plus the phonetic 金) and its 欽む heading are therefore unconfirmed from Kanjipedia directly, but 字通 and Daijisen agree on 形声, 声符金 and つつしむ.
- I did not view the render folder. I accepted the gates, tests and render evidence as recorded; those files were not in my read list.
- All six new words are untagged in JMdict. Whether each has a reviewed per-row justification is outside my facet.