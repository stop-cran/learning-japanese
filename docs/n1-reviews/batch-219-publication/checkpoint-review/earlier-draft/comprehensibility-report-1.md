B219 issue-#60 checkpoint review — comprehensibility and scoped coverage for draft `01-draft.md` (snapshot `4ebe262370b9b164f325a8d7c421dffc86140f5e`, content commit `d8cd85b11c5d6f15bda9a4281fcfa159c7a99cc0`), for an English-speaking project follower.

### Verdicts

- **Comprehensibility:** NEEDS FIX (2 low-severity clarity findings)
- **Scoped coverage:** NEEDS FIX (1 low-severity overstatement + 1 shared low-severity gap on `以来`)

Overall, the draft is concise, well-structured, and faithful to the cards and delivery/accounting records: all four accounting numbers, the three word glosses (`燎原の火`, `燦然`, `爾来`), the `玖`/`九` explanation, the delivery links/counts, and the PR #80 merge note match the published records accurately. Three small edits before posting will remove one slight overstatement and two non-specialist clarity snags.

### Findings

1. **Low — Overstatement relative to `04-scope.json` (`dei-protection`)**
   - **Line:** `01-draft.md:11`
   - **Claim:** `No defect remained open in that scope.`
   - **Evidence:** `04-scope.json` (`findings` → `dei-protection`) records `reviewerDisposition: "accepted, nonblocking bounded residual; the general defect remains unresolved"` and `residual: "Arbitrary sparse or custom pools containing 爾 and 泥 can still offer でい as wrong; no repair is claimed."` Saying "No defect remained open" sits in tension with the `泥`/`でい` disclosure four sentences later.
   - **Remedy:** Qualify to `No blocking defect remained open in that scope.` (or `No publication-blocking defect remained open in that scope.`).

2. **Low — Internal test jargon (`pool`, `stocked pools`) unclear to a non-specialist**
   - **Line:** `01-draft.md:11`
   - **Claim:** `In an artificial two-card pool with 泥, 爾's historical reading でい was offered as a wrong answer; the tested stocked pools did not offer it. An older 九+句 pool offers く in the same way.`
   - **Evidence:** A reader who is not a developer or Japanese specialist may not know that a "pool" is a multiple-choice reading-quiz deck, what "stocked pools" means (normal/populated decks such as Starter or N1), or why `でい` being "offered as a wrong answer" is notable (it is a real historical reading of `爾`, so marking it wrong in a multiple-choice question could confuse a learner).
   - **Remedy:** Rephrase in plain English, e.g.: `In a synthetic two-card reading quiz with 泥, 爾's historical reading でい appeared as a wrong multiple-choice option; the tested full and Starter decks did not show it. An existing two-card 九+句 deck shows く the same way.`

3. **Low — Unexplained exception for `以来` in the `爾来` Type paragraph**
   - **Line:** `01-draft.md:7`
   - **Claim:** `The 以来 prompt ("since; ever since") does not accept 爾来 either.`
   - **Evidence:** The preceding sentences explain *why* `以後` and `以降` accept `爾来` (their prompts cover "since then") and *why* `爾来` does not accept them (its prompt asks for that formal spelling). Stating that `"since; ever since"` does not accept `爾来` without a brief reason makes the boundary look arbitrary, even though `04-scope.json` (`irai-suffix-boundary`) gives a clear one: `以来`'s prompt carries a suffix cue for a form that attaches to a preceding event/point, which `爾来` does not do.
   - **Remedy:** Add a short clause, e.g.: `The 以来 prompt ("since; ever since") does not accept 爾来 either, because its prompt cues a suffix that attaches to a preceding point.`

### Specific Checks Confirmed

- **Card gloss alignment:**
  - `燎原の火 (りょうげんのひ, a fire sweeping across a plain, used for something that spreads unchecked)` matches `words/燎原の火.md` ("wildfire as an image of unchecked spread" / "Picture a fire racing across an open plain...").
  - `燦然 (さんぜん, radiantly brilliant)` matches `words/燦然.md`.
  - `爾来 (じらい, a formal "since then")` matches `words/爾来.md`.
  - `玖 can stand for 九 (nine) in a written sum of money, so it is taught in the existing 九 article rather than in a duplicate word.` matches `kanji/玖.md` ("In a sum of money, 玖 may stand for 九, nine.") and `words/九.md` ("On a financial document you may see 玖...").
- **`爾来` Type asymmetry:** The one-way rule (`以後`/`以降` accept `爾来`; `爾来` accepts neither) and the non-interchangeability caveat are clear on first read (aside from Finding 3 on `以来`).
- **Delivery & accounting accuracy:** All commit SHAs, CI run IDs, hash counts (`11,504` at `1fc7ba95a91a96e2`), Android importer counts (`2,110` kanji, `5,873` words, 0 problems), and accounting figures (`1,120 / 1,228`, `108` grade-9 remaining, `1,114` N1, `6` N2, 4 pre-existing + `妖`) match `02-delivery.json` and `03-accounting.json`.

### Optional Suggestions

1. **Line 5 (`search-only`, `priority tag`, `黒燿石`/`黒曜石`):** A non-specialist reader may appreciate a brief gloss for the JMdict terms and the word, e.g., `...lists the spelling 黒燿石 (obsidian) as a search-only variant, while the dictionary's common-word priority tag is on 黒曜石.`
2. **Line 11 (`The older lint`):** Changing `The older lint` to `The legacy linter` (or `The older lint script`) reads more naturally in English.
3. **Line 9 (`Android importer`):** Adding one word (`the Android core importer`) would mirror `02-delivery.json`'s scope boundary (core parser, not Room/device) even more tightly alongside line 11's `No handset or font coverage is claimed.`

### Sources Actually Read

- Frozen packet `b219-checkpoint-review-4ebe262370b9`: `01-draft.md`, `02-delivery.json`, `03-accounting.json`, `inventory.json`, `04-scope.json` (in full across lines 1–220, 221–440, 441–625).
- Published cards in `<worktree>`: `words/九.md`, `kanji/玖.md`, `words/燎原の火.md`, `words/燦然.md`, `words/爾来.md`.

### Limits

- Read-only review of the frozen checkpoint packet and the five checked cards above; GitHub URLs, CI runs, release assets, and the full `reconciliation.md` / `batch-219-progress.json` files were not fetched externally and were accepted as recorded in the packet.
- All tool calls were executed singly and serially; no edits, posts, or subagents were used.