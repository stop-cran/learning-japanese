# B204 Independent Blind Review — Comprehensibility & Learning Value

## Snapshot
- **Candidate commit:** `33545cd8713e21c077d80b8c9db8cc82700bb4ff`
- **Base commit:** `46ef1be9ba5f64e828dbd90c276537193a7894f1`
- **Content version:** `5026189a7eeb2065`
- **Common packet inventory SHA256:** `ca0c172ea9eac9a05e94a6f79adc6ae5008e7fbe4bf434f6a2f9f61325e96f68`
- **Mechanical packet inventory SHA256:** `5952e492c32be74f9ca9ff4eec23fd601d341886a5990b06dd3c5662918da235`

## Scope
- **Assigned facets:** Comprehensibility; Scoped coverage (plus row-specific pedagogical/usefulness and clarity decisions on the 4 untagged supports `天佑`, `射倖心`, `匡正`, `叡知`).
- **Text evidence read completely:**
  - Both `snapshot.txt` and `inventory.json` files (common & mechanical), `rubric-01.txt`, `support-policy-01.txt`, `render-locations-01.txt`, `dictionary-index-01.txt`, `primary-01.txt`, `frozen-01.txt`, `quiz-supportMappings-01.txt`, `external-01.txt`, `source-record-01.txt` (lines 1–250).
  - All 12 new articles in full: `kanji/佑.md`, `kanji/倖.md`, `kanji/倭.md`, `kanji/偲.md`, `kanji/匡.md`, `kanji/叡.md` (`common-01.txt`, plus `kanji-匡.md` verified directly) and `words/倭人.md`, `words/偲ぶ.md`, `words/匡正.md`, `words/叡知.md`, `words/天佑.md`, `words/射倖心.md` (`common-02.txt`).
  - All 6 retained kanji articles in full (`reused-01.txt`: `kanji/人.md`, `kanji/天.md`, `kanji/射.md`, `kanji/心.md`, `kanji/正.md`, `kanji/知.md`) and exact retained diff (`changed-01.txt`).
  - All 127 complete dictionary families (`families-01.txt` through `families-05.txt`), plus targeted comparison-article checks (`comparison-10.txt`, `comparison-11.txt`, `comparison-21.txt`) and kanji-catalog check for `僥`.
- **Actual visual pixel exposure (11 images seen; all others NOT visually inspected):**
  - **Mobile full captures (7 seen):** `mobile-01.png` (`kanji/佑.md`, viewed pre-compaction), `mobile-04.png` (`kanji/偲.md`), `mobile-05.png` (`kanji/匡.md`), `mobile-06.png` (`kanji/叡.md`), `mobile-10.png` (`kanji/正.md`, retained), `mobile-13.png` (`words/偲ぶ.md`), `mobile-15.png` (`words/叡知.md`).
  - **Mobile unscaled left/middle/right table composites (3 seen):** `table-04.png` (`kanji/偲.md`), `table-05.png` (`kanji/匡.md`), `table-06.png` (`kanji/叡.md`).
  - **Desktop full captures (1 seen):** `desktop-05.png` (`kanji/匡.md`).
  - **Requested but NOT pixel-exposed due to the 10-image viewing cap (6 images):** `table-01.png`, `desktop-01.png`, `mobile-02.png`, `table-02.png`, `mobile-03.png`, `table-03.png`.
  - **Not requested / unviewed:** Remaining desktop captures (`desktop-00`, `02`–`04`, `06`–`17`), remaining mobile captures (`mobile-00`, `07`–`09`, `11`–`12`, `14`, `16`–`17`), remaining table composites (`table-00`, `07`–`11`), and individual left/middle/right position captures.

## Verdicts
- **Comprehensibility:** **NEEDS FIX** *(minor — no major/blocking comprehension failures, but 3 concrete minor readability/clarity defects affect phone learners across the new cards)*
- **Scoped coverage:** **CLEAN**
- **Correctness / Factual accuracy:** `UNASSIGNED`
- **Quiz safety / Distractor & exclusion validation:** `UNASSIGNED`
- **Mechanical / Schema / Links:** `UNASSIGNED`

## Findings

### F1 — Internal authoring/pipeline jargon leaks into learner-facing `Readings` tables
- **Severity:** Minor
- **Facet:** Comprehensibility
- **Locations:**
  - `kanji/倭.md:37,39` (`"this batch selects no word for it"`, `"Preserved from the frozen source. No suitable written example for this form was verified for this batch, so it is not a model spelling or a reading question."`)
  - `kanji/匡.md:41-43` (`"Preserved from the frozen source; no support word using this reading is selected here."`, `"The frozen inventory records this help/save reading. No suitable written example was verified for this batch, so it is not selected for practice."`, `"The frozen inventory records this put-right reading."`)
  - `kanji/叡.md:39` (`"Preserved from the frozen source. No suitable ordinary written example was verified for this batch, so this is not a model spelling or a reading question."`)
  - `kanji/偲.md:38` (`"Preserved from the frozen source; no word using this reading is selected here."`)
