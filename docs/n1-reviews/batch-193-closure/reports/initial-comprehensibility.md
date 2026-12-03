Blind read-only review (Facet: English-speaking beginner comprehensibility & scoped coverage) — B193 snapshot `28c158bf2457baf879afb04a6f53503d4e0aa381`, contentVersion `d47dd53ed51de032`, base `63a3881fb55a0933c8b230e798312315832b8f43`.

### Findings

1. **`words/賄う.md` — Particle explanation contradicts the first example sentence**
   - **Passages:** `## Meaning` example 1 (`旅費は貯金で賄った。 (りょひはちょきんでまかなった。) — I covered the travel costs out of my savings.`) vs `## Distinctive meaning` (`In the first example, を marks the costs and で marks the source of funds. In the second, を marks the meals supplied.`).
   - **Impact:** High for beginners. Example 1 uses `は` (`旅費は`), not `を`. Beginners checking particle roles against the example directly above will be misled or confused about how `賄う` marks its object.
   - **Remedy:** Either change example 1 to `旅費を貯金で賄った。` (demonstrating `を…で` directly) or revise `## Distinctive meaning` to explain that `旅費は` topicalizes the costs (replacing `を`) while `で` marks the source of funds.
   - **Confidence:** High.
   - **Evidence:** Independent read of `common-03.txt` (`words/賄う.md`) and visual check of `b193-render-integrated/mobile-31.png`.

2. **`kanji/賓.md` — Unanchored forward reference to "the linked きゃく article" in Readings table**
   - **Passages:** `## Readings`, `まろうど` row (`The dictionary separately lists 賓 read まれびと; that is not the reading of the linked きゃく article.`) vs `## Notes`, bullet 2 (`[客](../words/客.md) (きゃく) can mean guest or customer.`).
   - **Impact:** Medium for beginners. No link exists in the `まろうど` row, and `きゃく` has not been introduced yet on the page; the wording reads like an internal editorial note ("linked きゃく article") rather than learner guidance.
   - **Remedy:** Link `[客](../words/客.md) (きゃく)` directly in the `まろうど` row (e.g., `...not the reading of [客](../words/客.md) (きゃく), guest or customer.`) or explicitly point to `客 (きゃく)` in Notes below.
   - **Confidence:** High.
   - **Evidence:** Independent read of `common-02.txt` (`kanji/賓.md`), `external-01.txt`, and `b193-render-integrated/desktop-contact-2.png`.

3. **`kanji/賦.md` — `賦る` listed under "Common words" without naming standard spelling `配る` inline**
   - **Passages:** `## Common words` (`- [賦る](../words/配る.md) くばる — distribute; hand out (rare spelling)`) vs `## Readings` (lists only `フ` and `ブ`) and `## Notes` bullet 3 (`[配る](../words/配る.md) (くばる) has a rare alternate spelling 賦る for distributing...`).
   - **Impact:** Low–medium for beginners. Seeing `賦る くばる` under a heading titled "Common words" when `くばる` is absent from the Readings table—and having the link land on `配る (くばる)`—creates brief confusion until the learner reaches Note 3.
   - **Remedy:** Clarify inline in the bullet, e.g. `- [賦る](../words/配る.md) くばる — distribute; hand out (rare spelling of 配る)`.
   - **Confidence:** Medium–high.
   - **Evidence:** Independent read of `common-02.txt` (`kanji/賦.md`), `primary-01.txt` (entry `1472990`), and `b193-render-integrated/desktop-19.png`.

### Optional Observations (non-blocking)

