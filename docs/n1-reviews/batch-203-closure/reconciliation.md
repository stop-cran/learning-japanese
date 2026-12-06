# B203 review reconciliation

Snapshot: initial `4dceeea9541e674633d5a7419694160651a6a6b7`, revised learner
snapshot `fa83f731a870bb959707f7cd64e4b54c7b8a69bf`, final code snapshot
`d4454ffa0fe3c8132d6715cc60cba7795e955569`; accepted/selection base
`32498175e80dfa17a5c3846d5a3c058bcd053bcd`. Content version
`b088cf159de0befb`. The code follow-up changes no learner or runtime bytes.
This closure is not a publication receipt.

Scope: five new kanji (亮、伊、伍、伶、伽), four new words (亮察、伊、伶人、伽藍),
and B203 edits to retained kanji 五、人、察、藍 and word 五. New files were reviewed
in full; retained files were read in full but judged only on the changes and
relevant contradictions. The separate code follow-up covers the two audit
modules, their focused tests and the six-line documentation clarification.

The original blind reviewers and their original-reviewer confirmations used
the following observed response and usage models, not merely launch labels:

| Facet | Actual model | Initial / confirmation / code-follow-up responses |
|---|---|---|
| Correctness and scoped coverage | Claude Opus 5.5 | 51 / 14 / not assigned |
| Consistency, quiz safety and scoped coverage | GPT-6.2 Sol | 86 / 27 / 16 |
| Comprehensibility and scoped coverage | Gemini 4 Neon | 67 / 30 / not assigned |

Usage counts match these response counts. No distinct backend dispatch-model
field was exposed. Exact reports, receipts, usage supplements and delivery
corrections are retained; hashes establish custody, not comprehension.

Verdicts: **correctness CLEAN; consistency/quiz safety CLEAN;
comprehensibility CLEAN; scoped coverage CLEAN** for each of the 14 articles
within its assigned scope. The four code/documentation paths are CLEAN for
consistency and scoped coverage after the original consistency reviewer's
follow-up. CLEAN means no established actionable issue remains in that scope,
not universal correctness or device certification. In particular, 伍's reading
verdict is limited to the supported complete-content routes described below.
`acceptance.json` retains the separate per-file verdicts and precise scopes.

## Findings and reconciliation

| Finding | Original severity / facet | Disposition and evidence |
|---|---|---|
| 五's newly taught 伍 alias could be graded Wrong by the unspecified Type prompt (`words/五.md:4-10,20-26`) | Moderate; quiz safety | **Resolved.** Line 9 adds `Use the ordinary numeral kanji.` only to Type. The same compiled source/JAR fails the missing-caption assertions before the cue and passes afterward for both resource-prefix captions; the shared choice hint stays `number`. Grading itself remains 五 Exact, 伍 and 5 Wrong, ご KanaOnly. No duplicate identity or level change. High confidence within the extracted/source-traced boundary. |
| 亮察's transitive construction was left implicit (`words/亮察.md:16-25`) | Minor; coverage | **Resolved.** Lines 27-34 explain を/する using the headed Daijisen example under its actual 了察 spelling, with kana, translation, dash explanation and a non-attestation disclaimer for 亮. The original correctness reviewer freshly checked that entry; the other facets confirmed the revision. The two original examples remain explicitly metalinguistic. High confidence in the bounded construction and attribution, not contemporary spelling frequency. |
| `afterDrawable: false` confused four-choice loss with no question | Minor; evidence consistency | **Resolved.** The corrected port distinguishes a still-available three-choice question from an unavailable four-choice format. Both states use 2,800 partial and 2,800 full draws. The guard-removed before state is a counterfactual, not accepted main. Native output prints the actual three-choice labels. |
| 伍's additional family keys and reduced-pool reachability | UNVERIFIED residual; quiz safety | **Resolved on supported complete-content routes.** Both い and いつ are conservatively inventoried without changing frozen ゴ/いつつ. Production passes the full stack option pool, not only due cards; Starter/padding preserves its providers. 休 and 何 plus every native 供 branch fill the three curated wrong slots. All 16 branch fixtures and 1,472 sampled draws pass. Raw analytical `reading_options` still exits 1 with one い HIT. The reduced 伍+伊 counterexample really yields ご/い and is retained; no arbitrary/manual damaged-pool guarantee is made. |
| Unqualified runtime count | Minor; accounting consistency | **Resolved.** The ledger distinguishes 10,204 `manifest.files`, 11,272 runtime hash mappings, 11,273 package files including manifest, and 11,280 exported regular files. Four package counts sum to 11,273. Local candidates do not advance official delivery. |
| Unexplained "undotted" metadata wording (`kanji/亮.md:38`) | Minor; comprehensibility | **Resolved.** Removed the jargon while preserving the explicit あき/らか allocation, frozen reading and recognition-only restriction. Original reviewers confirmed the change. |
| Missing antecedent for name-use classification (`kanji/伽.md:68-69`) | Minor; comprehensibility | **Resolved.** The visible note now names KANJIDIC2's jinmeiyō classification before distinguishing it from personal-name vocabulary. Original reviewers confirmed the change. |
| YAML-equivalent cue changes bypassed a separate decision (`tools/audit_n1_batch.py`) | Moderate; code consistency and coverage | **Resolved.** Raw declaration tuples compare even without a cue decision, so `5`/`05` and `true`/`yes` cannot collapse. Exact passage reconstruction, explicit before/after/reason binding and other metadata equality remain. The original reviewer freshly reproduced rejection and exact-decision acceptance. |
| Embedded `---` and lone punctuation were rejected/truncated (`tools/audit_n1_pilot.py:46-72`) | Minor; code consistency and coverage | **Resolved.** A shared line-boundary header reader removes the raw cue before YAML and serves both reuse checking and ordinary metadata reads. `Use X---Y.`, `-` and `?` survive with later fields intact. Canonical word delimiter suffixes and inherited nonword behavior remain. The controlled parent-code run has 42 tests / 11 expected subtest failures; current 42 and full 507 pass, as do the validator and actual B203 audit. Metadata matches across all 7,828 current cards. |

