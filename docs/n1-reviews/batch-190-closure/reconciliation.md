# B190 review reconciliation

**Snapshot:** reviewed runtime `c825cd88c7d78d6e56ef4ccf05e4580426278c5a`,
from initial `b5c7955c2f3854b0449bcbd9271ca4828701a323`, serial correctness replay
`af2c3fe9dc57730b08cd7c3941ae2d50ce0c1c33`, and residual candidate
`e8b355ee61730be9ef1af81db607f602fa595bfa`. Accepted base:
`d6e1c4d7de940ce1088e31ed6c13880c8dacb6a8`. Pre-closure HEAD
`8645767c66d5218b01244d8e67dc7f2a07d43fd1` adds only the two routing-guidance
documents after c825; its runtime and batch source blobs are unchanged.

**Scope:** ten new kanji, eighteen new words, and the B190 passages in fourteen
reused articles. Correctness: `claude-sonnet-5.5`; consistency/quiz safety:
`gpt-6.2-sol`; comprehensibility: `grok-4.7`. Each includes scoped coverage.
Original CLI request, dispatch and response identities are retained; App selected
and response identities were independently checked in execution records. No
separate App dispatch identity is inferred.

## Verdicts

CLEAN means no actionable defect established within this bounded editorial scope,
not exhaustive correctness. Each name in a row receives its row's three verdicts.
The source-only qualifications below remain explicit.

| Articles | Correctness | Scoped coverage | Comprehensibility |
|---|---|---|---|
| New kanji: 藩, 藻, 虐, 虜, 虞, 蛮, 衡, 衰, 衷, 褐 | CLEAN | CLEAN | CLEAN |
| New words: 均衡, 平衡, 恐れ, 折衷, 捕虜, 海藻, 藩, 藩主, 藻, 虐げる, 虐待, 虜, 蛮勇, 衰える, 衰退, 衷心, 褐色, 野蛮 | CLEAN | CLEAN | CLEAN |
| Reused B190 changes: 主, 勇, 均, 平, 待, 心, 恐, 折, 捕, 海, 色, 退, 野, いじめる | CLEAN | CLEAN | CLEAN |

Consistency/quiz safety is also CLEAN within the inspected source, fixtures and
metadata scope. Native behavior and arbitrary pools remain UNVERIFIED. 諸侯,
しぼむ and 紺 were comparison evidence, not additional authored-card counts.

## Findings and dispositions

| Finding | Disposition and evidence |
|---|---|
| Minor correctness/attribution: 褐's カチ classification, `kanji/褐.md:44` | **Resolved.** The short recorded Kanjipedia observation classifies カチ as go-on. The revised note names that classification, without a frequency claim or new practice key. Claude's full serial replay accepts it; this is supplied source evidence, not a fresh reviewer fetch. |
| Minor attribution: the 衷心 model, `words/衷心.md:17` and its following attribution | **Resolved.** The corrected observation records the short source model supporting 衷心より同情する. The language was not disputed; the evidential omission was. The original observation and correction remain distinguishable. |
| 藩 formation and chronology, including the later minor residual at `kanji/藩.md:45` | **Resolved.** The body separates 艸 plus phonetic 潘 from the separately listed enclosure sense. The residual sentence no longer asserts an enclosure-to-domain chronology or calls the historical domain sense modern. Claude's four-file e8 confirmation closes the residual after its full af2 replay. |
| Moderate meaning ambiguity: `words/藩主.md:8`, 藩主 / 諸侯 | **Resolved.** Direct exclusion preserves both labels and the source-backed feudal-lord overlap. The original/corrected corpus proof covers both target directions and full/partial pools; the companion comparison does not imply unrestricted substitution. |
| Moderate meaning ambiguity: `words/衰える.md:8`, 衰える / しぼむ | **Resolved.** The direct guard retains the attested withering overlap without claiming balloon deflation for 衰える. Both target directions and partial-pool underfilling are covered by the retained port. |
| Minor proposed coverage defect: 虜 とりく and seven 虞 verbal rows | **Withdrawn as a format defect; written lexical uses remain UNVERIFIED.** The complete existing contract permits qualified source-only explanations for frozen metadata. The rows explicitly lack verified examples and are not practiced. Other spellings are not borrowed as attestations. No metadata was removed and no policy exception or example was invented. GPT's complete e8 confirmation records this ruling. |
| Minor comprehensibility: `kanji/虞.md:31,54`, repetitive rows and wrong directional pointer | **Resolved.** The introduction and shortened rows distinguish lookup information from practice; Notes now points to the rows in the table. Grok's full App confirmation closes both parts. |
| Minor comprehensibility: `words/平衡.md:24`, unexplained street/command analogy | **Resolved.** The replacement explains how the related meanings reinforce a balanced state. Grok confirms the corrected passage without relying on the denied jisho search. |
| Meaning ambiguity identified in the e8 confirmation: `words/褐色.md:8`, 褐色 / 紺 | **Resolved.** The initial JP-to-EN question shows the written word, not an inline かっしょく cue. Reading help can be available on request; that does not disambiguate the initial prompt. JMdict 2723690 also permits the same spelling for dark indigo, making the deep-blue label a plausible competing interpretation. The c825 header adds 紺; the fresh App correctness and quiz-safety confirmations accept the direct guard. |
| Optional allocation clarification: `kanji/虐.md:40,44`, 虐める | **Resolved as an optional improvement.** The recognition note explicitly assigns いじ to 虐 and leaves める in kana, without changing frozen or practiced readings. |