- **`words/配る.md` (`## How the kanji combine`, changed line):** `[賦る](../kanji/賦.md)` wraps the full verb including okurigana `る` in a link to the single-kanji page `../kanji/賦.md`. Linking `[賦](../kanji/賦.md)る` would match the convention elsewhere (`[配](../kanji/配.md)`), signaling that the destination is a kanji card rather than a separate word article.
- **Internal/editorial phrasing in source-only reading rows:** Phrases such as "Frozen reading notation" (`kanji/貞.md`), "The frozen entry has no dot" (`kanji/賓.md`), "The frozen source lists ブ" (`kanji/賦.md`), and "outside the standard-use table" (`kanji/譜.md`, `貫.md`, `賄.md`, `賓.md`, `賠.md`) are accurate and helpful in substance, but "frozen" is pipeline jargon for a beginner. Plain wording like "dictionary reading notation" / "reference dictionary" would be friendlier.
- **Narrow-viewport table scrolling (`390×844`):** On `mobile-11.png` (`kanji/貞.md`) and `mobile-17-right.png` (`kanji/賜.md`), long source-only explanations in the `Typical words` column require horizontal scrolling, during which the `Reading` and `Type` columns scroll out of view. All text wraps cleanly and is readable when scrolled, so this is standard GFM table behavior rather than a content defect.

### Assessment of Assigned Facets (Covered Articles)

- **Examples & readings:** Across the 22 new articles, examples are natural, concise, and consistently paired with full kana readings and clear English glosses (aside from Finding 1 in `words/賄う.md`). Long-vowel and voicing callouts (`かんつう`, `とおす` not `おう`, voiced `ぞ` in `かいぞく`, `げっぷ` ≠ `ブ`) are beginner-friendly.
- **Component & okurigana allocation:** Very strong overall. `kanji/貞.md` explicitly warns against copying KANJIDIC2's `ただし.い` dot boundary into `貞い`; `kanji/貫.md` and `words/貫き通す.md` cleanly explain `貫き` + `通す`; `kanji/賜.md` clearly separates `たまわ.る`, `たま.う`, and `たも.う`; `kanji/賠.md` warns not to split `咅` into two readings.
- **Source-only vs actionable practice:** Well separated via explicit `on/kun, source-only here` labels in the Readings tables, matching `quiz-readingDispositions-01.txt`.
- **Restrictive / rare spellings (`貞節`, `賦る`/`配る`, `賄う`):**
  - `words/貞節.md` (untagged JMdict `1435280`, row-specific exception): register ("in traditional moral language", not everyday honesty) and traditional gendered framing are handled clearly and non-prescriptively for beginners.
  - `賦る`/`配る`: both `kanji/賦.md` and `words/配る.md` accurately enforce the `stagk` restriction (`気を配る` belongs to `配る`, not `賦る`); see Finding 3 and optional link observation.
  - `words/賄う.md` & `kanji/賄.md`: both disclose the JMdict `uk` ("usually written using kana alone") note clearly.
- **Navigation & reused articles:** All 13 reused articles (`changed-01.txt`, `changed-02.txt`) add clean reciprocal links matching `quiz-requiredReciprocalPairs-01.txt` without disrupting existing explanations.

### Scoped Coverage & Unverified Facets

- **Inspected in full:** `snapshot.txt`, `common-01..03.txt` (22 new articles), `reused-01..03.txt` (13 reused articles), `changed-01..02.txt`, `source-record-01.txt`, `frozen-01.txt`, `primary-01.txt`, `external-01.txt`, `quiz-readingDispositions-01.txt`, `quiz-supportMappings-01.txt`, `quiz-requiredReciprocalPairs-01.txt`, `b193-packet-28c158bf2457/render-guide-01.txt`.
- **Visuals inspected:** `b193-render-integrated/desktop-11.png`, `mobile-11.png`, `desktop-19.png`, `mobile-31.png`, `desktop-contact-2.png`, `desktop-contact-3.png`, `desktop-contact-4.png`; `b193-scroll-integrated/mobile-11-right.png`, `mobile-17-right.png`.
- **UNVERIFIED:** `comparison-01..28.txt`, `families-01..06.txt`, `stroke-evidence-01.txt`, `pin-01.txt`, `inventory.json`, remaining `quiz-*.txt` audit files, `b193-semantic-28c158bf2457`, `desktop-contact-1.png`, `mobile-contact-1..4.png`, full-resolution renders for articles not listed above, native Android/device rendering, baseline link targets outside the 13 reused files, and native-speaker linguistic certification.