# Source record: Romaji and typing Japanese

Article: `articles/romaji-and-japanese-input.md` ([issue #82](https://github.com/stop-cran/learning-japanese/issues/82), article 6).
Sources were opened and read on 2026-12-10; Wikipedia revisions are given by ID because the pages change.

## Key finding: the official rules changed in December 2025

The 1954 cabinet notice ローマ字のつづり方 (昭和29年内閣告示第1号), which the issue named as the primary source, was
**abolished on 22 December 2025** and replaced by a new, Hepburn-based ローマ字のつづり方 (令和7年内閣告示第4号).
The Agency for Cultural Affairs page for the 1954 rules now carries a notice saying so. The article therefore presents
Hepburn as the current official basis and Kunrei as the former main table that learners still meet.

## Sources inspected and the claims they support

| Source | Claims supported in the article |
| --- | --- |
| [Agency for Cultural Affairs, ローマ字のつづり方 (令和7年12月22日内閣告示第4号)](https://www.bunka.go.jp/kokugo_nihongo/sisaku/joho/joho/kijun/naikaku/roma/index2.html) and its [full text PDF](https://www.bunka.go.jp/kokugo_nihongo/sisaku/joho/joho/kijun/naikaku/pdf/94303201_01.pdf) (7 pages, read in full) | The notice abolishes the 1954 notice. One table (本表): shi, chi, tsu, fu, ji, sha, cha, ja; ヲ = o; ヂ, ヅ = ji, zu. 添え書き 1: ン is always n (shinbun). 2: っ doubles the consonant, for ch the c (nicchoku). 3: long vowels with a macron (Ōtawara-style, Tōhoku, kāsan) or, without marks, vowels spelled as in modern kana (Touhoku, kaasan, ookami); for long い and for エ-row + い words the unmarked form (kawaii, niisan, tokei, Heisei) is usual. 4: apostrophe (tan'i, sen'in). 7: particles は, へ, を written wa, e, o. 8: field-specific spellings are not required to change; examples judo, Tokyo, Ohtawara, Shimbashi, ramma, tempura, matcha against jūdō/juudou, Tōkyō/Toukyou, Shinbashi, tenpura, maccha. 9: personal and organization names respect the holder's wishes. 付 対照表: the 1954 Table 1 (Kunrei) si, ti, tu, hu, zi, sya, tya, zya; Table 2 shi, chi, tsu, fu, ji and di, du, wo. Basis for "the new government rules prefer the second" (Shinbashi, maccha), the long-vowel paragraph (Ōsaka/Oosaka and gakkō/gakkou follow the notice's ō/oo and ō/ou patterns), and the Kunrei column of the article's table. |
| [Agency for Cultural Affairs, former 1954 rules](https://www.bunka.go.jp/kokugo_nihongo/sisaku/joho/joho/kijun/naikaku/roma/index.html), [前書き](https://www.bunka.go.jp/kokugo_nihongo/sisaku/joho/joho/kijun/naikaku/roma/maegaki.html), [そえがき](https://www.bunka.go.jp/kokugo_nihongo/sisaku/joho/joho/kijun/naikaku/roma/soegaki.html) | Page notice: abolished on 2025-12-22. 前書き: Table 1 for general use; Table 2 only where international relations or established custom made change difficult. そえがき 4: long vowels with a circumflex (^), doubled vowels allowed in capitals. Basis for "from 1954 Kunrei was the government's main table" and "Tôkyô: the older official style". (The table images on `honbun.html` were not machine-readable; the Table 1/Table 2 spellings were taken from the 2025 notice's comparison table.) |
| [Council for Cultural Affairs, summary of the 改定ローマ字のつづり方 report (2025-08-20), PDF](https://www.bunka.go.jp/seisaku/bunkashingikai/sokai/sokai_25/98/pdf/94261201_02.pdf) | Kunrei (Table 1) did not take root in daily life and was mainly taught in schools; Hepburn widely used, on passports, road signs and guidance; ONO YUKI could be オノ ユキ or オオノ ユウキ when length is unmarked; spelling rules are separate from keyboard "romaji input" and require no change to input methods. |
| [Kanagawa Prefecture passport centre: ヘボン式ローマ字](https://www.pref.kanagawa.jp/docs/h6d/passport/hepburn.html) (updated 2026-07-24) and [非ヘボン式ローマ字](https://www.pref.kanagawa.jp/docs/h6d/passport/hihepburn.html) (updated 2025-11-18) | Passport names follow Hepburn under 旅券法施行規則 Art. 9. Long お and う not written (大野 ONO, 佐藤 SATO, except a final long お: TAKATOO); ん before b, m, p written M (NAMBA); っ before ch written T (HOTCHI). Non-Hepburn OONO or OHNO available on request, without supporting documents for long-vowel names on a first passport. The MOFA page cited by Wikipedia (`ezairyu.mofa.go.jp/passport/hebon.html`) could not be reached (connection failure); the prefecture pages were used instead. |
| [Wikipedia, Hepburn romanization](https://en.wikipedia.org/wiki/Hepburn_romanization), revision 1381583755 | Hepburn learned by most foreign students and used for names, train tables and road signs; Kunrei came from a compromise version of Nihon-shiki (1937); the December 2025 revision; modified Hepburn uses macrons and n before b, m, p; road-sign romaji forbids macrons; long-vowel variants Tōkyō, Tôkyô, Tokyo, Tohkyoh, Toukyou (wāpuro), Tookyoo; particles wa, e, o in modified Hepburn and wo in traditional Hepburn; っ before ch written tch. |
| [Wikipedia, Nihon-shiki](https://en.wikipedia.org/wiki/Nihon-shiki), revision 1375714258 | Kunrei followed Nihon-shiki and is nearly identical, merging di/du and wo; Nihon-shiki writes ぢ di, づ du, を wo even as a particle. |
| [Microsoft Learn, Japanese IME](https://learn.microsoft.com/en-us/globalization/input/japanese-ime) (read from its source, [MicrosoftDocs/globalization `japanese-ime.md`](https://github.com/MicrosoftDocs/globalization/blob/0a2835504330123d8cdbe90bf0a0e1922e448983/globalization/input/japanese-ime.md), because learn.microsoft.com failed the TLS handshake from this machine) | Typing "haru" shows はる; Space converts to 春; Enter keeps hiragana; F7 converts to full-width katakana; kana and romaji input can be switched. |
| [Microsoft Support, Microsoft Japanese IME](https://support.microsoft.com/en-us/windows/microsoft-japanese-ime-da40471d-6b91-4042-ae8b-713a96476916) | Key assignments (F6–F10, kana/romaji switch). It publishes no romaji-to-kana table; none was found elsewhere on Microsoft sites. |
| [Google Japanese Input (Mozc) `romanji-hiragana.tsv`](https://github.com/google/mozc/blob/60af02ff797275f2ba1b7fddccdec916798d112e/src/data/preedit/romanji-hiragana.tsv), commit 60af02f (last change to the file, 2025-04-01) | Table of the open-source engine behind Google Japanese Input: n, nn, n', xn → ん; doubled consonants (kk, tt, …, cc) and tch → っ; la/xa, lya/xya, ltu/xtu, ltsu/xtsu, lwa/xwa → small kana; - → ー; wo → を; di → ぢ, du → づ; si/shi, tu/tsu, hu/fu, zi/ji all accepted; ha → は, he → へ. |
| [Android (Google), Gboard keyboard layouts, article 466](https://www.android.com/intl/ja_jp/articles/466/) and [article 243](https://www.android.com/intl/ja_jp/articles/243/) | Gboard's Japanese keyboard offers 12-key (flick or toggle) and QWERTY layouts, plus GODAN and handwriting; QWERTY is used for romaji input. |
| Direct test of Microsoft IME, this machine: Windows 11 build 26300.10248, `IMJPTIP.DLL` 10.0.26100.10248, romaji style `MS-IME` (default), hiragana mode, each string committed with Enter in a test window | `konnichiwa` → こんいちわ; `konnnichiha` → こんにちは; `kinnenn` → きんえん; `kin'en` and `kinnen` → きんえ + letter n; `hon` → ほ + letter n, `honn` → ほん; `kanji` → かんじ; `kitte` → きって; `gakkou` → がっこう; `maccha` → まっちゃ; `matcha` → ま + letter t + ちゃ; `ko-hi-` → こーひー, then F7 → コーヒー; `toukyou` → とうきょう; `ookii` → おおきい; `oosaka` → おおさか; `watashiha` → わたしは; `wo` → を; `o` → お; `xtu`, `ltu` → っ; `axtu` → あっ; `la` → ぁ; `xya` → ゃ; `di` → ぢ; `du` → づ; `shi`/`si` → し; `tsu`/`tu` → つ; `fu`/`hu` → ふ; `ji`/`zi` → じ; `ha` → は; `he` → へ; `shimbun` → し + letter m + ぶ + letter n; `tempura` → て + letter m + ぷら. |
| [kanji-cards-android 0f1ddcd](https://github.com/stop-cran/kanji-cards-android/tree/0f1ddcd3d932e485c597e5da98aca938e920aa5e): `core/.../kana/KanaCatalog.kt`, `core/.../content/Romaji.kt`, `core/.../markdown/Markdown.kt` | The Kana practice labels を wo, ぢ di (also accepts ji), づ du (also zu), shi, chi, tsu, fu, ji; inline code spans render; reading search maps ō to おう. |
| [Wikipedia, Japanese phonology](https://en.wikipedia.org/wiki/Japanese_phonology), revision 1390302499 (as in the pilot's record) | /r/ prototypically an apical tap. |
| Word cards in this repository: 東京, 春, ローマ字, 抹茶, ビール, ビル, 大阪, 学校, 時計, コーヒー, 禁煙, こんにちは (linked); 大きい, 切手, 漢字 (glosses checked, not linked) | Readings and glosses. |

## Approximations and editorial choices

- "Romaji is not a pronunciation guide" is the series' editorial position, carried over from the pilot; the r-tap example
  rests on the pilot's phonology sources.
- The Hepburn/Kunrei table gives Hepburn on the left, matching the app; Kunrei spellings are from the 2025 notice's comparison table.
- "Dictionaries, many textbooks" for macrons is a hedged summary of Wikipedia's modified-Hepburn section, not a survey.
- Typing claims are stated for Microsoft IME (tested) and Google Japanese Input (its public table). Phone keyboards
  were not tested; the article says only that a Japanese QWERTY layout works the same way and that 12-key layouts skip romaji.
- The trailing-n behaviour (a single final n stays a letter on Enter) is attributed to Microsoft IME only, since it was
  observed there; Mozc's table alone does not show what happens to a pending n on commit.
- The example sentence 私は学生です is reused from the pilot.

## Pilot's UNVERIFIED items, now resolved

- **Which romaji is typed for を:** `wo` (Mozc table; Microsoft IME tested). `o` gives お.
- **Which key is typed for ー:** the hyphen key `-` (Mozc table; Microsoft IME tested). Phone keyboards not tested; the
  article ties the hyphen key to typing in general, not to a specific phone layout.

## Verified but deliberately omitted

- ン written m before b, m, p in traditional Hepburn beyond the Shimbashi/NAMBA mention; apostrophe rules (tan'i) beyond the pilot's kin'en.
- Hyphens in compounds (Tanaka-san) and capitalization rules from the 2025 notice.
- Personal names: the notice's rule to respect the holder's wishes (only the passport OONO/OHNO option is mentioned).
- Other IME spellings (xn for ん, ltsu, lwa, z- for 〜) and Google Japanese Input's tch support beyond one sentence.

## UNVERIFIED and excluded

- Romaji typing on phone keyboards (Gboard QWERTY, iOS): not tested. The article does not claim key-by-key behaviour on phones.
- What Google Japanese Input does with a single trailing n on commit: not tested; not claimed.
- Railway station sign conventions (some boards use macrons): only a photo caption was found; not mentioned.
- Which romaji style specific textbooks use: no survey; the article says only "many textbooks".

## Review and reconciliation

Blind facet-split review of snapshot `e8f94f90b` (temporary branch `review/romaji-input`, deleted after publication).
Models as reported by each reviewer session (launched with the same model IDs; no discrepancy reported):

| Facet | Model | Verdicts (correctness / scoped coverage / comprehensibility) |
| --- | --- | --- |
| Correctness | Gemini 4 Neon (`gemini-4-neon`) | NEEDS FIX / CLEAN / UNVERIFIED (not examined) |
| Consistency and quiz safety | Claude Opus 5.5 (`claude-opus-5.5`) | CLEAN (light) / CLEAN / CLEAN (light); consistency and app rendering NEEDS FIX (minor); quiz safety CLEAN |
| Comprehensibility | GPT-6.2 Sol (`gpt-6.2-sol`) | UNVERIFIED (not examined) / NEEDS FIX / NEEDS FIX |

Findings and resolutions in the revised snapshot:

- koohii "matches what you type" contradicts `ko-hi-` (correctness, comprehensibility; shared): **resolved**. The series label
  is qualified as matching typing only for hiragana long vowels; the typing table shows `ko-hi-` → こーひー → F7 → コーヒー.
- maccha presented as a Hepburn variant (correctness, Gemini only): **resolved**. Pairs now say Hepburn writes Shimbashi and
  matcha, the 2025 rules Shinbashi and maccha.
- "Passports leave length out" overgeneralizes (final long お is kept, TAKATOO) (correctness, Gemini only): **resolved**:
  "drop most long vowels".
- Setup step assumed romaji input; phone QWERTY "works the same way" after desktop keys; konnichiwa result not tied to the
  tested IME (comprehensibility, GPT only; Gemini raised the phone point as optional): **resolved**. Romaji versus kana
  input explained; phones pick kanji from suggestions (hedged); konnichiwa attributed to Microsoft IME; a note that the
  examples were checked on a computer.
- "Tokyo has two vowels" mixes units; "romaji matters only when you type" contradicts signs (comprehensibility GPT;
  Claude optional on the first): **resolved** with と・う・きょ・う and a revised closing.
- Missing first-use aids and glosses: particle, circumflex, QWERTY, kanji, kitte, こんにちは (GPT); 大阪 gloss and
  こんにちは link (Gemini optional, Claude finding; shared); particle definition (Claude): **resolved**.
- App labels wo, di, du called "Hepburn" (consistency, Claude only): **resolved**: "Hepburn, except を wo and ぢ, づ di, du,
  older spellings…; it also accepts ji and zu", plus a note that ん is labelled n in the app (Claude optional, adopted).
- "(Romaji: …)" instead of the style sheet's "(Read …)" (consistency, Claude only): **resolved**.
- "Macrons do not work" unsupported; r-tap without a phonology source (consistency, Claude only): **resolved**: reworded
  as advice and recorded above; Japanese phonology added to Sources.
- Optional items adopted: a one-line answer to the opening question (GPT); quoted ローマ字 gloss (Claude).
- Branch behind main (Claude limit): rebased before publication; manifest regenerated. Articles 1 and 3 reached main during
  review, so their plain-text references became links.

Confirmation pass on revised snapshot `e00b45b1e` by the same three reviewers: Gemini 4 Neon correctness CLEAN, scoped
coverage CLEAN, all its items resolved; Claude Opus 5.5 all facets CLEAN, all items resolved (branch-behind-main partially,
since main moved again before publication); GPT-6.2 Sol scoped coverage CLEAN, all items resolved, one new minor regression:
"Passports drop most long vowels" suggests the vowel itself vanishes. **Resolved** before publication with the reviewer's
wording ("Passport spellings usually do not show vowel length"). Optional polish adopted: `nn` in backticks and "only for
typing" (Claude); "in Microsoft IME" in the ー row (GPT); the word-card row above split into linked and gloss-checked words
(Claude). These last edits use the reviewers' own remedies and were not sent for a further pass.

Remaining limits: no Android device or phone keyboard was tested; Google Japanese Input was checked from its public table,
not run.