- **Learner impact:** An English-speaking learner studying flashcards on a phone does not know what `"this batch"`, `"the frozen inventory"`, `"the frozen source"`, or `"support word"` mean. These are internal content-pipeline terms rather than Japanese learning terms.
- **Remedy:** Replace pipeline jargon with plain learner-facing wording matching `kanji/佑.md:36` (e.g., `"Listed in reference dictionaries (KANJIDIC2), but no word using this reading is practiced on this card."`).
- **Evidence:** Direct text read in `common-01.txt` and `kanji-匡.md`; grep across all 139 comparison articles shows `"this batch"` appears in zero existing comparison articles (only in B204 new files and `content-contract-08.txt`).
- **Confidence:** High.

### F2 — Missing selective kana on N1/N2 comparison compounds in `kanji/匡.md`
- **Severity:** Minor
- **Facet:** Comprehensibility
- **Locations:** `kanji/匡.md:53-55` (`"Compare 匡正 with [矯正](../words/矯正.md) and [訂正](../words/訂正.md), not just their overlapping English glosses."`)
- **Learner impact:** For an N5-foundation learner, both `矯正` and `訂正` are unfamiliar compounds. Omitting kana hides the immediate practical point that `矯正` (`きょうせい`) is a direct homophone of `匡正` (`きょうせい`) while `訂正` (`ていせい`) has a different reading, forcing an extra tap on a phone to find out. (Compare `words/匡正.md`, which cleanly gives readings for `矯正`, `訂正`, and `修正`.)
- **Remedy:** Add selective kana: `Compare 匡正 with [矯正](../words/矯正.md) (きょうせい) and [訂正](../words/訂正.md) (ていせい)...`.
- **Evidence:** Direct read of `kanji-匡.md:53-55` and visual confirmation on `mobile-05.png` and `desktop-05.png`.
- **Confidence:** High.

### F3 — Narrow hard-wrapped Markdown prose (~55–65 chars) causes ragged orphan lines in GFM renders
- **Severity:** Minor *(renderer-dependent; affects GFM soft-break-as-`<br>` renders)*
- **Facet:** Comprehensibility
- **Locations:** Prose paragraphs and list items across all 12 new files (`kanji/佑.md`, `kanji/倖.md`, `kanji/倭.md`, `kanji/偲.md`, `kanji/匡.md`, `kanji/叡.md`, `words/倭人.md`, `words/偲ぶ.md`, `words/匡正.md`, `words/叡知.md`, `words/天佑.md`, `words/射倖心.md`).
- **Learner impact:** In the provided GitHub Markdown API renders (which convert single newlines to `<br>`), narrow mid-sentence wraps produce jagged lines with 1–2 word orphans on a 390px phone screen (e.g., `mobile-04.png`: `"be a person,\na place or something from the past. Memorial use\nis important, but"`; `mobile-13.png`: `"brings\naffection..."`; `mobile-15.png`: `"this spelling, not evidence that it is the most\nfrequent spelling."`) and chop lines at half-width on desktop (`desktop-05.png`). By contrast, retained `kanji/正.md` (`mobile-10.png`) uses unwrapped single-line paragraphs and flows cleanly across the full mobile width.
- **Remedy:** Unwrap prose paragraphs and bullet items to one line per paragraph/item (matching `kanji/正.md` and `words/知恵.md`) so both GFM-break and CommonMark renderers reflow naturally at any screen width.
- **Evidence:** Visually observed in pixels of `mobile-01.png`, `mobile-04.png`, `mobile-05.png`, `mobile-06.png`, `mobile-13.png`, `mobile-15.png`, `desktop-05.png`, contrasted against `mobile-10.png` (`kanji/正.md`). Note: if the production Android reader collapses single newlines (CommonMark), this will not manifest there, but unwrapping eliminates the defect across all renderers.
- **Confidence:** High (for the observed GFM preview renders; renderer-dependent for Android).

### Retained-card interactions & visual table reachability (verified clean within observed scope)
- **Retained diffs (`kanji/人.md`, `天.md`, `射.md`, `心.md`, `正.md`, `知.md`):** Each adds one clean, style-matched `## Common words` entry (preserving `射.md`'s hyphen style and `正.md`'s distinct gloss contrast between `矯正` "correction; straightening" and `匡正` "rectification; putting right").
- **Positional reading tables (observed):** `table-04.png` (`偲`), `table-05.png` (`匡`), `table-06.png` (`叡`) show clean left/middle/right horizontal scrolling with all 3 columns aligned and fully reachable at 390px mobile width; `desktop-05.png` (`匡`) fits all 3 columns cleanly without scrolling.

## Row-Specific Decisions on the Four Untagged Supports

All four evaluations apply `support-policy-01.txt`: tags on alternate spellings (`射幸心`, `英知`) do not transfer; no negative `ke_inf`/`misc` flags allowed; must use one KANJIDIC2 reading; all other kanji must already have cards or join this batch; prefer a word showing the kanji's main meaning; dictionary inclusion is not treated as proof of ordinary frequency.

