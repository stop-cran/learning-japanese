Snapshot: 48fe19a6a4036a0a7004b32925c8070e9ae2eec9
Tree: e640978bf6028db44cd2a8a622742298b2c26800
Base: bd649f2008fc9d48be8883d065ffb434cf2656df
Review: B240 R1 comprehensibility and scoped-coverage review (read-only)
Reviewer model: Gemini 4 Neon (gemini-4-neon)

## Per-path verdicts

| Path | Scope | Comprehensibility | Scoped coverage |
| --- | --- | --- | --- |
| `kanji/勺.md` | New | CLEAN | CLEAN |
| `kanji/只.md` | New | NEEDS FIX | CLEAN |
| `words/只今.md` | New | NEEDS FIX | CLEAN |
| `words/一勺.md` | New | NEEDS FIX | CLEAN |
| `kanji/一.md` | Retained | CLEAN | CLEAN |
| `kanji/今.md` | Retained | CLEAN | CLEAN |
| `words/さっき.md` | Retained | CLEAN | CLEAN |
| `words/すぐに.md` | Retained | CLEAN | CLEAN |
| `words/ただ.md` | Retained | CLEAN | CLEAN |
| `words/まもなく.md` | Retained | CLEAN | CLEAN |
| `words/今.md` | Retained | CLEAN | CLEAN |
| `words/先程.md` | Retained | CLEAN | CLEAN |
| `words/早速.md` | Retained | CLEAN | CLEAN |
| `words/現在.md` | Retained | CLEAN | CLEAN |
| `words/直.md` | Retained | CLEAN | CLEAN |

## Actionable findings

### 1. `kanji/只.md` — `只管` lacks reading/gloss on first mention and is listed under the `シ` row with only the jukujikun reading `ひたすら`
- **Passages:**
  - Meaning and origin: `Kanjipedia gives two senses: "only; just", a particle that limits something, as in [只今](../words/只今.md) (ただいま) and 只管, and "free of charge".`
  - Readings (`シ` row): `source-only: KANJIDIC2, Kanjipedia and Digital Daijisen give シ, but its checked words have no word card here: 只管打坐 しかんたざ, "single-minded sitting meditation," a Sōtō Zen term, and 只管, a rare spelling of the adverb ひたすら, "single-mindedly."`
