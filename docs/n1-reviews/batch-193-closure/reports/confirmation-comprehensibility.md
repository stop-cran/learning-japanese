Post-fix confirmation (Facet: English-speaking beginner comprehensibility & scoped coverage) — B193 revision `8ba3a1ad64cc448acb7ff63fc13d269ecc00b712`, contentVersion `f37430c9f0b03a67`.

### Finding Status

1. **`words/賄う.md` (particle contradiction in `## Distinctive meaning`) — RESOLVED**
   - Checked `learner.diff` and `b193-render-confirmation/mobile-31.png`: now reads `In 旅費は貯金で賄った, は makes the travel costs the topic: they are what the speaker covered. 貯金で tells you how: out of savings. In the dormitory example, 食事を names what the dormitory provides: meals.` Accurately matches both examples and is clear for beginners.

2. **`kanji/賓.md` (unanchored "linked きゃく article" in `まろうど` row) — RESOLVED**
   - Checked `learner.diff` and `b193-scroll-confirmation/mobile-16-right.png`: now reads `賓 (まろうど) means a guest or visitor from afar; 客 and 客人 are other spellings. The dictionary also records 賓 read まれびと. For the word pronounced きゃく, “guest; customer,” see [客](../words/客.md).` Direct inline link and clear phrasing.

3. **`kanji/賦.md` (`賦る` in `## Common words` without naming `配る` inline) — RESOLVED**
   - Checked `learner.diff` and `b193-render-confirmation/desktop-19.png`: now reads `- [賦る](../words/配る.md) くばる — distribute; hand out (rare spelling of 配る)`.

### Delta Regression Check

- No regressions found in the five changed learner articles in `learner.diff`:
  - `kanji/節.md`: updated `## Notes` bullet clearly explains `貞節 (ていせつ)` (`[貞](貞.md)` テイ + `節` セツ, "holding to a principle, not a season").
  - `words/貫き通す.md`: frontmatter `quiz_exclusions` adds `保つ`; no learner-facing prose change.
- Non-blocking optional observations from the initial report (`words/配る.md` link span `[賦る]` vs `[賦]る`, "frozen" phrasing in source-only rows, narrow-table horizontal scroll) remain unchanged as expected.

### Inspected vs Unverified Limits

- **Inspected:** `b193-confirm-8ba3a1ad64cc/overview.txt`, `learner.diff`, `b193-render-confirmation/mobile-31.png`, `b193-render-confirmation/desktop-19.png`, `b193-scroll-confirmation/mobile-16-right.png`.
- **UNVERIFIED:** `destinations.txt`, non-learner files (`manifest.json`, `docs/n1-sources/*`), rendered captures for `kanji/節.md` and `words/貫き通す.md`, full-corpus quiz execution, and native Android/device rendering.