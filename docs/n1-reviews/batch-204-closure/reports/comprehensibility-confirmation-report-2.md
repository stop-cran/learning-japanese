# B204 Original-Reviewer Confirmation — Comprehensibility & Learning Value

## Snapshot
- **Revised candidate commit:** `0633ae36089d0a86b6a6ca195966d195c9daff58`
- **Content version:** `53ee7b2312be6034`
- **Base / selection base:** `46ef1be9ba5f64e828dbd90c276537193a7894f1` (live `main` `455662043a617ef047ef35e0768751acd1770fbe` not inspected; reviewed only the frozen `0633ae36089d` packet)
- **Initial review snapshot:** `33545cd8713e21c077d80b8c9db8cc82700bb4ff` (`5026189a7eeb2065`)
- **Verified inventory SHA256 hashes:**
  - `b204-packet-0633ae36089d\inventory.json`: `eff001857987d16b934f4f67bf14a62355a94d5257139dd7b5b7d5b81f0afcfb` (verified match)
  - `b204-confirmation-0633ae36089d\inventory.json`: `37326e0d7aa7a630b78d21aacda4ea69918068a45d2f3858fd0aec2a43ce6b6a` (verified match)

## Scope (Fresh vs Carried Evidence)
- **Assigned facets:** Comprehensibility; Scoped coverage; row-specific support clarity/usefulness decisions (`天佑`, `射倖心`, `匡正`, `叡知`). Other facets remain `UNASSIGNED`.
- **Fresh reads in this confirmation pass:**
  - Verified SHA256 of both `inventory.json` files and read both `snapshot.txt` files.
  - Complete exact revision diff: `review-diff-01.txt` through `review-diff-04.txt`.
  - Complete current texts of all 12 new articles (`b204-packet-0633ae36089d\common-01.txt`, `common-02.txt`) and all 6 retained kanji articles (`reused-01.txt`; unchanged since initial review).
  - Supplement policy and support-alternative evidence: `owner-tag-policy-01.txt`, `support-alternative-index-01.txt`, `support-alternative-families-01.txt` (complete JMdict entries `1483550` 比叡山, `1539010` 佑助, `1618230` 匡救, `2427880` 偲ばれる), `hiei-current-hypothesis-report-01.txt`, `hiei-current-hypothesis-stdout-01.txt`, `hiei-private-fixture-01.txt`, `hiei-nikkoku-observation-01.txt`, and `render-locations-01.txt`.
- **Carried forward from initial blind review (`33545cd8713e`) without full reread:** `rubric-01.txt`, `support-policy-01.txt`, `frozen-01.txt`, `primary-01.txt`, `quiz-supportMappings-01.txt`, `external-01.txt`, `source-record-01.txt` (lines 1–250), remaining 123 of 127 JMdict families (`families-01..05.txt`), targeted comparison checks (`comparison-10/11/21`), catalog check for `僥`, and `changed-01.txt`.

## Verdicts
- **Comprehensibility:** **CLEAN**
- **Scoped coverage:** **CLEAN**
- **Correctness / Factual accuracy:** `UNASSIGNED`
- **Quiz safety / Distractor & exclusion validation:** `UNASSIGNED`
- **Mechanical / Schema / Links:** `UNASSIGNED`

## Disposition of Original Findings & Optional Notes
- **F1 (Minor, Comprehensibility — internal pipeline jargon in `Readings` tables of `kanji/倭.md`, `kanji/偲.md`, `kanji/匡.md`, `kanji/叡.md`):** **RESOLVED**. All occurrences of `"this batch"`, `"the frozen source"`, `"the frozen inventory"`, and `"support word"` were replaced with plain learner-facing phrasing (`"Listed by KANJIDIC2..."`, `"no word using this reading is practiced on this card"`, `"This card does not teach a written example or use it in reading questions"`). Verified in `review-diff-01/02`, `common-01.txt`, and rendered pixels of `mobile-03/04/05/06`, `desktop-05`, and `table-05`.
- **F2 (Minor, Comprehensibility — missing selective kana on `矯正`/`訂正` in `kanji/匡.md`):** **RESOLVED**. `kanji/匡.md` now reads `Compare 匡正 with [矯正](../words/矯正.md) (きょうせい) and [訂正](../words/訂正.md) (ていせい), not just their overlapping English glosses.` Verified in `review-diff-02`, `common-01.txt`, `mobile-05.png`, and `desktop-05.png`.
- **F3 (Minor, Comprehensibility — narrow hard-wrapped Markdown prose causing ragged orphan lines in GFM renders across all 12 new articles):** **RESOLVED**. Prose paragraphs and list items across all 12 new articles were unwrapped to one line per paragraph/item (`review-diff-01..04`, `common-01/02.txt`), and clean full-width reflow was visually confirmed on all 8 revised full-page captures (`mobile-03/04/05/06/13/16`, `desktop-05/13`).
- **Optional notes implemented:**
  - `kanji/匡.md`: `The dictionary 字通` → `The kanji dictionary 字通` (clearer; reading `(じつう)` remains optional).
  - `words/偲ぶ.md`: Conjugation kana added (`偲びます (しのびます), 偲んだ (しのんだ) and 偲ばない (しのばない)`), verified in text and `mobile-13.png`/`desktop-13.png`.
  - `kanji/倭.md`: `和人 (わじん)` reading added, verified in text and `mobile-03.png`.
