Snapshot: packet b236-checkpoint-review-8062488968de (receipt commit 8062488968de7ea3018da8b432e75f1843f90003)
Model: Gemini 4 Neon (gemini-4-neon)
Verdict: NEEDS FIX

## Findings

1. **Ambiguous "in either order" in word reading-question results**
   - **Draft sentence** (`01-draft.md`, line 15): "Each new word's reading question had four options in all 64 draws, in the full deck in either order and in a four-card pool."
   - **Problem**: A reader who did not watch the test harness can easily read "in either order" as question direction (kanji-to-reading vs. reading-to-kanji) rather than forward vs. reverse card order of the deck.
   - **Evidence**: `05-quiz-limits.json`, lines 513–516 (`"All": "the full deck"`, `"All-reversed": "the full deck in reverse order"`).
   - **Proposed rewording**: "Each new word's reading question had four options in all 64 draws, both in the full deck (tested in forward and reverse card order) and in a four-card pool."

2. **Missing links in why 靖 and 鞠 have no reading question**
   - **Draft sentences** (`01-draft.md`, line 7): "靖's common word, 靖国神社, reads 靖 as やす, which is not one of the card's readings, and the spelling 靖国 can be read either せいこく or やすくに. For 鞠, trial runs offered as wrong choices readings that dictionaries also give for 鞠, such as しらべる and つぐ, and the reading question for 球 offered まり, although JMdict lists 球 as an irregular spelling of まり. A correct answer could then be marked wrong."
   - **Problem**: Two causal links are left implicit: (a) for 靖, "not one of the card's readings" sounds like an authorial omission rather than a constraint of KANJIDIC2, and it is not stated that 靖国 is the only word for 靖's セイ reading; (b) for 鞠, the jump to 球's reading question only makes sense once the reader knows that selecting まり on 鞠 also lets other kanji cards draw まり as a wrong option (as `kanji/鞠.md` explicitly explains), and 球 is given without its reading/gloss (たま, "ball/sphere").
   - **Evidence**: `04-scope.json`, lines 343–356 and 1277; `06-article-evidence.json`, lines 66 (`words/靖国神社.md` line 26) and 264 (`kanji/鞠.md` line 49).
   - **Proposed rewording**: "靖's common word, 靖国神社, reads 靖 as やす, which KANJIDIC2 (the app's kanji-reading source) does not list; its only other attested reading with an example, セイ in 靖国, has no word card because 靖国 can be read either せいこく or やすくに. For 鞠, selecting a reading would both quiz 鞠 and put its reading into the wrong-option pool for other kanji: in trial runs, 鞠's own question offered as wrong choices readings that dictionaries also give for 鞠 (such as しらべる and つぐ), and the reading question for 球 (たま, “ball; sphere”) offered まり, even though JMdict lists 球 as an irregular spelling of まり. In both cases, a valid answer could be marked wrong."

