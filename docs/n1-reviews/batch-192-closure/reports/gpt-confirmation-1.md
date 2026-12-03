## Post-fix confirmation

**Snapshot:** `d7d791421c229d36afeb7a09ccf8d4ae2c38cae6`  
**Parent:** `7f7be7b49fd1bedfcded94a8eab2bf07402a1dd4`  
**contentVersion:** `166e63903015e277`  
**Worktree:** clean; candidate is `HEAD`.  
**Serving model family:** not exposed in the available session metadata, so I can’t verify it.

**Checks:** `python tools/validate.py` passed with **0 errors**. `git diff --check` passed. I rebuilt the manifest in an isolated archive of the candidate: regenerated content had no line-level diff, and `contentVersion` matched.

### Quiz safety — original findings

All four findings are **resolved**. The relevant frontmatter exclusions are direct, and each target’s exclusion list matches its B192 ledger entry:

- **Words, moderate — 誉れ–名:** `words/誉れ.md:8` now excludes `名`. The word exclusion contract treats a declaration on either article as excluding the pair in both directions.
- **Words, moderate — 誠に–なんとも:** `words/誠に.md:8` now excludes `なんとも`, covering the overlapping positive “really/very” sense.
- **Words, minor — 許諾–免許:** `words/許諾.md:8` now excludes `免許`.
- **Kanji, moderate — 誠–衷 and 誠–懇:** `kanji/誠.md:14` lists `衷` and `懇` as separate exclusions. They remain two direct pairs, not a transitive inference.

These are content-level corrections; they do not establish exhaustive production reachability or Android runtime behavior.

### Navigation — original finding

All three findings are **resolved**. The links resolve to existing cards:

- `kanji/該.md:26` → `kanji/亥.md`
- `words/諮る.md:32` → `words/計る.md`
- `words/諮る.md:32` → `kanji/謀.md` (the correct target; there is no `words/謀る.md`)

### Changed-scope verdict

**Contained, with one small extra prose change.** The actual parent-to-candidate diff changes eight paths: the B192 ledger, B192-owned kanji/word articles, and the derived manifest. No support-card files were edited. The link edits are within the requested fixes, but the diff is **not strictly metadata-only**: `words/許諾.md:15` also adds the reading to “許諾を得る.” That is an in-scope explanatory phrase; I found no changed-scope regression.

**Changed-article verdicts:** The requested quiz-pair and navigation coverage is **CLEAN**. Broader linguistic correctness and comprehensibility are **UNVERIFIED**; this was a targeted confirmation, not a re-review of the batch.

**Limits:** The semantic witnesses were supplied/focused, not exhaustive. This confirmation does not claim full-pool frequency, exhaustive production reachability, or Android execution. The content-format contract also notes that older clients may ignore these exclusions. **Optional:** none.