- **Other diff edits checked for learner clarity / regressions:**
  - `kanji/匡.md` `工` → `斤` in `[匠](匠.md)`: clear visual look-alike note, no regression.
  - Direct kanji quiz guards (`匡`: `+整`; `叡`: `+眼, 弁, 帝`) and removed word guards (`天佑`: `-幸運, 運`): YAML-only changes with no learner-facing prose regression (`words/天佑.md` prose still clearly distinguishes `幸運`). Quiz-safety adequacy remains `UNASSIGNED`.

## Reassessment of the Four Untagged Supports (with Explicit Premise Correction)
**Explicit premise correction:** My initial `叡知` decision wrongly stated that `比叡山`'s `news2` tag did not qualify and treated proper-name status / weaker semantic transparency as disqualifying. Under `owner-tag-policy-01.txt` (issue #60 comment `7112026459`), JMdict `news2` and `spec2` **do** qualify, `比叡山` (`1483550`) genuinely owns `<ke_pri>news2</ke_pri><ke_pri>nf32</ke_pri>`, both `比` and `山` already exist, and proper-name status or weaker semantic transparency is **not** a categorical disqualification. Likewise, `助` and `救` already exist as cards (`support-alternative-index-01.txt`), so `佑助` (`1539010`) and `匡救` (`1618230`) are not missing constituents.

1. **`天佑` (`てんゆう`, JMdict `1598520`, for `佑` `ユウ`) — APPROVE**
   - Exact written-element tags: `天佑` is untagged (no `佑` written element owns `news1/2`, `ichi1`, `spec1/2`, `gai1`).
   - Alternatives: `佑ける` (`1344410`, `rK`, ineligible), `神佑` (`1884290`, `rare`), `采女佑` (`2740340`, archaic, non-KANJIDIC2 reading), `佑助` (`1539010`, untagged; `助` exists), `天佑神助` (`1440430`, untagged yojijukugo). Between untagged `天佑` and untagged `佑助`, `天佑` uses retained `天`, clearly shows `佑`'s `help; assist` sense (`ユウ`), has no negative flags, and gives clear register, alternate-spelling (`天祐`), and non-frequency guidance.