Confidence is high for the observed text, direct-pair and contract dispositions.
The source observations retain the retrieval limitations below. Severity describes
learning impact, not model confidence or a finding quota. No actionable defect or
consequential unsupported teaching claim remains in this scope.

The c825 delta preserves all body prose. Its two directional full-pool hit counts
change from 55/50 to 0/0; partial-pool counts change from 100/100 to 0/0.
Each pool's 400 total draws combines both directions and both snapshots; 400 is
not a per-direction denominator. The four-word partial pool leaves two distractors
instead of restoring the forbidden choice. This is a meaning-only Python port,
not native Android execution or an all-pool guarantee.

## Review continuity and retained corrections

The initial reviews were blind and shared all 28 new articles. Claude's first
pass used up to three concurrent tools and remains noncompliant. Its subsequent
22-payload af2 review is a full serial correctness replay, not a diff-only repair;
the four-payload e8 check closes its remaining 藩 sentence. GPT's complete e8 pass
returned all 75 assigned payloads and raised the later 褐色/紺 question.

On the owner's requested Desktop App route, fresh visible children read the
existing packet in place. Claude and GPT each covered the eight-file c825 packet
plus the exact indigo entry, two source-observation ranges and 紺. Grok additionally
read its own original report and all 23 common e8 confirmation payloads, covering
all 42 articles and 177 supplied families. Its first external-evidence return was
truncated; the later range completes it. Delivered-text comparison verifies the
union, rather than assuming an attempted read was complete.

App audit totals: Claude 13 views / 19 response records; GPT 12 / 14; Grok 37 / 39.
Every App response has at most one tool request, and the observed tool intervals
do not overlap. The children were finished and archived serially. They are
replacement confirmations, not resumed original CLI reviewers. A successful
five-line probe alone was not counted as a review. No approval dialog appeared in
that probe, so the approval UI is not certified.

Original reports are preserved verbatim. Claude's first App report's PASS labels,
line counts and draw-denominator wording are superseded by its revised report.
The initial Claude report's "28 new word articles" is corrected by its replay:
there are ten kanji and eighteen words. GPT's App report cites the 褐色 header at
line 7; the repository header is at line 8, as cited here. These reporting corrections
do not rewrite the originals. Failed CLI reads and the interactive
model-unavailable launch are retained separately and are not review approvals.
The older access audit covers one attempt only, not the entire access history.

The owner explicitly approved normal repository archival after review closed.
These archival copies were not used to bypass a denied read; originals remain in
place. Raw session transcripts and private runtime instructions are not published.
Execution-log hashes are capture-time evidence, not a promise that a later archive
event cannot append to the local log.

## Optional

The remaining suggestions are nonblocking: a place-plus-藩 example, a 褐色 noun
example, extra おそれ construction/register contrasts, fuller gloss/collocation or
footer coverage, less contributor-oriented "frozen" wording, and an explicit
same-reading cue on 心. No finding quota or general model ranking is inferred from
these facet-separated reviews.

## Limits and publication boundary

- The eight specifically disputed written uses remain unverified and unpracticed;
  qualified lookup coverage is not lexical attestation.
- Kanjipedia formation and model-clause observations are supplied author evidence.
  Denied reviewer fetches for 蛮勇/衰 and jisho, and the failed 虞美人草 page, are
  not successful independent verification.
- Raw legacy lint remains **40 errors / 53 warnings**: base 26/55, reused candidate
  26/52, plus fourteen obsolete-schema diagnostics and one verified alternate-array
  warning. The current validator is separate. The conservative サイ diagnostic
  remains raw; the deficit-aware reconciliation covers 26 named pools only.
- Current pre-closure checks pass content validation, batch audit, manifest freshness
  and indexed-package limits. All **10,880** committed runtime hashes were checked;
  packages include **10,881** files with the manifest. Relative to base, runtime
  membership has 38 additions, 14 modifications and no removals.
- Accounting is still **918/1,228 published** until actual delivery. Ten reviewed
  but unpublished additions would make 928; 300 others have not started.
- Exact-SHA CI, public package verification and the immutable GitHub ZIP are separate
  publication gates. No native-speaker, native Android or phone acceptance is claimed.
  Existing rare-glyph work remains in `stop-cran/kanji-cards-android#147`, after N1.
