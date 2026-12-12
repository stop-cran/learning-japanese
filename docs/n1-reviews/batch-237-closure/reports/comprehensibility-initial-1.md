Snapshot: 2cd5ba6373e4eeb83ff27cb14a1cd77578eaa492
Reviewer model: Gemini 4 Neon (gemini-4-neon)
Review scope: B237 R3 independent comprehensibility and scoped-coverage review (tree 80994157b6f4e86025d57f5ec211c75c59481fd7, base 86a3ef21951c9f328b0e12f0c709a650251b3510).

## Verdicts by Path

| Path | Scope | Comprehensibility | Scoped coverage |
| --- | --- | --- | --- |
| `kanji/颯.md` | Full new article | CLEAN | CLEAN |
| `kanji/馨.md` | Full new article | CLEAN | CLEAN |
| `kanji/駿.md` | Full new article | NEEDS FIX | CLEAN |
| `kanji/魁.md` | Full new article | CLEAN | CLEAN |
| `kanji/麿.md` | Full new article | CLEAN | CLEAN |
| `words/颯爽.md` | Full new article | NEEDS FIX | CLEAN |
| `words/馨香.md` | Full new article | CLEAN | CLEAN |
| `words/優駿.md` | Full new article | CLEAN | CLEAN |
| `words/首魁.md` | Full new article | CLEAN | CLEAN |
| `words/麿.md` | Full new article | NEEDS FIX | CLEAN |
| `kanji/優.md` | Retained (diff + interactions) | CLEAN | CLEAN |
| `kanji/呂.md` | Retained (diff + interactions) | CLEAN | CLEAN |
| `kanji/爽.md` | Retained (diff + interactions) | CLEAN | CLEAN |
| `kanji/首.md` | Retained (diff + interactions) | CLEAN | CLEAN |
| `kanji/香.md` | Retained (diff + interactions) | CLEAN | CLEAN |
| `kanji/麻.md` | Retained (diff + interactions) | CLEAN | CLEAN |

## Actionable Findings

### 1. `words/麿.md` — `typing_hint` reveals the answer kanji on the spelling prompt
- **Passage:** Frontmatter line 7: `typing_hint: Write 麿, not 麻呂`
- **Learning impact:** In the Type (spelling) exercise, `typing_hint` is shown on the prompt to tell the learner which writing form is expected. Displaying `麿` directly inside the hint gives away the exact target kanji before the learner tries to recall or type it, defeating the spelling task.
- **Evidence:** `-type-r3\installed-stdout.tsv` shows `麿	麿	Exact	KanaOnly	Exact	麿	Write 麿, not 麻呂	present` (while `麻呂` is graded `Wrong`, and compare non-spoiler form hints like `hiragana` on `にわたって`, `ぜひ`, and `ぜひとも`).
- **Remedy:** Replace `typing_hint` with a non-spoiler form hint that distinguishes the one-kanji target from two-kanji `麻呂` without showing `麿`, e.g., `one kanji` or `single-kanji spelling`. (The body sentence "This card uses 麿, and its typing hint asks for that spelling." remains accurate.)
- **Severity:** High
- **Confidence:** High

### 2. `kanji/駿.md` — Missing reading on `駿州` and imprecise gloss grouping `駿府` as the province
- **Passage:** Readings table, `スン` row: `Digital Daijisen also gives 駿州 and 駿府 (すんぷ) for the province of Suruga.`
- **Learning impact:** An English-speaking learner reading on a phone is not given the reading of `駿州` (`すんしゅう`) right next to `駿府 (すんぷ)` in a row specifically teaching the `スン` reading. In addition, grouping both as "for the province of Suruga" blurs `駿州` (another name for Suruga Province) with `駿府` (the provincial capital/castle town, present-day Shizuoka City).
- **Evidence:** `02-articles-02.txt` (`kanji/駿.md`) and `mobile-07-table-00.png`; `06-publisher-evidence.json` (`駿` Digital Daijisen entry lists `駿州・駿府` under the Suruga sense as compounds using `駿` for Suruga, not defining `駿府` as the province itself).
- **Remedy:** Add the reading `(すんしゅう)` for `駿州` and distinguish the two names, e.g.: `Digital Daijisen also gives 駿州 (すんしゅう), another name for Suruga Province, and 駿府 (すんぷ), its provincial capital.`
- **Severity:** Medium
- **Confidence:** High

### 3. `words/颯爽.md` — Missing reading on `勇壮で快い`
- **Passage:** Distinctive meaning: `字通 (じつう) glosses the word as 勇壮で快い, "brave and pleasing," and cites the Tang poet 杜甫 (とほ).`
- **Learning impact:** Every other unfamiliar Japanese word and quotation in the article carries a reading (`風姿 (ふうし)`, `英姿 (えいし)`, `杜甫 (とほ)`, and the full 1918 quote). Leaving `勇壮で快い` without a reading forces a phone learner to guess or look up `勇壮` and the kun reading of `快い`.
- **Evidence:** `02-articles-03.txt` (`words/颯爽.md`) and `mobile-12.png`.
- **Remedy:** Add the reading: `勇壮で快い (ゆうそうでこころよい)`.
- **Severity:** Low
- **Confidence:** High

