# B216 Blind Review — English-Speaking Learner Comprehensibility & Scoped Coverage

**Candidate:** `a6993a36d6298ad71786036d7e7d71f902670bf9` (base `795ec6458867d66bee851f262d380f2b4cdd8dd3`, `contentVersion: 2422c7e11c5dc7b2`)
**Scope:** 11 new articles (full review) + 7 retained articles (edits and direct interactions only). Read-only, unpublished.

## Per-Article Verdict Table

| path | comprehensibility | scoped coverage |
| --- | --- | --- |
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

## Blocking / Required Findings

None. All 18 articles pass learner comprehensibility and scoped coverage for this facet (high confidence).

## Facet Evaluation Summary (Direct Reads & Views)

- **Standalone English & terminology:** Clear, idiomatic, and self-contained across all 11 new articles and all 7 retained diffs. No repo-internal meta leakage. Cultural/domain terms (Pure Land / `浄土` / `極楽往生`, Qing compilation *Complete Library of the Four Treasuries*, botanical cone vs. geometric cone, `と`/`たる` attachment) are explained in plain English.
- **Meaningful contrasts & scope of statements:** Visual distractors and semantic boundaries are concrete and well-scoped: `欽` in `欽定` (respect for sovereign authority, not sovereign admiration), `毅` vs. `強い` (resolve vs. physical strength) and competing etymologies (`Shin Jigen` vs. Shirakawa's *Jitsū*), `毬` (`まり` ball vs. `いが` burr vs. `毬果`/`球果` cone vs. `かさ`), `汐`/`潮` (explicitly rejecting an absolute evening/morning rule), `欣然と` vs. `喜んで`/`しぶしぶ`/`うれしい`, `欣求` vs. `求める`, `欽定` vs. `決定`/`勅令`, `毅然` vs. `きっぱり`/`頑固`/`決心`, `毬果` vs. `松ぼっくり`/`種`, `潮汐表` vs. `潮`/`潮流`/`潮位表` and prediction vs. measurement.
- **Reading allocation & translations:** Every selected reading in `04-declarations.json` is taught and reciprocally linked; unselected/source-only/recognition readings (`コン`, `よろこ.ぶ`, `よろこ.び`, `つつし.む`, `ギ`, `つよ.い`, `いが`, `まり`, `うしお`, `せい`) are clearly labeled and scoped. All Japanese examples have accurate kana readings and natural, aligned English translations.
- **Two genuinely different translated contexts per new word (issue #60 point 4):**
  - `words/欣然.md`: accepting a lecture invitation (`講演の依頼を欣然と引き受けた`) vs. welcoming a traveler (`旅人を欣然と迎えた`).
  - `words/欣求.md`: a monk discoursing on longing for the Pure Land (`浄土を欣求する心`) vs. a song expressing a person's wish for rebirth (`極楽往生を欣求する人の願い`).
  - `words/欽定.md`: 1881 constitutional proposal (`欽定憲法`) vs. Qing scholarly compilation (`欽定の『四庫全書』`), demonstrating both compound and `の` attachment.
  - `words/毅然.md`: refusing an unreasonable demand (`毅然と断った`) vs. maintaining a resolute stance under criticism (`毅然たる態度`), demonstrating both `と` and `たる`.
  - `words/毬果.md`: observing a young cone on a pine branch (`松の枝に若い毬果がついていた`) vs. examining seeds inside a cone in a practical class (`毬果の中の種子を観察した`).
  - `words/潮汐表.md`: checking tomorrow's low tide (`潮汐表で...干潮`) vs. comparing high-tide times across two ports (`二つの潮汐表に載っている満潮`), contrasting `で` vs. `に` and `干潮` vs. `満潮`.
- **Actual visible quiz cues (`typing_hint`):** Verified directly in `02-articles-02.txt`, `03-retained.diff`, and `08-type-installed.tsv`:
  - `words/欣然.md` (`First kanji has 欠 on the right.`), `words/欣求.md` (`Two kanji; the first contains 欠.`), `words/毅然.md` (`First kanji has 殳 on the right.`), `words/毬果.md` (`First kanji contains 毛.`), `words/潮汐表.md` (`Middle kanji contains 夕.`), and `words/潮.md` (`朝 on the right; two kana.`) are all intelligible, concise, and directly disambiguate the tested controls (`忻然`, `欣求浄土`, `き然`/`欣然`, `球果`, `潮位表`/`潮見表`, `汐`/`塩`/`うしお`). `words/欽定.md` omits `typing_hint`, which is appropriate given its distinct English prompt and non-colliding controls.
- **Retained edits (7 articles):** All edits in `03-retained.diff` (`kanji/定.md`, `kanji/果.md`, `kanji/求.md`, `kanji/潮.md`, `kanji/然.md`, `kanji/表.md`, `words/潮.md`) are clean, accurate, and preserve/improve clarity (notably `kanji/求.md` promoting `グ` into the Readings table, `kanji/然.md` switching `; literary` to `(literary)` to keep semicolon-separated entries unambiguous, and `words/潮.md` adding `typing_hint` and linking `[汐](../kanji/汐.md)`).
- **Rendered previews & tables:** All 11 directly viewed preview images are legible with clean wrapping and no clipping on desktop, mobile, or scrolled mobile right-edge table captures. No markdown images/illustrations are embedded in the 18 articles (stroke data lives in `strokes/*.json`).

## Optional / Non-Blocking Suggestions

1. **`words/毬果.md` (`Synonyms and antonyms`):**
   - *Severity:* Optional (minor clarity polish).
   - *Passage:* `A [種](種.md) (たね) is a seed; in the second example the learner examines the seeds borne by the cone.`
   - *Consequence:* The second example actually uses `種子 (しゅし)` and translates the subject as "we examined", so a learner glancing back for `種 (たね)` may momentarily pause at the vocabulary/pronoun shift.
   - *Remedy:* Briefly note that `種子 (しゅし)` in the second example is the formal/botanical counterpart of everyday `種 (たね)`, and match "we" instead of "the learner".
   - *Evidence & confidence:* Direct read of `02-articles-02.txt` (`words/毬果.md`); high confidence.
2. **`kanji/毅.md` (`Readings`, `ギ` row):**
   - *Severity:* Optional.
   - *Passage:* `Use unvoiced き in ごうき and きぜん.`
   - *Consequence:* `ごうき` appears before `剛毅 ごうき` is defined three lines later in `Common words`.
   - *Remedy:* Write `剛毅 (ごうき) and 毅然 (きぜん)`.
   - *Evidence & confidence:* Direct read of `02-articles-01.txt` (`kanji/毅.md`); high confidence.
3. **`kanji/欣.md`, `kanji/欽.md`, `kanji/毅.md`, `kanji/毬.md`, `kanji/汐.md` (`Meaning and origin` / `Readings`):**
   - *Severity:* Optional.
   - *Passage:* `Shin Jigen analyzes ...` (all 5 new kanji) and `Kanjipedia heads this spelling` (`kanji/欣.md`).
   - *Consequence:* English-speaking learners unfamiliar with Japanese reference works may not immediately recognize *Shin Jigen* as a kanji dictionary, and "heads this spelling" is slightly lexicographical.
   - *Remedy:* Italicize or briefly gloss *Shin Jigen* (e.g., "the kanji dictionary *Shin Jigen*") and use "lists this spelling" instead of "heads this spelling".
   - *Evidence & confidence:* Direct read of `02-articles-01.txt`; high confidence.
4. **`kanji/定.md` (`Readings`, `テイ` row):**
   - *Severity:* Optional (cosmetic).
   - *Passage:* `[予定](../words/予定.md) (よてい) — plan; schedule; [欽定](../words/欽定.md) きんてい — establishment by royal decree`
   - *Consequence:* Minor punctuation inconsistency within the same cell (parenthesized `(よてい)` vs. bare `きんてい`).
   - *Remedy:* Match `(きんてい)` to the existing cell style if desired.
   - *Evidence & confidence:* Direct read of `03-retained.diff`; high confidence.
5. **`words/潮汐表.md` (`Synonyms and antonyms`):**
   - *Severity:* Optional.
   - *Passage:* Mentions `潮位表 (ちょういひょう)` but not `潮見表 (しおみひょう)` (present in Digital Daijisen and `08-type-installed.tsv`).
   - *Consequence:* None blocking (`typing_hint: Middle kanji contains 夕.` already distinguishes `潮汐表` from both), but naming `潮見表` could further help learners encountering everyday tide charts.
   - *Evidence & confidence:* Direct read of `02-articles-02.txt`, `04-declarations.json`, and `08-type-installed.tsv`; medium confidence.

## Direct Reads/Views vs. Recorded Checks

### Directly read by me
- All 10 files in `shared-read-list.json` (`00-readme.txt`, `01-snapshot.json`, `02-articles-01.txt` through `02-articles-04.txt`, `03-retained.diff`, `04-declarations.json` in three ranges 1–320 / 321–640 / 641–EOF, `05-selected-families.xml`, `18-preselection-controls.json`).
- Additional blind-packet evidence files: `08-type-installed.tsv`, `10-gates.json`, `gate-lint.txt`, `11-render-index.json`, `13-package-check.txt`, `14-tests.txt`, `15-links.json`, `16-canonical-validator.txt`, `19-reciprocity.json`.
- Directory listings of `b216-a6993a36d629-blind` and `b216-a6993a36d629-render`.

### Directly viewed preview images (`b216-a6993a36d629-render`)
- **Named PNG file counts in directory (51 PNGs total, plus `results.json`):**
  - 18 full desktop captures: `desktop-00.png`–`desktop-17.png`
  - 18 full mobile captures: `mobile-00.png`–`mobile-17.png`
  - 11 mobile right-edge table captures: `mobile-00-table-00.png`–`mobile-10-table-00.png`
  - 4 contact sheets: `desktop-contact-1.png`, `desktop-contact-2.png`, `mobile-contact-1.png`, `mobile-contact-2.png`
  - (Matches `11-render-index.json`: 36 full desktop/mobile captures + 11 right-edge captures; 4 contact sheets are additional.)
- **Exact 11 PNG files directly viewed by me:**
  - Desktop (4): `desktop-02.png` (`kanji/欣.md`), `desktop-09.png` (`kanji/然.md`), `desktop-13.png` (`words/欽定.md`), `desktop-17.png` (`words/潮汐表.md`)
  - Mobile full (3): `mobile-02.png` (`kanji/欣.md`), `mobile-13.png` (`words/欽定.md`), `mobile-16.png` (`words/潮.md`)
  - Mobile right-edge tables (4): `mobile-02-table-00.png` (`kanji/欣.md`), `mobile-05-table-00.png` (`kanji/毬.md`), `mobile-07-table-00.png` (`kanji/汐.md`), `mobile-09-table-00.png` (`kanji/然.md`)

### Accepted as recorded (not re-executed by me)
- `10-gates.json`: `audit: 0`, `quiz_safety: 0`, `reading_exposure: 0`, `reading_options: 0`, `meta_scan: 0`, `word_quiz: 0`, `budget: 0`, `grammar: 0`, and **`lint: 1`** (inspected in `gate-lint.txt`: 19 errors, 28 warnings — `unknown keys ['phonetic']` and `phonetic-compound` tag prefix on `欣`/`欽`/`毬`/`汐`, plus legacy unrowed metadata readings on retained `定`/`果`/`然`/`表`, and a warning on `汐.md` referencing `潮`; these are schema/linter rules rather than learner-comprehensibility defects).
- `16-canonical-validator.txt`: `0 error(s)`.
- `14-tests.txt`: 526 tests `OK`.
- `13-package-check.txt`: 4 archives, 11,467 files, 39,344,415 bytes compressed.
- `15-links.json`: 138 local links checked; all 23 external URLs HTTP 200.
- `19-reciprocity.json`: 2,265 required pairs, `directionsFailed: []`, `requiredAbsent: []`.
- `18-preselection-controls.json` and `08-type-installed.tsv`: bounded synthetic JVM runs on proposed declarations / candidate body parser.

## Limits
- Blind, read-only review of the local unpublished snapshot; no external web pages, writer rationale, or other reviewers' reports were consulted.
- Only 11 representative PNGs out of the 51 PNGs in `b216-a6993a36d629-render` were visually inspected.
- Responsive Python-Markdown HTML previews (`local layout, not Android`) and bounded JVM selector runs do **not** constitute native Android app rendering, device font, or SRS/scheduling acceptance.
- Recorded gate, test, link, and reciprocity outputs were inspected as recorded artifacts and not independently re-run.