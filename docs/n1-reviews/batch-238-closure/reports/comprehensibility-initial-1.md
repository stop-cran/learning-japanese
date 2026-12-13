Snapshot: d1a4767a8cb91308aa8c3de32746fa8db4d2a09b
Reviewer: Comprehensibility and scoped-coverage review (B238 R2)
Model: Gemini 4 Neon (gemini-4-neon)
Tree: 023f51366dc661db639fbbf793edb11a3e4b0118 (base: 314cc2cd46f49b45232bf99576754ff68a822d41)

## Verdicts

| Path | Scope | Comprehensibility | Scoped coverage |
| --- | --- | --- | --- |
| `kanji/黎.md` | Full new article | CLEAN | CLEAN |
| `kanji/黛.md` | Full new article | CLEAN | CLEAN |
| `words/黎明.md` | Full new article | CLEAN | CLEAN |
| `words/翠黛.md` | Full new article | CLEAN | CLEAN |
| `kanji/明.md` | Retained (changed passages & direct interactions) | CLEAN | CLEAN |
| `kanji/翠.md` | Retained (changed passages & direct interactions) | CLEAN | CLEAN |

## Actionable findings

None.

## Per-path assessment summary

- **`kanji/黎.md`**:
  - Reading allocation matches declarations and evidence: `レイ` is selected (`quizOnyomi: [レイ]`, `quizKunyomi: []`) with `黎明` and `黎明期`; `リ` and `くろ.い` are clearly marked **source-only** (both in the table intro and per-row) with accurate evidence limits (`りめい` from *Seisenban Nihon Kokugo Daijiten* / `文明本節用集 (ぶんめいぼんせつようしゅう)`, and `黎い (くろい)` vs everyday `黒い`). Kanjipedia's `もろもろ` / `おお.い` and Daijisen's nanori `たみ` are properly noted as non-quiz readings.
  - Both core meanings ("dark" and "the common people") and the explanations linking them (Jitsū's dark → farmers/common people; Daijisen's `黎元` = black-haired bareheaded people without caps, plus the "many" view) are clear, concise, and faithful to the sources.
  - Visual/structural decomposition is learner-friendly and does not overclaim phonetic transfer: it explains `黍 (きび)` split around the older sound-bearing component so the two share `禾` at the top left and the rest of `黍` sits at the bottom. Transfer check on look-alikes `秀` (`シュウ`), `季` (`キ`), and `移` (`イ`) confirms `禾` is appropriately treated as a shared visual component rather than a phonetic key.
  - Archaic register labels on `黎民` and `黎元` match JMdict; `distractors` (`秀, 季, 移`) and `quiz_exclusions` (13 kanji across dark, people/many, and dawn) are clearly explained and linked.

- **`kanji/黛.md`**:
  - Reading allocation is clear and accurate: `タイ` is selected (`quizOnyomi: [タイ]`, `quizKunyomi: []`) with `翠黛` and `黛青`; `まゆずみ` is properly presented as a recognition-only example (not a reading question and not falsely labeled source-only), clearly distinguishing the spelling `黛` from JMdict's primary spelling `眉墨` (`眉` + `墨`) without confusing pronunciation aid with spelling.
  - Sound-element transfer check (`代` → `タイ`): testing the rule on look-alikes `袋` (`タイ`, e.g. `麻袋`), `貸` (`タイ`, e.g. `貸借`), and `代` itself (`タイ` in `交代`) confirms the phonetic note transfers accurately. The *Shìmíng* (`釈名 (しゃくみょう)`) paronomastic explanation via `代` ("replace") is responsibly qualified as an old dictionary's explanation rather than a settled origin.
  - Both senses (eyebrow ink and dark blue-green / distant mountains) and `黛青 (たいせい)` with its Kanjipedia example (`黛青の色鮮やかな山`, fully glossed with reading) are clear on mobile. `distractors` (`袋, 貸, 黙`) and `quiz_exclusions` (11 kanji) are well-explained.

- **`words/黎明.md`**:
  - Teaches both JMdict/Daijisen senses ("daybreak" and "dawn of a new age") and transparently states that all three examples illustrate the second sense.
  - Examples are well-chosen and fully equipped with readings and accurate translations. The 1918 Kikuchi Kan (`菊池寛 (きくちかん)`) quote from `無名作家の日記 (むめいさっかのにっき, 1918)` properly gives the modern reading `という` for `と云ふ` and explicitly explains `云ふ` as an older spelling of `言う (いう), "say"` so learners do not confuse historical orthography with a modern spelling to memorize.
  - `黎明期 (れいめいき)` is clearly presented in Synonyms and antonyms, and `りめい` (Muromachi-period dictionary) is cleanly bounded in Distinctive meaning ("this card uses れいめい"), matching the Type tests (`黎明` → `Exact`, `れいめい`/`レイメイ` → `KanaOnly`, `りめい` → `Wrong`, `黎明期` and dawn synonyms → `Wrong`).

