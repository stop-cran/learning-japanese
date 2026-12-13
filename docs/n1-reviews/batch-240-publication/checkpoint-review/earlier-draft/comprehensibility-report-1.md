Snapshot: packet b240-checkpoint-review-d40365ae84a7 (receipt commit d40365ae84a7ec9a5471701597e21306ff92a965)
Model: Gemini 4 Neon (gemini-4-neon)
Verdict: NEEDS FIX

## Findings

### 1. First-trial bullet 3: ambiguous cause for 竜 and 錯, and early undefined "attested readings"
- **Draft sentence (`01-draft.md:9`):** "In the N1-only trial, with these questions in the 1,202-card deck, the questions for the existing cards 竜 and 錯 offered one of their own attested readings as a wrong option in 16 and 8 of 128 draws, against 7 and 4 in the published 1,200-card deck; 錯's readings include シャク, the reading of 勺."
- **Problem:** Tacking `; 錯's readings include シャク, the reading of 勺.` onto the end of the 16/8 vs. 7/4 sentence reads as if 勺's シャク specifically caused 錯's increase while leaving 竜's larger jump (7 to 16) unexplained. The packet does not record which readings appeared in those 8 draws of 錯; it states that the screen reached 錯 because 錯's readings include シャク, and that both 竜 and 錯 had higher rates in the proposed N1-only arm when the new reading questions were present. In addition, "attested readings" appears here before it is defined in **Quiz limits** (`01-draft.md:40`).
- **Evidence:** `04-scope.json:1141`; `05-quiz-limits.json:868`, `1081–1104`.
- **Proposed rewording:** "In the N1-only trial with those questions in the 1,202-card deck, two existing cards checked as controls—竜 and 錯 (checked because 錯's readings include 勺's シャク)—offered one of their own dictionary-attested readings as a wrong option in 16 and 8 of 128 draws, up from 7 and 4 in the published 1,200-card deck."

### 2. `但`/`徒` note omits why withholding 只's reading question affects other cards' questions
- **Draft sentences (`01-draft.md:11`):** "The final cards withhold both reading questions. The 只 card also notes that the reading question for 但 (ただし) or 徒 (あだ) could otherwise offer 只's ただ as a wrong choice, although JMdict lists both as rare spellings of the word ただ."
- **Problem:** On a single reading, a reader who has not yet reached **Quiz limits** (`01-draft.md:40`) is not told why withholding 只's own reading question prevents ただ from appearing on 但 or 徒's question. The card itself (`kanji/只.md:48`) states the link directly ("so 只's readings are not offered as choices in other cards' reading questions either"). Also, "both reading questions" is slightly imprecise because the first trial gave 勺 one reading question and 只 two (on シ and kun ただ).
- **Evidence:** `05-quiz-limits.json:895–914`; `06-article-evidence.json:264`.
- **Proposed rewording:** "The final cards withhold reading questions on both kanji, so their readings are not offered as wrong choices in other cards' reading questions either. As the 只 card notes, the reading question for 但 (ただし) or 徒 (あだ) could otherwise offer 只's ただ as a wrong choice, although JMdict lists both as rare spellings of the word ただ."

### 3. `一勺` bullet overstates the `いち → いっ` rule compared with the card and the Review bullet
- **Draft sentence (`01-draft.md:16`):** "It shows 勺's シャク with the existing card 一, whose いち shortens to いっ before k, s, t and p sounds."
- **Problem:** Omitting "often" states the shortening as an exceptionless rule, which conflicts with the card itself (`Before k, s, t and p sounds, いち often shortens to いっ`) and with the Review bullet (`01-draft.md:32`) that explicitly notes the fix to "often happens".
- **Evidence:** `04-scope.json:840–843`; `06-article-evidence.json:125`.
- **Proposed rewording:** "It shows 勺's シャク with the existing card 一, whose いち often shortens to いっ before k, s, t and p sounds."