## Scoped Coverage Summary
- **Reading allocation & collision explanations:** `駿 シュン` and `麿 まろ` are cleanly selected and supported; recognition-only readings (`颯 サツ/さっ.と`, `馨 ケイ/かお.る/かおり`, `駿 スン`, `魁 カイ/さきがけ`) and source-only readings (`颯 ソウ`, `馨 キョウ`, `駿 すぐ.れる`, `魁 かしら`) are accurately labeled and separated from quiz readings. The Notes on `颯`, `馨`, and `魁` clearly explain to a learner why each card has no reading question (via `ふく`, `か`, and `賄` `かい` collisions) while keeping the card in the meaning quiz.
- **Cross-card transfer & links:** The `麿` = `麻` + `呂` kokuji explanation transfers consistently across `kanji/麿.md`, `words/麿.md`, `kanji/麻.md`, and `kanji/呂.md`. `馨香`'s two readings (`けいこう` / `けいきょう`, with `きょう` from `香`) align across `kanji/馨.md`, `words/馨香.md`, and `kanji/香.md`. `花魁 (おいらん)` is clearly marked as a historical whole-word special reading on `kanji/魁.md` so it is not confused with a reading of `魁`.
- **Quotations, registers, and look-alikes:** The `土佐日記`, `思出の記`, `菅家文草`, `話の屑籠`, `西洋事情`, and `忠直卿行状記` quotations have clear translations, dates, and grammatical/orthographic notes (`せむ`, `返し`, `欠いで`/`欠いて`, `其の`, `にて`/`是なり`, `秀れて`/`優れて`). Period/register labels and look-alike sets (`颯/楓/鳳/粒`, `馨/殻/穀/声`, `駿/験/駐/酸`, `魁/塊/魂/醜`, `麿/磨/麻/魔`) are clear and accurate.

## Optional Suggestions (Non-Blocking)
1. `kanji/颯.md`: Add a brief English gloss for `颯然 (さつぜん)` in Meaning and origin (parallel to `颯颯 (さっさつ), "rustling, soughing,"`).
2. `kanji/馨.md`: Add a brief English gloss for `芳馨 (ほうけい)` in Meaning and origin (parallel to `素馨 (そけい), "Spanish jasmine,"`).
3. `words/馨香.md`: The second example bullet (`馨香は「けいきょう」とも読む。`) is metalinguistic rather than a usage example; consider replacing it with a natural sentence or moving that note to prose, and note that `-type-r3\installed-stdout.tsv` grades kana-only `けいきょう` as `Wrong` (only primary `けいこう` is `KanaOnly`).
4. `kanji/香.md`: Optionally mention `馨香 けいきょう` in the `キョウ` row as well (currently noted only in the `コウ` row).

## Read and Visual Coverage
- **Files read (in exact order):**
  1. `-blind\shared-read-list.json`
  2. `-blind\01-snapshot.json`
  3. `-blind\02-articles-01.txt` through `-blind\02-articles-07.txt`
  4. `-blind\03-retained.diff`
  5. `-blind\04-declarations.json`
  6. `-blind\05-relevant-families-01.xml` through `-blind\05-relevant-families-03.xml`
  7. `-blind\06-publisher-evidence.json` (lines 1–250, 251–550, 551–900, 901–EOF)
  8. `-type-r3\installed-stdout.tsv` and `-type-r3\without-target-declarations-stdout.tsv`
  9. `-render\results.json` (lines 1–350, 351–750, 751–EOF)
- **Images directly viewed (15):**
  - Contact sheets: `desktop-contact-1.png`, `desktop-contact-2.png`, `mobile-contact-1.png`, `mobile-contact-2.png`
  - Mobile table right-edge captures: `mobile-01-table-00.png` (呂), `mobile-03-table-00.png` (颯), `mobile-05-table-00.png` (香), `mobile-06-table-00.png` (馨), `mobile-07-table-00.png` (駿), `mobile-08-table-00.png` (魁), `mobile-09-table-00.png` (麻), `mobile-10-table-00.png` (麿)
  - Full mobile page captures: `mobile-07.png` (`kanji/駿.md`), `mobile-12.png` (`words/颯爽.md`), `mobile-15.png` (`words/麿.md`)
  - All inspected layouts wrapped cleanly without horizontal overflow (`documentWidth == width` on all 32 captures in `results.json`; mobile tables scroll cleanly within `358px` viewport containers).

## Limits
- Visual inspection used local Playwright headless Microsoft Edge renders, not the native Android app.
- Individual full-page screenshots outside the 15 viewed images were checked via the four contact sheets and `-render\results.json` metrics only.
- Read-only review of the provided snapshot packet; no Git commands, primary checkout access, live app runs, or external URL fetches were performed.