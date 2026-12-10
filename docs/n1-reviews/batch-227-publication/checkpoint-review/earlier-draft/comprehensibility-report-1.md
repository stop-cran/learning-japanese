B227 public summary comment (#60) — pre-post comprehensibility review (wording review only; not authorization to post)

Draft reviewed: `01-draft.md` (SHA-256 `9e65511e53c07bba3e2c43f4491ac566b69d3f5a510b00b02a7569071702b3a6`)
Model: Gemini 4 Neon (`gemini-4-neon`)
Publication-wording verdict: **NEEDS FIX**

Overall, the draft is concise, accurate against `02-delivery.json`, `03-accounting.json`, and `04-scope.json`, well-scoped (no whole-project or native-Android overclaiming), and all Japanese forms, readings, and glosses read correctly. Two terse sentences in the **Review** and **Quiz limits** paragraphs rely on unstated review context and need brief clarification for an issue reader who did not see the review.

## Actionable findings

### 1. Unanchored “sparse pool” sentence in **Quiz limits** (Severity: Medium)
- **Exact draft quote:**
  > A sparse pool that cannot produce a question is not a successful draw.
- **Impact:** A reader who did not see the review packet has no context for what “sparse pool” refers to, whether unavailable draws actually occurred in this run, or whether the three new B227 kanji were affected (in `04-scope.json`, the three new readings had full 64/64 four-option draws in both the N1-only and N1-and-easier pools, while the 31,744 unavailable draws occurred across sparse arms of the broader 750-arm replay). As written, the sentence feels orphaned and could be misread as an unexplained failure on the new cards.
- **Proposed replacement wording:**
  > In the broader multi-pool replay, sparse arms that lacked enough cards to form a four-option question produced 31,744 unavailable draws; those are counted as unavailable, not as passes. (The three new kanji readings had full 64/64 four-option draws in both the N1-only and N1-and-easier pools.)

### 2. Ambiguous “grades” wording in **Review** (Severity: Low)
- **Exact draft quote:**
  > The revised cue changed the prompt, not the grades.
- **Impact:** In a kanji authoring thread where “grade” also means school/name-use kanji grade (e.g., Grade 9), “not the grades” is terse and momentarily ambiguous to a reader who did not see the Type-runner output. The intended point is that adding the spelling cue changed only the prompt shown to the learner, not how answers are graded (e.g., `緋色` remains exact, `ひいろ` kana-only, and `緋` wrong).
- **Proposed replacement wording:**
  > The revised cue changed only the prompt shown to the learner, not how answers are graded.

## Optional non-blocking notes
- **Reading for `鳥が飛翔する`**: Adding `(とりがひしょうする)` after `鳥が飛翔する` would make the example self-contained for all readers, though `飛翔 (ひしょう)` is glossed immediately before and `鳥` is elementary.
- **“retained N2” / “name-use”**: Clear for readers following issue #60; `1,143 + 6 = 1,149` and `1,149 + 79 = 1,228` reconcile cleanly with `03-accounting.json`.
- **Scope and limits**: Accounting, delivery hashes/links, review scope (six new articles in full; changed passages on `玉`, `色`, `飛`), and the non-Android/device caveat are all stated cleanly without overclaiming.

## Exact read extent and denials
- Folder: `<writer-files>\b227-checkpoint-review-ac603c8ff928\`
- `01-draft.md`: read in full (single `view`).
- `02-delivery.json`: read in full (single `view`).
- `03-accounting.json`: read in full (single `view`).
- `04-scope.json`: read in full across three `view_range` chunks: lines `1–250`, `251–500`, and `501–665` (`[501, -1]`).
- Denials: None.