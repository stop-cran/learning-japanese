**Snapshot:** Candidate `d7d791421c229d36afeb7a09ccf8d4ae2c38cae6` (parent `7f7be7b49fd1bedfcded94a8eab2bf07402a1dd4`); `contentVersion` `166e63903015e277` as supplied. Candidate matches `HEAD`; working tree is clean.

**Scope:** Compared the parent-to-candidate change in `words/許諾.md` and read its complete revised passage with the neighboring examples. Other changed files in the commit were not reviewed. The target file’s diff also adds `免許` to `quiz_exclusions`; quiz safety was not assessed. Serving model family is not exposed here, so I can’t verify it; no reviewers were delegated.

**Verdicts**
- **Correctness—requested reading only: CLEAN.** In `許諾を得る`, 得る is naturally read **える**; `きょだくをえる` is correct and idiomatic for “obtain permission/consent.” The alternative reading `うる` does not make this collocation ambiguous in ordinary use.
- **Scoped coverage: CLEAN.** The line retains the useful obtain/grant contrast without adding unnecessary explanation.
- **Comprehensibility: CLEAN.** The inline kana appears at the first occurrence and removes the reading ambiguity before the example. The neighboring past-tense example remains consistent.
- Broader correctness, cross-file consistency, quiz safety, and native-phone acceptance were not evaluated.

**Finding:** Original **Minor / comprehensibility** finding at `words/許諾.md:15` is **resolved** by the applied change. No remaining finding in scope.

**Optional:** None.

**Limits:** This was a bounded confirmation of the original finding and changed passage, not certification of the batch, a full article correctness review, or a device-based phone-layout check.
