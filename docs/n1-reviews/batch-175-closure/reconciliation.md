# B175 review reconciliation

Initial snapshot: `5aa25308b8f16e25c5e719fcb3f166ffd3d8f49c`.
Confirmed correction: `194355689b35709ee854fb4a2f0fa1d80bc52114`.
The corrections below are implemented and confirmed by the original reviewers.
No actionable defect or consequential unresolved claim remains in their
assigned, bounded scopes. Publication and its exact delivery receipts are
separate from this review closure.

## Scope and evidence

Three fresh, blind reviews covered the same twenty new articles and the
changed passages in fifteen reused articles. Correctness: Claude Sonnet 5.5;
consistency and quiz safety: GPT-6.2 Sol; comprehensibility: Grok 4.7. Each
assignment included scoped coverage. Request, dispatch and response models
agree in all three retained traces; all twenty shared articles were returned
completely to every reviewer. The processes ran serially, with one tool call
per response. Their 56, 159 and 61 responses are execution counts, not quality
scores.

The three original sessions then confirmed the correction serially, with
10, 28 and 9 responses respectively. All thirteen semantically changed
articles, the actual semantic diff and supplemental source evidence were
returned completely to each. The consistency reviewer additionally read
all 23 confirmation files. Unchanged articles retain the initial verdicts;
the confirmation did not freshly reread all twenty articles.

The initial packet contains 107 complete pinned dictionary families. Three
complete families listing 時 were subsequently extracted and read, bringing
the correction packet to 110. The actual existing 時 article is とき,
JMdict 1315840, senses 1-2; the separate suffix families are not substituted.
The author's precise public-source rechecks are retained in
`author/supplemental-evidence.json`. Reviewer fetch failures remain explicit:
the author's access is not relabeled as independent reviewer access.

## Findings and dispositions

| Observation | Disposition and evidence |
| --- | --- |
| 暫定's unsupported `suru-verb` tag, independently raised by correctness and consistency | **Resolved.** Removed the tag and made the introduction nominal. JMdict 1304450 lists noun/adj-no; the actual Daijisen entry does not establish 暫定する. Existing 暫定的な/に examples remain. The tag affects option scoring, so target, reverse and bounded partial-pool checks were repeated and confirmed. |
| Normally-kana wording on 是 and 非 | **Resolved.** Removed the unsupported frequency claim, retaining the recognized spellings and existing kana-headed articles. **Withdrawn** for `words/ぜひとも.md`: that article states its own spelling choice, not a frequency rule. The correctness reviewer explicitly accepted this withdrawal. No rare-spelling qualifications on これ/この/ここ were removed. |
| 朱印 visitor-seal use could not be freshly fetched by the correctness reviewer | **Resolved on supplied evidence.** The author's actual Daijisen sense-1 visitor subentry supports shrine/temple seals, accompanying writing and 御朱印. The citation distinguishes this evidence from JMdict's single general red-seal sense; the reviewer confirmed that boundary without claiming a fresh fetch. This was an access gap, not an established incorrect use. |
| 暁/時 meaning-choice ambiguity | **Resolved.** Added a direct exclusion and a qualified comparison link. Their displayed occasion gloss overlaps in the sentence-free quiz; the construction is not an unrestricted substitute for 時. Both directions and controlled partial pools were checked and confirmed. No transitive exclusion clique was added. |
| Stale constituent summaries on 司 and 素 | **Resolved.** The Notes now account for 御曹司 and 素朴. Existing metadata, source readings, levels and practice curation are unchanged. |
| Unlinked 是 recognition rows | **Resolved.** Added the existing これ/この/ここ article links. Rare spellings remain recognition-only; 是の retains its visible の. No practice key or kana metadata was changed. |
| ぜひとも's attributed English gloss differs from the selected pin | **Resolved.** Replaced the attribution with the pin's “at all costs,” preserving the courteous-invitation and context-dependent insistence guidance. This does not claim that no historical dictionary version ever contained the older wording. |
| 軍曹 historical ordering was unverified by the comprehensibility reviewer | **Resolved on supplied evidence.** Actual Daijisen sense 1 explicitly places the former-army rank below 曹長 and above 伍長. The reviewer confirmed the qualified historical explanation; the separate ritsuryo sense and later aggregated material were not used. |

These are localized, minor teaching/consistency defects or bounded evidence
gaps. None establishes a new reading-allocation defect. Shared observations
include 暫定's tag and the optional 曹司 citation; different report labels do
not make them separate discoveries. The assignments cover different facets
and are not a model benchmark.

## Optional changes and retained choices

The 不朽 example now has a researcher as its subject; the old inanimate subject
was not declared universally ungrammatical. 軍曹's current-JSDF warning is
more precise and cites the actual Ministry of Defense rank table. 御曹司 now
cites the already-inspected 曹司 family 1400370, senses 1-2. 朱's note explains
the distinct あか/あけ records without the editor-facing “frozen inventory”
phrase. 結晶 adds a short が-marked crystallization example without shifting
the existing second-example references.

Additional outside-table readings, a new imperial quotation, and a table
redesign remain **optional**, not missing requirements. Frozen readings and
the narrow historical 朕 proposal are preserved. The bounded outcome use on
暁 remains a teaching focus, not a claim that every possible dictionary use
has been exhausted. No phone readability test is claimed.

The confirmation's suggestion to replace 不朽's broad “artistic or historical
value” wording with an explicit reference to scientific value remains
**optional**. The researcher example shows a lasting contribution, and the
opening definition is not restricted to art or history. The reviewer
established no learning error. Other optional suggestions, including more
御朱印 emphasis and 暫定の practice, remain outside this bounded correction.

## Mechanical scope

The author-stage reverse proofs reproduced and corrected the 朴/ハク and
候・姓/そう collisions before the initial review. The optional auditor
`reusedDistractorChanges` contract permits only recorded look-alike changes;
all other metadata remains protected. The initial reviewer inspected its
source, tests and actual diff. All 488 tool tests passed again on the signed
correction; this is not linguistic approval.

The draft had unnecessarily normalized three CRLF base blobs to LF. Their
baseline endings are restored, with normalized content unchanged, to remove
unrelated whole-file churn. Existing source-file attributes and whitespace
rules are unchanged; the publication check already uses `cr-at-eol`. The
established archive-only attributes preserve the review packet's raw bytes.

The full retained lint still reports eleven pre-existing reading-row errors
and forty-one pre-existing warnings, plus two explicitly explained kana-reuse
warnings. The old reading-options superset still flags 朴/ハク despite filled
curated slots in the exact tested pools. The original incorrectly scoped
N1-only check on retained N2/N3 cards is preserved, alongside the corrected
new-member-only run. No level was changed to satisfy that checker.

## Limits

All proofs retain their pool, inventory, approximation and sampling limits.
Newly sampled wrong labels need not be newly reachable: apart from 覚悟
entering 暫定's modeled tier, the reported new samples remain in the previous
modeled tiers. The actual 覚悟 card concerns mental readiness, not a provisional
arrangement. Source inspection, static audits and archived hashes do not
establish native-speaker, phone, Android or arbitrary-pool acceptance.
The pre-existing Android rare-glyph issue remains separate.

The original reports are preserved verbatim. Two phrases in Grok's
confirmation need qualification against its trace: “End-of-line-only diff”
does not describe the supplied semantic diff, which changes thirteen
articles and merely ignores end-of-line whitespace; and the trace records
one denied Daijisen fetch, not a separate Ministry of Defense fetch. Both
pages' substantive rechecks remain author evidence, not fresh reviewer
inspection. These reporting imprecisions do not alter the returned passages
or the stated bounded findings.