3. **Unfamiliar Japanese examples lack readings (and brief glosses) for a learner**
   - **Draft sentences**:
     - `01-draft.md`, line 7: "Of the seventeen other readings on the five cards, seven are explained with examples for recognition only: おもねる for 阿 (阿る); カ and かすむ for 霞 (雲霞, 霞む); セイ for 靖 (靖国 read せいこく); キク and まり for 鞠 (鞠問 and 蹴鞠; 手鞠); and ジュ for 頌 (偈頌)."
     - `01-draft.md`, line 13: "The 靖国神社 article followed Mypedia in saying that 護国神社 were set up in each prefecture from 1939, which suggests new shrines; it now follows Digital Daijisen, which says that the 招魂社 founded around the country after the Meiji Restoration were renamed 護国神社 in 1939."
   - **Problem**: An English-speaking learner reading the issue comment cannot read or recognize rarer compounds such as 雲霞, 鞠問, 蹴鞠, 偈頌 (especially 偈), 護国神社, and 招魂社 without readings and brief glosses.
   - **Evidence**: `06-article-evidence.json`, lines 70 (`招魂社 (しょうこんしゃ)`, `護国神社 (ごこくじんじゃ)`), 185 (`雲霞 うんか`), 260 (`鞠問 きくもん`, `蹴鞠 しゅうきく`), 286 (`偈頌 (げじゅ)`).
   - **Proposed rewording**:
     - Line 7: "...: おもねる for 阿 (阿る, “flatter”); カ and かすむ for 霞 (雲霞 うんか, “clouds and haze”; 霞む, “grow hazy”); セイ for 靖 (靖国 read せいこく); キク and まり for 鞠 (鞠問 きくもん, “questioning about a crime”, and 蹴鞠 しゅうきく, “kemari”; 手鞠); and ジュ for 頌 (偈頌 げじゅ, “Buddhist verse”)."
     - Line 13: "The 靖国神社 article followed Mypedia in saying that 護国神社 (ごこくじんじゃ, “shrines honoring the war dead”) were set up in each prefecture from 1939, which suggests new shrines; it now follows Digital Daijisen, which says that the 招魂社 (しょうこんしゃ, shrines for the spirits of the war dead) founded around the country after the Meiji Restoration were renamed 護国神社 in 1939."

