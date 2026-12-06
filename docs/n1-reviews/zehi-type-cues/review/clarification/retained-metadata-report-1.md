Addendum to the review of 99ac2eecf46bc3785924a96e3988ee57982fa4a1. This is a bounded clarification: the original report stands, the scope is not expanded and nothing was re-reviewed.

1. Correction about baseline.log
- I freshly read the exact archived blob at 99ac2ee: docs/n1-reviews/zehi-type-cues/evidence/baseline.log is blob 6a7bd76e7432fc0b1cbf1a956cb5905912ce60fd (1549 B).
- Line 41, numbered as in your note, is the complete FAIL message. It appears among the stdout rows, between the なぐる/殴る row (L39) and the うがい/漱 row (L42):
  `FAIL: missing Type-only hiragana cue for ぜひ/是非, ぜひとも/是非とも, ぜひとも/是非共`
- The message names exactly the three target rows whose hint column reads "-" at L33, L35 and L50. This is consistent with the red/green claim.
- My statement that the log "records only stdout" was wrong, so I withdraw the FAIL-line half of optional item 2.
- The numeric exit code (1) is not in this file and remains explicitly carried, not re-executed, evidence. Logging it is at most optional and stays parked, as you directed.
- No verdict changes.

2. Report vocabulary
- `.github/copilot-instructions.md:19` defines the verdicts as CLEAN, NEEDS FIX or UNVERIFIED. CLEAN means "no actionable defect established within the reviewed scope, not exhaustive correctness." REVIEW.md also applies CLEAN to consistency and quiz safety (L121, L138).
- Under that vocabulary, each per-card PASS means CLEAN. ぜひ and ぜひとも are each CLEAN for correctness, scoped coverage, comprehensibility and consistency/quiz safety, within the assigned two-card metadata-delta scope.
- No facet is NEEDS FIX or UNVERIFIED within that scope, and no consequential unresolved in-scope claim has been labeled CLEAN.
- None of the optional items is an actionable defect of this delta:
  - the manifest-binding note you are adding;
  - logging the exit code;
  - the title closeness and prompt uniqueness, which belong to unchanged titles, were not sampled, and are parked;
  - the hint-language wording, which follows the にわたって precedent.
- The stated limits are outside the reviewed scope and are not covered by CLEAN. They are: rendered Android, importer/Room, scheduler, device and older-app checks, exhaustive grading or prompt uniqueness, source accounting, and the issue #60 URLs.

Fresh evidence in this addendum is limited to the baseline.log blob read and the vocabulary lookup at 99ac2ee. Everything else is as in the original report.