- **Learning impact:** On first mention in Meaning and origin, an English-speaking learner on a phone has no reading or gloss for `只管`. Then in the `シ` (on-reading) row, `只管` is presented as one of `シ`'s checked words while giving only `ひたすら` — which contains no `し` sound at all — making the reading table appear self-contradictory.
- **Evidence:** `02-articles-01.txt` (`kanji/只.md`); `05-relevant-families-01.xml` (JMdict entry `1010530` lists only `<reb>ひたすら</reb>`, not `しかん`, whereas `2135780` `只管打坐` is `しかんたざ` and `1880250` `只今` is archaic `しこん`); `06-publisher-evidence.json` (Kanjipedia `只` gives 只今 and 只管 as examples). [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
- **Remedy:** Give a reading and brief gloss for `只管` at first mention in Meaning and origin (or omit it there). In the `シ` row, either keep only genuine `し`-read examples (`只管打坐 しかんたざ`, and optionally archaic `只今 しこん`) or explicitly clarify that JMdict reads `只管` as `ひたすら` (a special reading rather than `し`).
- **Severity:** Moderate
- **Confidence:** High

### 2. `words/一勺.md` — Unfamiliar historical titles `空華集` and `雁` lack readings, and `一杓`'s reading is ambiguous
- **Passage:**
  - Distinctive meaning: `The *Seisenban Nihon Kokugo Daijiten* also gives 一勺 an older sense, one scoop of a ladle, which can also be read いっせき. Its examples are from 空華集, dated 1359–68, and from Mori Ōgai's novel 雁 (1911–13), where the word is written 一杓.`
- **Learning impact:** An English-speaking N1 learner on a phone cannot read the classical collection title `空華集` or the non-Jōyō novel title `雁`. Because the preceding sentence introduces `いっせき`, it is also ambiguous whether `一杓` in Mori Ōgai's novel is read `いっしゃく` or `いっせき`.
- **Evidence:** `02-articles-02.txt` (`words/一勺.md`); `06-publisher-evidence.json` (Seisenban `一勺` heading `いっ‐しゃく【一勺・一杓】` and quote `頭に一杓(イッシャク)の冷水を浴せたのである`).
- **Remedy:** Add readings for `空華集` (くうげしゅう) and `雁` (がん, *The Wild Geese*), and state that Mori Ōgai's `一杓` is read `いっしゃく`.
- **Severity:** Moderate
- **Confidence:** High

### 3. `words/一勺.md` — Overgeneralized `いち` → `いっ` shortening rule fails on the card's own example `一合 (いちごう)`
- **Passage:**
  - How the kanji combine: `Both are on readings; as in 一斗 (いっと), いち shortens to いっ, with a small っ, before the next sound.`
- **Learning impact:** "Before the next sound" has no phonetic condition. A learner who tries to transfer the rule to an unsolved compound — including `一合` (`いちごう`) from this card's own first example sentence, or `一円` (`いちえん`) — produces a wrong reading (`いっごう`, `いっえん`).
- **Evidence:** `02-articles-02.txt` (`words/一勺.md` Meaning example 1: `一合` = `いちごう`; contrast `kanji/一.md` Notes: `Before k, s, t, p sounds, イチ often contracts to イッ with a doubled consonant`).
- **Remedy:** Specify the sound condition, e.g.: `before k, s, t, p sounds (such as しゃく here and と in 一斗, いっと), unlike 一合 (いちごう).`
- **Severity:** Minor
- **Confidence:** High

### 4. `words/只今.md` — Dense 21-line typing-alternatives paragraph on mobile and missing inline readings (including `直ちに` right after `直 (じき)`)
- **Passage:**
  - Synonyms and antonyms, paragraph 3: `The Type prompts of eight other cards also accept 只今, because each prompt also fits one of its senses in JMdict or Digital Daijisen: [今](今.md) ("now") and [現在](現在.md) ("the present; currently"); [さっき](さっき.md) ("a moment ago") and [先程](先程.md) ("a short while ago"); [すぐに](すぐに.md) ("immediately; right away") and [早速](早速.md) ("at once; without delay"); and [まもなく](まもなく.md) ("soon; shortly") and [直](直.md) (じき, "soon; before long"). The reverse does not apply: this card's clue also names the greeting "I'm home!", which none of them means. This does not make the words interchangeable. [直ちに](直ちに.md), [もうすぐ](もうすぐ.md) and [今に](今に.md) do not accept it, because each prompt also names something 只今 does not mean: 直ちに's "reasoning" tag points to its sense of a direct consequence, もうすぐ's title says "almost" and 今に's says "even now".`
- **Learning impact:** On a 390px phone screen (`mobile-11.png`), this renders as a 21-line unbroken block packing 11 linked words, 8 prompt titles, directionality, non-interchangeability, and 3 exclusion reasons together, making it hard to scan. In addition, five kanji words (`現在`, `先程`, `早速`, `直ちに`, `今に`) lack inline readings while `直 (じき)` has one; placing unglossed `直ちに` two sentences after `直 (じき)` invites a learner to misread `直ちに` as `じきに` rather than `ただちに`.
- **Evidence:** `02-articles-02.txt` (`words/只今.md`), `mobile-11.png`.
- **Remedy:** Break the block into a short intro + four compact bullets grouped by time sense (with inline readings for `現在` げんざい, `先程` さきほど, `早速` さっそく), followed by a separate short paragraph for the one-way rule, non-interchangeability, and the three non-accepting cards with inline readings (`直ちに` ただちに, `今に` いまに).
- **Severity:** Moderate
- **Confidence:** High

## Checks verified clean (summary)
- **Recognition-only & source-only explanations (`kanji/勺.md`, `kanji/只.md`):** Both cards clearly explain what "recognition example" and "source-only" mean, why neither card has a reading question, the exact collisions avoided (`勺` vs. `せき`/`席`; `只` vs. `但` and `徒`, plus `シ` lacking a word card), and that both kanji remain in the meaning quiz with readings retained in card data.
- **Senses, etymologies, mnemonics, and transfer checks:**
  - `kanji/勺.md`: ladle, volume (1/10 合 ≈ 18 ml, Edo-period standardization), area (1/100 坪 ≈ 0.033 m²), tiny amount, mountaineering (1/10 合 = 1/100 climb), 2010 Jōyō→Jinmeiyō note, pictograph of ladle / original form of `杓 (しゃく)`, right-hand shape transfer (`的`, `約`, `酌`, `釣`, plus unsolved transfer to `杓`/`灼` without overclaiming a phonetic rule), `句` contrast, and all 5 meaning exclusions (`斗`, `升`, `酌`, `尺`, `坪`) are clear and accurate.
  - `kanji/只.md`: `ただ` ("only; just" and "free of charge"), Shinjigen and 字通 accounts, `ろは` (katakana ロ over ハ) slang shape mnemonic clearly labeled as modern wordplay rather than etymology (transfers cleanly to distinguish `只` from `兄` with 儿 and `貝` with 目+ハ), Digital Daijisen's `只者` sentence with full reading and accurate translation, look-alikes (`兄`, `員`, `貝`), and all 4 meaning exclusions (`唯`, `単`, `独`, `専`) are clear and accurate.
  - `words/只今.md`: all four Digital Daijisen sentences have full readings and accurate translations, clearly distinguish kana pronunciation aid from the taught kanji spelling while noting JMdict's kana-usual label, explain how sentence context separates the three time senses and who says the greeting, and accurately note `ただ今`, rare `唯今`, and archaic `しこん`.
  - `words/一勺.md`: unit arithmetic (10 勺 = 1 合, 100 勺 = 1 升, 10 升 = 1 斗 ≈ 18 L; 1 勺 = 1/100 坪) and both example sentences are accurate and clear.
- **Retained cards (`kanji/一.md`, `kanji/今.md`, `words/ただ.md`, and the 8 typing-alternative cards):**
  - `kanji/一.md` and `kanji/今.md` reciprocal links/readings and `words/ただ.md` link to `../kanji/只.md` are accurate and clean.
  - All 8 retained Type-alternative paragraphs (`今`, `現在`, `さっき`, `先程`, `すぐに`, `早速`, `まもなく`, `直`) clearly state what is accepted (`只今 (ただいま)`), in which direction (one-way; `只今` does not accept them because of "I'm home!"), why this does not make the words interchangeable, and provide full readings for any Japanese examples; all match `-type-r1\installed-stdout.tsv` and `without-target-declarations-stdout.tsv`.

## Optional suggestions (non-blocking)
- `kanji/勺.md`: Briefly note that one `合 (ごう)` is about 180 ml on first mention (or link `合` if a card exists) so the 1/10 → 18 ml arithmetic is immediately self-contained.
- `words/只今.md`: In the exclusion note for `直ちに`, phrasing `"直ちに's prompt includes a 'reasoning' tag"` may be slightly clearer to learners unfamiliar with where tags appear on Type prompts.

## Read and visual coverage
- **Read in order (single `view` per response):**
  - `-blind\shared-read-list.json`
  - `01-snapshot.json`, `02-articles-01.txt`, `02-articles-02.txt`, `02-articles-03.txt`, `02-articles-04.txt`, `02-articles-05.txt`, `03-retained.diff`, `04-declarations.json`, `05-relevant-families-01.xml`, `05-relevant-families-02.xml`, `06-publisher-evidence.json` (lines 1–400, 401–800, 801–1250)
  - `-type-r1\installed-stdout.tsv`, `-type-r1\without-target-declarations-stdout.tsv`
  - `-render\results.json`
- **Visual captures directly seen:**
  - Kanji mobile table right-edge captures: `mobile-01-table-00.png` (`kanji/今.md`), `mobile-02-table-00.png` (`kanji/勺.md`), `mobile-03-table-00.png` (`kanji/只.md`)
  - Mobile full-page captures: `mobile-02.png` (`kanji/勺.md`), `mobile-03.png` (`kanji/只.md`), `mobile-08.png` (`words/一勺.md`), `mobile-09.png` (`words/今.md`), `mobile-11.png` (`words/只今.md`)
- **Visual captures attempted but not rendered due to runtime 10-image context cap:** `mobile-contact-1.png`, `mobile-contact-2.png`, `desktop-contact-1.png`, `desktop-contact-2.png`, `mobile-00-table-00.png`.

## Limits
- Local Playwright headless Microsoft Edge browser captures, not native Android app rendering.
- Desktop individual pages (`desktop-00.png`–`desktop-14.png`) and the other retained mobile pages (`mobile-00`, `01`, `04`–`07`, `10`, `12`–`14`) were verified via `-render\results.json` metadata rather than individually viewed.
- Dictionary claims were verified against the frozen review packet (`05-relevant-families-*.xml`, `06-publisher-evidence.json`, `04-declarations.json`), without live web fetches.