4. **Unexplained "thirteen" and orphaned link line**
   - **Draft sentence** (`01-draft.md`, line 9): "All thirteen kanji–word pairs link both ways."
   - **Problem**: Line 5 mentions five new kanji plus nine existing kanji (`鼻, 叫, 喚, 国, 神, 社, 手, 春`, and `毬`), so a reader who tries to count "thirteen" hits 14 unless it is clear that the thirteen are the component kanji–word pairs (5 new + 8 existing component kanji, excluding 毬's alternate-spelling link to 手鞠). Sitting as a lone line after the readings paragraph also separates it from the link summary in line 5.
   - **Evidence**: `04-scope.json`, lines 413–467 (`requiredReciprocalPairs`: 13 pairs); `06-article-evidence.json`, lines 96 and 392 (毬 ↔ 手鞠 alternate-spelling links).
   - **Proposed rewording**: Move into line 5 right after "and 毬 links to 手鞠": "All thirteen component kanji–word pairs link both ways (and 手鞠 also links back to 毬 as an alternate spelling)."

5. **Term "selected readings" used in Quiz limits without being introduced in Readings**
   - **Draft sentences**:
     - `01-draft.md`, line 7: "The kanji exercises practice ア for 阿, through 阿鼻叫喚; かすみ for 霞, through the word 霞; and ショウ for 頌, through 頌春."
     - `01-draft.md`, line 15: "In the larger pools (119 to 2,180 cards), the three selected readings formed a question in all 128 draws of each arm. A separate check gave each of the three selected readings four distinct options..."
   - **Problem**: Line 7 uses "practice", so when "the three selected readings" appears two paragraphs later in Quiz limits, the reader has to infer that "selected" is the technical label for ア, かすみ, and ショウ.
   - **Evidence**: `05-quiz-limits.json`, lines 1017–1021 (`readingSplit.selected`).
   - **Proposed rewording** (line 7): "The kanji reading exercises select three readings to quiz: ア for 阿, through 阿鼻叫喚; かすみ for 霞, through the word 霞; and ショウ for 頌, through 頌春."

6. **Abrupt transition on the 手鞠 closure-record correction**
   - **Draft sentence** (`01-draft.md`, line 15): "Each new word's reading question had four options in all 64 draws, in the full deck in either order and in a four-card pool. The closure record says that 手鞠's reading question draws from an undersized pool and showed two options, not four; that happened only in a deliberately undersized test pool of 手鞠 with カメラ and ホテル, where it offered てまり and でまり."
   - **Problem**: Starting the next sentence with "The closure record says..." makes it briefly sound like a contradiction of the sentence before it, rather than a deliberate correction of an overstatement in the closure record.
   - **Evidence**: `05-quiz-limits.json`, line 957 (`correction`); `04-scope.json`, line 1279 (`limits[4]`).
   - **Proposed rewording**: "One correction to the batch closure record, which says that 手鞠's reading question draws from an undersized pool and showed two options, not four: that happened only in a deliberately undersized test pool of 手鞠 with カメラ and ホテル, where it offered てまり and でまり."

7. **Minor details not explicitly stated in `02`–`06`**
   - **Draft sentences**:
     - `01-draft.md`, line 15: "The JVM trials and desktop/mobile browser previews do not establish native Android, font or handset acceptance."
     - `01-draft.md`, line 11: "The delivery receipts record GitHub's verification of the `stop-cran` signatures and unauthenticated download of the index and four packages."
   - **Problem**: (a) `04-scope.json` (line 1279) describes the renders only as "local Playwright captures in Microsoft Edge" and does not mention "desktop/mobile"; (b) `02-delivery.json` (lines 14–16, 34–36) records `unauthenticatedDownload: true`, `assetCount: 5`, and `indexSha256` under `packages`, without explicitly naming the other four assets as "packages".
   - **Evidence**: `04-scope.json`, line 1279; `02-delivery.json`, lines 14–16 and 34–36.
   - **Proposed rewording**:
     - Line 15: "These JVM-based quiz trials and local browser previews do not establish native Android, font or handset acceptance."
     - Line 11: "...and unauthenticated download of all five release assets (including the index)." (Or keep "four packages" if verified outside this packet.)

## Optional suggestions

- **Break up the four long paragraphs**: Lines 5 (231 words), 7 (214 words), 13 (295 words), and 15 (259 words) are dense walls of text. Bulleting the five new words in line 5 and splitting Quiz limits into two short paragraphs (kanji quiz trials vs. word quiz trials and scope limits) would make the comment much easier to scan on one reading.
- **Unpack insider review phrasing in line 13**: "because its packet held only matched terms; the writer later located all three in the hashed source captures, and the reviewers did not see these clauses" is clear enough once re-read, but plainer wording ("because its review packet held only short keyword matches rather than the full dictionary passages; the writer later located the full passages in the archived source captures, though the reviewers did not inspect them") is easier for someone who did not watch the batch.
- **Split the 66-word "other suggestions" sentence in line 13**: Breaking "Its other suggestions were not applied: ..." into two shorter sentences reduces nesting.
- **Add a brief reason for the 28,160 unavailable draws in line 15**: Adding "(too small to supply enough wrong options)" after "constructed one- and two-card test pools" immediately reassures the reader why 28,160 draws were unavailable.
- **Clarify `手鞠` kana-only grading in line 5**: If helpful, note that typing kana-only `てまり` is graded as kana-only rather than marked wrong (`05-quiz-limits.json`, lines 987–996).
- **Add readings for two remaining Japanese terms**: `明けましておめでとうございます` (line 5) and `雲の墓標` (くものぼひょう, line 13) could optionally carry readings, though `明けましておめでとうございます` is familiar to N1 learners.

## Files and ranges read

All files under `<writer-files>\b236-checkpoint-review-8062488968de\`, read in order with one `view` call per response (<=300 lines per call):
- `inventory.json`: lines 1–300 (full file)
- `01-draft.md`: lines 1–300 (full file, 15 lines; re-read once after context compaction to verify exact quotes and line numbers)
- `02-delivery.json`: lines 1–300 (full file, 42 lines)
- `03-accounting.json`: lines 1–300 (full file, 11 lines)
- `04-scope.json`: lines 1–300, 301–600, 601–900, 901–1200, 1201–1346 (full file)
- `05-quiz-limits.json`: lines 1–300, 301–600, 601–900, 901–1065 (full file)
- `06-article-evidence.json`: lines 1–300, 301–432 (full file)

## Limits

- Read-only review limited strictly to the seven files in packet `b236-checkpoint-review-8062488968de`; no Git history, live GitHub links, raw TSV/receipt files outside the packet, or external dictionary pages were fetched.
- Prior B236 card review verdicts were not reopened.
- Factual support checks were performed solely against `02-delivery.json` through `06-article-evidence.json`.