- **`words/翠黛.md`**:
  - Clearly teaches JMdict sense 2 ("hazy green of distant mountains") and explains the obsolete first sense (blue-green eyebrow ink / painted eyebrows) and the metaphorical bridge comparing distant mountain ranges to painted eyebrows (backed by Daijisen, NKD, and JMdict's sense 3 of `黛` read `まゆずみ`).
  - The Akutagawa (`芥川龍之介 (あくたがわりゅうのすけ)`) quote from `秋山図 (しゅうざんず)` cleanly elides the obscure painting phrase (`高房山の横点を重ねた、`) with `……` / `…`, keeps the modern kana `ような` from Aozora Bunko in the learner example while transparently noting NKD's older kana `やうな`, and glosses `新雨 (しんう)` and `経た (へた)`.
  - Period/register cues are accurate (`新撰朗詠集 (しんせんろうえいしゅう, early twelfth century)`, `秋山図`, third sense "willow leaves", no JMdict frequency mark). Type behavior is verified (`翠黛` → `Exact`, `すいたい`/`スイタイ` → `KanaOnly`, homophone `衰退` and `黛青`/`青黛`/`緑`/`翠` → `Wrong`).

- **`kanji/明.md` (retained)**:
  - Changed passages add `[黎明](../words/黎明.md) れいめい (daybreak; dawn of a new age)` to the `メイ` row of Readings and to Common words, plus JMdict entry `1575330` in Metadata. Style, reciprocal links, and mobile table layout (`mobile-00-table-00.png`) are clean with no adverse interactions.

- **`kanji/翠.md` (retained)**:
  - Changed passages add `[翠黛](../words/翠黛.md) すいたい` (with `[黛](黛.md)`) to the `スイ` row of Readings and to Common words, plus JMdict entry `2736090` in Metadata. Style, reciprocal links, and mobile table layout (`mobile-01-table-00.png`) are clean.

## Optional suggestions (non-blocking)

1. **`kanji/黛.md` (Meaning and origin)**: `青黛 (せいたい)` is listed alongside `翠黛` and `粉黛` without an inline gloss; adding a brief gloss (e.g., `"blue eyebrow ink"`)—and optionally noting that JMdict marks the eyebrow-ink sense of `翠黛` and `青黛` as obsolete—would make the first paragraph slightly smoother before the learner sees `翠黛` glossed as `"the hazy green of distant mountains"` in the Readings table.
2. **`words/黎明.md` (Meaning)**: `夜明け` and `明け方` appear in the opening paragraph without readings, then receive readings and links two sections later under Synonyms and antonyms. Adding `(よあけ)` and `(あけがた)` (or linking them) at first mention would save mobile readers from scrolling ahead.
3. **`kanji/翠.md` (direct interaction with unchanged Meaning and origin)**: Line 25 reads `"Read 翠 as スイ in the gemstone name, not as the modern reading ソツ of 卒."` Since the card now teaches two `スイ` compounds (`翠玉` and `翠黛`), broadening `"in the gemstone name"` to `"in compounds"` is a small future polish (not misleading as-is because the Readings table right below explicitly states `翠 supplies すい` in `翠黛`).

## Exact read coverage

Read in full (one direct `view` per response, in required order for the shared list):
1. `b238-d1a4767a8cb9-blind\shared-read-list.json`
2. `b238-d1a4767a8cb9-blind\01-snapshot.json`
3. `b238-d1a4767a8cb9-blind\02-articles-01.txt` (`kanji/黎.md`, `kanji/黛.md`)
4. `b238-d1a4767a8cb9-blind\02-articles-02.txt` (`words/黎明.md`, `words/翠黛.md`)
5. `b238-d1a4767a8cb9-blind\02-articles-03.txt` (`kanji/翠.md`)
6. `b238-d1a4767a8cb9-blind\03-retained.diff` (`kanji/明.md`, `kanji/翠.md`)
7. `b238-d1a4767a8cb9-blind\04-declarations.json`
8. `b238-d1a4767a8cb9-blind\05-relevant-families-01.xml`
9. `b238-d1a4767a8cb9-blind\06-publisher-evidence.json` (read in 3 ranges: lines 1–200, 201–450, 451–EOF)
10. `b238-d1a4767a8cb9-render\results.json`
11. `b238-d1a4767a8cb9-type-r2\installed-stdout.tsv`
12. `b238-d1a4767a8cb9-type-r2\without-target-declarations-stdout.tsv`
13. `b238-d1a4767a8cb9-blind\07-strokes.json`

## Exact visual coverage

Directly viewed 10 image captures in `b238-d1a4767a8cb9-render\`:
- Contact sheets: `desktop-contact-1.png`, `mobile-contact-1.png`
- Kanji mobile table right-edge captures: `mobile-00-table-00.png` (`kanji/明.md`), `mobile-01-table-00.png` (`kanji/翠.md`), `mobile-02-table-00.png` (`kanji/黎.md`), `mobile-03-table-00.png` (`kanji/黛.md`)
- Full mobile page captures for all four new articles: `mobile-02.png` (`kanji/黎.md`), `mobile-03.png` (`kanji/黛.md`), `mobile-04.png` (`words/翠黛.md`), `mobile-05.png` (`words/黎明.md`)

All viewed captures rendered cleanly with intact tables, readable wrapping on 390px mobile viewports (tables scroll horizontally within their container with `documentWidth: 390`), and working link styling.

## Limits

- Visual inspection used local Playwright headless Microsoft Edge captures (`results.json` notes local responsive CSS, not native Android WebView or physical phone rendering).
- Individual full-page desktop screenshots (`desktop-00.png`–`desktop-05.png`) and full mobile pages for retained cards (`mobile-00.png`, `mobile-01.png`) were reviewed via the contact sheets and mobile table right-edge captures rather than separate full-size opens.
- External dictionary URLs and full `families-*.xml` files were not fetched; verification relied on the pinned excerpts in `05-relevant-families-01.xml` and `06-publisher-evidence.json`.
- Retained cards `kanji/明.md` and `kanji/翠.md` were judged strictly on their changed passages and direct interactions.