The initial correctness report established no actionable linguistic finding.
The initial consistency, comprehensibility and later code reports are retained
unchanged, including their original NEEDS FIX and UNVERIFIED verdicts. The
confirmations and this reconciliation are additive, not replacement reports.

## Process and evidence qualifications

Reviewers did not run concurrently. All initial consistency/comprehensibility
and all follow-up tool calls were serial. The initial correctness reviewer did
issue one pair of overlapping reads, contrary to its initial claim; its scope
statement also understated one read. That original report and exception record
remain intact. The same reviewer explicitly corrected both statements and
reread the two affected contracts completely and serially in confirmation.
This remedy does not rewrite the initial exception as a fully serial run.

The conservative view-only receipts initially miss some shell deliveries.
Additive exact-output receipts bind the initial snapshot, the revised common
sample and the code packet to their returned text. Two code-packet trailing
blank lines were trimmed before shell footers; all substantive lines were
delivered, but those blank lines are not claimed delivered. Inventory checks
alone are not credited as reading.

The comprehension reviewer reported immediate serial inspection of 39 initial
and 14 revised browser captures. Matching requests/hashes are verified, but are
not independent proof of pixel exposure; the original observations and
history-retention limitations remain qualified. The writer's revised
observations separately cover four articles at both widths, both table ends
and four unscaled tiles. None is Android, physical-phone or font acceptance.
The separate historical 411-article candidate's visual limits are unchanged.

All native/port/render reports retain their actual execution-head fields,
including dirty or absent HEAD labels. Current input hashes bind them to the
reviewed runtime; they are not described as newly run at the later signed
commit. The final Python checks ran before the code commit, on its exact
changed-file bytes. Unchanged `validate.py` was a CRLF checkout of its LF blob;
both hashes and normalized equality are recorded rather than byte identity.

Default Windows `git archive` changed manifest newline bytes. The failed packet
attempt is preserved, and process-only `core.autocrlf=false` supplied exact Git
bytes. These are local signed-archive/package checks, not a public GitHub ZIP
receipt. The four changed audit/documentation files already had CRLF in Git;
they retain it and have no trailing spaces/tabs. A process-only `cr-at-eol`
whitespace check passes without changing persistent Git configuration.

## Optional

Unapplied nonblocking suggestions include the extra "help" gloss for 亮,
more explicit older 伊 wording, ateji/rare flags alongside longer Italy
spellings, a 楽人 source citation, adding 伽藍 to retained 藍's source-only
reading row, and a language-neutral cue preference. Fresh Daijisen evidence
supports がくにん. The EN edition intentionally remains English.

GFM hard-break wrapping, a narrow-screen キ/ャ wrap, source-internal phrasing,
inline longer Italy spellings and an extra 亮察 register note remain optional.
No expansion was added merely to prolong review or force agreement.

## Limits and publication boundary

`reading_options=1` and `lint=1` remain raw diagnostic results, not green gates.
The conservative い HIT has no sampled PROBLEM. Lint has 13 errors / 20 warnings
versus the exact base's 3 / 20; ten added legacy phonetic disagreements are
permitted by the current sourced format, while the three inherited errors
remain inherited. Metadata scan exit 0 still prints 17 whole-run and ten
substring signals; it is not semantic certification.

Finite modeled/native draws do not guarantee arbitrary future or damaged
pools. Extracted JVM witnesses use disclosed stand-ins, not Room/Compose or an
installed app. There is no native-speaker, physical-phone, rare-font, touch or
assistive-technology certification. Android issue 147 remains separate.

At this closure, official delivery is still **1,038/1,228 frozen additions**:
1,032 N1 and six preserved N2 placements, with 190 name-use rows remaining.
Five reviewed candidates await publication. Signed fast-forward publication,
verification of every outgoing GitHub signature, exact-SHA CI, immutable ZIP
and anonymous indexed-package delivery must precede the publication receipt
and the next authoring work. The five-word composition maintenance is next at
that safe boundary, before another name-use batch.