2. **`射倖心` (`しゃこうしん`, JMdict `1646370`, for `倖` `コウ`) — APPROVE**
   - Exact written-element tags: `射倖心` is untagged (`射幸心`'s `news2`/`nf46` do not transfer; no `倖` written element owns a qualifying tag).
   - Alternatives: `倖せ` (`1594060`, `rK`, ineligible), `僥倖` (`1564010`, untagged; `僥` absent from catalog), `倖臣`/`恩倖` (archaic), `射倖`/`射倖契約`/`薄倖` (all untagged, narrower/less transparent). `射倖心` uses retained `射` and `心`, directly illustrates `倖`'s `unexpected good fortune` sense (`コウ`), has a concrete quiz title and natural collocations, and clearly discloses `射幸心` without claiming frequency.
3. **`匡正` (`きょうせい`, JMdict `1235860`, for `匡` `キョウ`) — APPROVE**
   - Exact written-element tags: `匡正` is untagged (no `匡` written element owns a qualifying tag).
   - Alternatives: `匡体` (`1570260`, `sK`, ineligible), `匡救` (`1618230`, untagged; `救` exists, narrower "delivering from sin; succor"). Between untagged `匡正` and untagged `匡救`, `匡正` uses retained `正`, directly illustrates `匡`'s primary `correct` sense (`キョウ`), has no negative flags, and clearly teaches formal register and contrasts (`矯正`/`訂正`/`修正`).
4. **`叡知` (`えいち`, JMdict `1588680`, for `叡` `エイ`) — APPROVE** *(based on the demonstrated alternative-specific quiz-reading blocker on `比叡山`, not a proper-name/policy waiver)*
   - Exact written-element tags: `叡知` is untagged (`英知`'s `news1`/`nf22` do not transfer). Under current policy, `比叡山` (`1483550`) **does** own qualifying `news2`/`nf32`, and `比`/`山` exist.
   - Alternative-specific blocker on `比叡山`: The supplied Nikkoku observation (`hiei-nikkoku-observation-01.txt`, `精選版 日本国語大辞典`, heading `ひえい‐ざん【比叡山】`, clause `「ひえいさん」とも` — specifically from Nikkoku, not adjacent Digital Daijisen or the pinned JMdict primary) attests `ひえいさん`. In the source-sliced `ReadingOptions` JVM replay on this committed corpus (`hiei-current-hypothesis-report-01.txt` / `stdout-01.txt`, 5800 candidate words excluding `叡知` plus private fixture `words/比叡山.md`), `ReadingOptions.build` offers `ひえいさん` as a wrong option 50/64 times in the full pool and 64/64 times in the small pool (114/128 total; JVM source-slice replay, not a device run).
   - Pedagogical/clarity assessment: With `比叡山` blocked by that concrete alternate-reading quiz defect (and remaining `叡` entries untagged imperial terms, shogi title `叡王`, or usually-kana plant `叡山菫`), `叡知` uses retained `知`, has no negative marks, directly illustrates `叡`'s `wise; discerning` sense (`エイ`), and clearly discloses `英知`/`叡智` without overclaiming frequency.

## New Actionable Regressions
None found within Comprehensibility or Scoped Coverage.

## Optional Notes
- `kanji/匡.md`: Adding `(じつう)` after `字通` remains a harmless optional polish, not a defect.

## Actual Visual Exposure
- **Fresh revised captures actually seen (all 9 requested images delivered pixels; contentVersion `53ee7b2312be6034`, `b204-review-v1-render` & `b204-review-v1-table-edges`):**
  - Mobile full captures (6): `mobile-03.png` (`kanji/倭.md`), `mobile-04.png` (`kanji/偲.md`), `mobile-05.png` (`kanji/匡.md`), `mobile-06.png` (`kanji/叡.md`), `mobile-13.png` (`words/偲ぶ.md`), `mobile-16.png` (`words/天佑.md`).
  - Desktop full captures (2): `desktop-05.png` (`kanji/匡.md`), `desktop-13.png` (`words/偲ぶ.md`).
  - Unscaled left/middle/right table composite (1): `table-05.png` (`kanji/匡.md`) — all 3 columns aligned and fully reachable horizontally at 390px.
- **Not visually inspected on revised snapshot:** Remaining 28 full captures (`mobile-00..02`, `07..12`, `14..15`, `17`; `desktop-00..04`, `06..12`, `14..17`), remaining 11 table composites (`table-00..04`, `06..11`), and all 36 individual position captures.
- **Historical initial-review visual record (`5026189a7eeb2065`):** 11 seen / 6 requested-but-blocked remain historical only and are not counted as revised views.

## Limits
- **Bounded visual sample:** Only the 9 revised images listed above were pixel-exposed; visual layout of the unviewed revised captures is not visually certified here.
- **Renderer/platform boundary:** Captures are browser/GitHub Markdown API renders with local CSS, not Android WebView/native UI, physical-phone, CJK font fallback, or accessibility acceptance.
- **Evidence boundary:** The Nikkoku `比叡山` reading note is a supplied author observation, not my own fresh web retrieval; the `ReadingOptions` result is a source-sliced JVM replay, not an installed-app/device run.
- **Scope boundary:** Correctness, quiz safety, and mechanical/schema/link facets are `UNASSIGNED`; live `main` integration (`455662043a617ef047ef35e0768751acd1770fbe`) is out of scope.

*(Report also delivered to coordinating session `6dd1a118-a06c-4937-9d2f-e1a66c7271cb`.)*