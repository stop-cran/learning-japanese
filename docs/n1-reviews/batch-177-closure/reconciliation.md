# B177 review reconciliation

Initial snapshot: `dc3e6fc52425675cde4a7d0988366d3dfa035d3a`.
Base: `ca64fc0165745e9fd963a64349a2b67b19624573`.
Corrections are drafted; original-reviewer confirmation is pending.

## Scope and evidence

The shared sample comprises ten new kanji cards, eight new word articles and
ten reused-article deltas. Claude Sonnet 5.5 reviewed correctness and scoped
coverage; GPT-6.2 Sol reviewed consistency/quiz safety and scoped coverage;
Grok 4.7 reviewed comprehensibility and scoped coverage. All eighteen complete
new articles returned to each reviewer, and actual request/dispatch/response
families match. These transport observations do not prove comprehension.

Reviewer processes were serial. Claude and GPT used one tool call per response.
Grok's initial response at `2026-12-01T18:09:54.615Z` issued two simultaneous
reads of the same `kanji-沼.md` file. Its strict trace failed. The original
report and failed trace remain intact; a serial confirmation cannot erase
that initial deviation.

The reviewers' public fetches were denied. GPT also made eight denied local
reads using incorrect out-of-packet paths, not the actual packet paths:
four word-option shards, the lint and exposure gates, and two inherited port
extracts. Those bytes were not initially returned. Confirmation will supply
the proper in-packet paths without broadening permissions. Author fresh
source checks are separately attributed in `author/supplemental-evidence.json`.

## Findings and dispositions before confirmation

| Observation | Evidence-based disposition |
|---|---|
| Claude/Grok: 欺く comparison lacks a concrete Japanese phrase | Resolved in the draft with Daijisen sense 2's short moonlight phrase, its expanded headword, kana, translation and noun/benchmark explanation. The original Aを欺くB formula already supplied a structural pattern; the missing concrete illustration was the useful finding. |
| Grok: passive に in 欺く unexplained | Resolved in the draft by naming appearances as the source of deception and contrasting passive に with the active patient's を. |
| Claude: 沿's kana allocation wording | Clarified that 沿 writes そ and the following kana is う. The initial text did not establish a false allocation; this is a localized clarity improvement. |
| Claude: 沿う sense 3 only hinted at | Resolved in the draft with an expectations example and its noun-modifying structure; all three cited senses now have explicit explanation. |
| Claude/Grok: 江's standalone register and long-river antecedent | Clarified 長江 as the whole word with two senses. Added the archaic flag specifically for standalone 江/こう (2229860), not for the character's river meaning or every コウ compound. Kanjipedia supports the unqualified character meaning. |
| Grok: 江 lacks a readable inlet example | The original Notes already gave 江 (え), inlet/bay. Moved this attested noun to the opening for visibility; no need to invent or require an additional compound. |
| Grok: 没 reads like authoring instructions | Resolved in the draft with shorter learner-facing rows, explicit recognition-only scope, ordinary modern spellings, and no proposed 没れる/没む/没い headwords. The literal source-only marker remains because the current auditor requires it; its meaning is explained. |
| Grok: 没's death gloss lacks a readable word | Added the already-inspected 没/ぼつ and 没する/ぼっする lexical uses. No new selected practice reading or support exception. |
| Claude: 没 supplementary citations | Added 1521960 and 2013080 for traceability. Kanjipedia already supported the character senses; this was not an unsupported meaning. |
| GPT: missing 日の出 link | Resolved in the draft; the complete 1463790 family was added and inspected, making 121 adopted families. |
| GPT: 55 warning count should be 51 | Withdrawn by author reconciliation: actual arrays contain 59 baseline warnings minus four removed metadata warnings = 55 retained. The two qualified new spelling-reuse warnings are separate, giving 57 printed warnings. The original snapshot count was correct. Confirmation must reconcile the report's arithmetic. |
| All: external alternatives/wording not freshly fetched by reviewers | Author re-fetched actual Daijisen headings for 水槽/みずぶね, 日没/にちもつ, 欺く, 約款, 沼 and 沿う, plus Kanjipedia 江. Named observations and one short cited clause are retained; they are not relabeled as independent reviewer fetches. |

Other wider inventories, extra example sentences, repeated readings in
unchanged constituent cards and general terminology polish remain **optional**.
No finding quota or exhaustive word-coverage requirement was introduced.

## Contribution boundaries

The concrete 欺く comparison and 江 register concerns overlap Claude and Grok,
including their tentative and optional observations. Grok additionally
identified the passive-particle explanation, 没's author-oriented presentation
and its missing death example. Claude supplied the 沿 allocation clarification,
沿う expectations coverage and 没 citation improvement. GPT supplied the
日の出 navigation defect; its warning-count criticism is unsupported.
The three reviewers all retained external-access limits. Their disjoint facets
do not support ranking models. Claude's unassessed 欺/惑 gloss observation was
not a demonstrated reachable quiz defect; arbitrary future pools remain outside
the modeled guarantee.

## Mechanical evidence and limits

No runtime front matter, practice key, exclusion, stroke file, reused passage or
stable identity changes in these six prose corrections. Meaning and reading
models must remain equal to the initial evidence, apart from the bound snapshot.
The author-stage spelling-mapping field and 沼 distractor corrections preceded
the initial review and are preserved separately with their failed checks.

Four old reading-row omissions on 約/職, 55 retained old lint warnings, two
qualified spelling-reuse warnings, 31 quiz-note warnings and five latent
nondrawable kanji-reading collisions remain explicit. Named source rechecks and
bounded ports do not establish native-speaker, phone or Android acceptance.
The independent confirmations and final integration/publication receipts remain
pending.

The initial byte-equality preflight failed before committing. Its inspected
delta was diagnostic, not quiz metadata: 沈む moved from Notes to the reading
table, adding one note-location warning; the newly explained 没する produced a
substring observation for 没す (2410480), not another whole-word citation gap.
The actual 没する family is 2013080, and 2410480 was already inspected.
Legacy lint printed the same diagnostic multiset in a different order.
The comparison now checks those exact differences; all other gate output
bytes and the local/reverse proofs remain unchanged. No auditor was relaxed.