1. **`天佑` (`てんゆう`, JMdict `1598520`, for `佑` `ユウ`) — APPROVE**
   - **Alternatives checked in 127 families:** No common-tagged `佑` spelling exists. `佑ける` (`1344410`) is marked `rK` (ineligible); `神佑` (`1884290`) is marked `rare`; `采女佑` (`2740340`) is archaic and uses a non-KANJIDIC2 reading (`しょう`); `佑助` (`1539010`, untagged) and `天佑神助` (`1440430`, untagged yojijukugo) are no better than `天佑`.
   - **Pedagogical/clarity assessment:** Clean 2-kanji compound using retained `天`, directly illustrates `佑`'s core `help; assist` meaning with KANJIDIC2 reading `ユウ`, has no negative dictionary marks, and the word article clearly discloses alternate spelling `天祐`, register ("religious or providential account"), and that dictionary inclusion does not establish frequency.

2. **`射倖心` (`しゃこうしん`, JMdict `1646370`, for `倖` `コウ`) — APPROVE**
   - **Alternatives checked in 127 families:** No common-tagged `倖` spelling exists (`射幸心`'s `news2`/`nf46` tags do not transfer). `倖せ` (`1594060`) is marked `rK` (ineligible); `僥倖` (`1564010`, untagged) uses `僥`, which has no kanji card in the catalog; `倖臣`/`恩倖` are archaic; `射倖` (`1664290`), `射倖契約` (`2848173`), and `薄倖` (`1608410`) are all untagged and narrower/less transparent for learners than `射倖心`.
   - **Pedagogical/clarity assessment:** Uses retained `射` and `心`, has no negative dictionary marks, directly reflects `倖`'s `unexpected good fortune` sense with `コウ`, has a clear concrete quiz title (`desire for a lucky win`), natural collocation examples (`あおる`, `抑える`), and explicitly notes `射幸心` is an alternate spelling without overclaiming frequency.

3. **`匡正` (`きょうせい`, JMdict `1235860`, for `匡` `キョウ`) — APPROVE**
   - **Alternatives checked in 127 families:** No common-tagged `匡` spelling exists. `匡体` (`1570260`) is `sK` (ineligible); `匡救` (`1618230`, untagged, "delivering from sin; succor") is narrower and more obscure.
   - **Pedagogical/clarity assessment:** Clean 2-kanji compound using retained `正`, no negative dictionary marks, directly teaches `匡`'s primary `correct` sense with `キョウ`, gives clear formal-register guidance and contrast against `矯正`/`訂正`/`修正`, and pairs an accessible gloss (`putting right`) with `rectification`.

4. **`叡知` (`えいち`, JMdict `1588680`, for `叡` `エイ`) — APPROVE**
   - **Alternatives checked in 127 families:** No preferred common-tagged (`news1`/`ichi1`/`spec1`/`gai1`) `叡` spelling exists (`英知`'s `news1`/`nf22` tags do not transfer). `比叡山` (`1483550`, `news2`/`nf32`) is a proper noun (Mt. Hiei) that does not teach `叡`'s `wise; discerning` meaning; `叡感`/`叡旨`/`叡聞に`/`叡覧`/`叡慮` are untagged imperial-only terms; `叡山菫` is a usually-kana plant name; `叡王` is an untagged shogi title.
   - **Pedagogical/clarity assessment:** Clean 2-kanji compound using retained `知`, no negative dictionary marks, directly illustrates `叡`'s core `wise; discerning` meaning with `エイ`, explicitly discloses `英知`/`叡智` without claiming frequency from the university tagline, and scopes out the specialized philosophical sense.

## Optional (non-blocking polish)
- `kanji/匡.md:32`: Add reading/brief gloss for `字通` (e.g., `The Japanese kanji dictionary 字通 (じつう)`).
- `words/偲ぶ.md:31`: Add kana for the conjugated forms `偲びます、偲んだ、偲ばない` (especially `しのんだ`, where `ぶ → んだ` can trip N5-foundation learners), matching `偲んで (しのんで)` on the next line.
- `kanji/倭.md:48`: Adding `(わじん)` after `和人` would make the homophone relationship explicit on the kanji card as well as the word card.

## Limits
- **Visual inspection cap:** Only 11 render images delivered pixels (`mobile-01`, `04`, `05`, `06`, `10`, `13`, `15`; `table-04`, `05`, `06`; `desktop-05`). Six requested renders (`table-01`, `desktop-01`, `mobile-02`, `table-02`, `mobile-03`, `table-03`) were blocked by the 10-image viewing limit, and the remaining desktop/mobile/table renders were not viewed. Visual layout and horizontal table reachability for `佑`, `倖`, `倭` tables and unviewed cards/desktop views are therefore **not** visually certified here.
- **Platform boundary:** Browser/GitHub Markdown API renders do not establish Android WebView/native rendering, physical-phone layout, CJK font fallback, or accessibility acceptance.
- **Role boundary:** Independent factual/dictionary verification beyond pedagogical coherence and full quiz-safety/distractor auditing are outside this assignment (`UNASSIGNED`).