### 4. Typing-exercise paragraph: clipped `直ちに` clause and partial packet support for "not interchangeable"
- **Draft sentences (`01-draft.md:24`):** "直ちに (ただちに), もうすぐ and 今に (いまに) do not accept 只今, because each clue also shows something 只今 does not mean: 直ちに's a reasoning tag, もうすぐ's title “almost” and 今に's title “even now”. Each of the eight articles gives the reason and says that the two words are not interchangeable."
- **Problem:**
  1. "直ちに's a reasoning tag" is clipped and does not explain to a reader unfamiliar with the card why a `reasoning` tag rules out 只今 (it points to 直ちに's direct-consequence sense).
  2. **Packet support gap:** `06-article-evidence.json` quotes the "not interchangeable" sentence for six of the eight cards, but for `words/まもなく.md` it quotes only line 44 ending mid-sentence at a comma, and for `words/直.md` it quotes only line 39 without that sentence. Within `02`–`07`, the final sentence of `01-draft.md:24` is therefore not directly supported for `まもなく` and `直` (likely an excerpt-line cutoff in `06-article-evidence.json` rather than an error in the published cards).
- **Evidence:** `04-scope.json:1363`; `06-article-evidence.json:89`, `338–499` (specifically `473` and `495`).
- **Proposed rewording (first sentence):** "直ちに (ただちに), もうすぐ and 今に (いまに) do not accept 只今, because each clue also shows something 只今 does not mean: 直ちに's clue includes a “reasoning” tag (pointing to its direct-consequence sense), もうすぐ's title says “almost” and 今に's title says “even now”."

### 5. Unexplained `ろは` and bare "declarations" in Review / Quiz limits
- **Draft sentences (`01-draft.md:36`, `38`, `44`):**
  - Line 36: "The typing trial gained a check that removes only the eight new declarations, because the first comparison removed only the new words' own declarations, which they do not have, and so showed no effect; no article changed (consistency)."
  - Line 38: "the 只 card calls ろは colloquial rather than a joke"
  - Line 44: "With the eight new declarations, typing 只今 on each of the eight existing cards is an alternative answer, and typing ただいま is a kana-only answer matched to 只今; removing them turns exactly those sixteen grades wrong and changes none of the other 55 cases tried."
- **Problem:**
  1. `ろは` is mentioned with no gloss or context; a reader who has not opened `kanji/只.md` yet cannot tell what `ろは` refers to.
  2. "declarations" on lines 36 and 44 never says "typing-alternative declarations", forcing the reader to infer what kind of declarations were removed.
- **Evidence:** `04-scope.json:790–809`; `05-quiz-limits.json:1833–2042`; `06-article-evidence.json:231`.
- **Proposed rewordings:**
  - Line 36: "The typing trial gained a check that removes only the eight new typing-alternative declarations, because the first comparison removed only the new words' own declarations, which they do not have, and so showed no effect; no article changed (consistency)."
  - Line 38: "the 只 card calls the slang ろは (“free of charge”, from splitting 只 into ロ and ハ) colloquial rather than a joke"
  - Line 44: "With the eight new typing-alternative declarations, typing 只今 on each of the eight existing cards is an alternative answer, and typing ただいま is a kana-only answer (partial credit, matched to 只今); removing those declarations turns exactly those sixteen grades wrong and changes none of the other 55 cases tried."

### 6. Hand-off linter sentence could be misread as "only nine published cards"
- **Draft sentence (`01-draft.md:46`):** "The frozen hand-off linter still rejects the pictograph and compound structure tags on 勺 and 只, as it does on nine published cards, although the current content format allows them; the repository validator reports no errors."
- **Problem:** "as it does on nine published cards" can be read as saying only nine published cards have those tags. In `04-scope.json`, nine published cards were the control sample run alongside B240, out of 40 pictograph and 69 compound cards already published at the base.
- **Evidence:** `04-scope.json:1463–1492`.
- **Proposed rewording:** "The frozen hand-off linter still rejects the pictograph and compound structure tags on 勺 and 只, as it does on nine published control cards tested alongside them, although the current content format allows them; the repository validator reports no errors."

## Optional suggestions

1. **Split the long tail paragraph of **Review** (`01-draft.md:38`):** At ~295 words, it blends optional content suggestions and the verified Kanjipedia clause with three tooling/process notes (autopilot task-completion summaries, misbound capture, chat compaction). Breaking before "Each review pass asked for a single report..." makes both parts easier to scan.
2. **Link "untagged" back to "priority tag" (`01-draft.md:22`):** Lines 15–16 use "priority tag", while line 22 switches to "untagged". Phrasing the first occurrence as "without a priority tag" (e.g., "Sixteen have no priority tag, or are rare, irregular or search-only spellings...") keeps the terminology unified.
3. **Add readings for two rejected candidates (`01-draft.md:22`):** Giving readings for `只言` (ただごと / ただこと, in `04-scope.json:1084`) and `只今帰りました` (ただいまかえりました, in `06-article-evidence.json:58`) helps a learner reading the comment without opening the cards. (`勺水`'s reading is not in `02`–`07`.)
4. **Tighten "the other answers tried" (`01-draft.md:44`):** Saying "all other non-exact answers tried" avoids any momentary ambiguity after "each new word's reading typed in kana as a kana-only answer".

## Files and ranges read

All files read in full, in order, under `<writer-files>\b240-checkpoint-review-d40365ae84a7\`:
- `inventory.json` (lines 1–39, full)
- `01-draft.md` (lines 1–47, full)
- `02-delivery.json` (lines 1–42, full)
- `03-accounting.json` (lines 1–11, full)
- `04-scope.json` (lines 1–300, 301–600, 601–877 [truncated at 878], 878–1177, 1178–1477, 1478–1496; full)
- `05-quiz-limits.json` (lines 1–300, 301–600, 601–900, 901–1200, 1201–1500, 1501–1800, 1801–2100, 2101–2292; full)
- `06-article-evidence.json` (lines 1–300, 301–572; full)
- `07-remaining-grade.json` (lines 1–174, full)

## Limits

- Read-only review restricted to the eight files in packet `b240-checkpoint-review-d40365ae84a7`; no Git commands, repository files, CI logs, or external links were fetched or independently recomputed.
- As noted in Finding 4, `06-article-evidence.json` excerpts single lines from `words/まもなく.md` (line 44, truncated at a comma) and `words/直.md` (line 39), so the non-interchangeability sentence on those two cards could not be re-verified from this packet alone.
- Earlier B240 card review verdicts were not reopened.