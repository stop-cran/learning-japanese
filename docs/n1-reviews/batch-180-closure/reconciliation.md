# B180 review reconciliation

Initial snapshot: `99e6afab4651cd1398513557e6a81125a1a9c158`.
First correction: `22c364d02b20ad1476d2ae94d267be1e5bd772d6`.
Final reviewed snapshot: `f51aa8bbd974b57bf340c0d082b84eca7ca695d8`.
Publication base: `ad3976c0581ae9f7421909a0507a9c9bcacebfc6`.
Selection base remains `e1db8401c0616912e8c911e54a951f8ffc515020`.

The three blind initial reviews used the same thirty complete new articles.
Claude Sonnet 5.5 reviewed correctness, GPT-6.2 Sol consistency/quiz safety,
and Grok 4.7 comprehensibility; each included scoped coverage. Actual request,
dispatch and response models match those families. The original sessions then
confirmed the eleven revised articles and finally the one-article delta and
two exact evidence records. All nine processes and their tool calls were
serial. Original reports, traces, receipts and the three immutable packets
are retained beside this reconciliation.

## Final bounded verdicts

| Articles or change scope | Correctness | Consistency and quiz safety | Comprehensibility | Scoped coverage |
|---|---|---|---|---|
| Ten new kanji: 漏, 漸, 潟, 潤, 潮, 濫, 炉, 烈, 煩, 爵 | CLEAN, Claude | CLEAN, GPT | CLEAN, Grok | CLEAN in all three assigned reviews |
| Twenty new words: 漏出, 漏る, 漏れる, 漏らす, 漸次, 潟, 干潟, 利潤, 潤う, 潤す, 潤む, 潮, 潮流, 濫用, 暖炉, 強烈, 煩雑, 煩悩, 煩う, 伯爵 | CLEAN, Claude, with the supplied-source limits below | CLEAN, GPT, within the bounded selector evidence below | CLEAN, Grok, with the supplied-source limits below | CLEAN in all three assigned reviews |
| Added passages in fifteen reused link/recognition articles | CLEAN on added passages, Claude | CLEAN on changes/direct effects, GPT | CLEAN on added text, Grok | CLEAN within those scopes |
| Distractor edits in 坊 and 納 | No linguistic-correctness assignment | CLEAN on the bounded forward/reverse checks, GPT | No new teaching prose; no quiz-safety assignment to Grok | No uncovered prerequisite established |

CLEAN means no actionable defect or consequential unresolved claim remains
within that assignment, not exhaustive linguistic or native-device approval.
Earlier unchanged CLEAN verdicts carry forward only where the actual diff
does not touch their evidence. No reviewer is credited with an unassigned
facet. The reused articles' unchanged historical explanations were not
re-reviewed in full.

## Findings and reconciliation

Original report locations and line references remain in
`reports/*-initial.md`; confirmation reports identify the revised passages.

| Underlying issue | Evidence, remedy and impact | Disposition |
|---|---|---|
| Standalone 煩う coverage and compound evidence | Both original examples were compounds. JMdict 2861485 distinguishes the standalone worry and attachment senses; 1852700 supports 思い煩う. The article now supplies an explicitly literary standalone quotation, separately cites the compound, and uses the short Daijisen-attested 言い煩う recognition example instead of the invented polite sentence. | **Resolved.** Claude and GPT shared the coverage finding; Grok retained an overlapping example-evidence limit. The removed sentence was not proved ungrammatical. |
| 漸次/着々 meaning ambiguity | The displayed “gradually; incrementally” and “steadily; step by step” overlap without sentence context. Actual initial metadata reproduces both full-pool target directions. A direct exclusion blocks both, including the bounded four-word pools; a sourced contrast explains the distinction. | **Resolved.** Moderate meaning-quiz finding; high confidence in modeled reachability, not native execution. |
| 漏らす source bookkeeping and suffix explanation | JMdict 1605320 sense 4 supports the bodily use and sense 6 the omission-by-mistake construction. Both the footer and actual support mapping now include sense 4. “Failing to do something completely” was narrowed to accidental omission. | **Resolved.** The source omission was shared by Claude/GPT; the loose suffix wording by Claude/Grok, including Grok's optional section. |
| 潤う translation obscures the intransitive subject | “The soil became moist from the rain” retains 土が as the English subject and agrees with the 潤す contrast and JMdict 1341790. | **Resolved.** Shared by Claude and Grok despite different severities. |
| 濫用/乱用 writing guidance | The cards recommend 乱用 as a starting spelling while showing also-attested 濫用. Exact spelling-local tags support that teaching choice, not a measured frequency ranking, a “rare” label, or a legal/nonlegal partition. | **Resolved with a narrower remedy.** The proposed stronger frequency conclusion was not adopted. |
| 漏る model use and framing | The bucket example was replaced by a roof/rain example. General leakage guidance points learners to 漏れる while explicitly denying a rain-only restriction on 漏る. The inspected modern entry's general leakage sense stays distinct from the classical entry. | **Resolved within supplied evidence and qualified teaching scope.** The bucket sentence was not established to be ungrammatical; constructed-example naturalness is not corpus certification. |
| 暖 constituent navigation | The note naming other common-word constituents now includes 炉 alongside 温 and 房, matching the added 暖炉 link. | **Resolved.** Minor navigation inconsistency. |
| 繁雑 has no reading | Added はんざつ, matching the complete JMdict family 1481970. | **Resolved.** Minor comprehensibility defect. |
| 潤む's blurred sense lacks a concrete example | The two sentences are explicitly bounded as tearful uses. A short Daijisen mist/lights collocation, reading, translation and sense citation now illustrates the other taught sense without inventing a model collocation. | **Resolved.** Minor scoped-coverage defect. |
| 煩悩 full-pool inventory access | GPT subsequently read all 1,597 score-5 labels, four close comparison articles/families and the corrected-state finite blocking bound. No actionable equivalent to the target gloss was established in that set. | **Resolved evidence limit**, only for the exact full All-word pool and default four-option selector; not an initial demonstrated collision. |
| Author-observed 煩う/憂慮 overlap | “Worry” overlaps “anxiety; concern; fear.” Actual-initial metadata did not reach this pair at the full-pool cutoff, but both specified four-word pools could draw it. A direct exclusion and comparison were added. | **Resolved as a partial-pool issue**, not relabeled a reproduced full-pool defect. |

The two review-stage pairs have a separate actual-initial regression:
800 full-pool and 400 partial-pool draws, with no new cutoff labels.
That is distinct from the all-52-pair exclusion-removal counterfactual:
20,800 full-pool and 10,400 partial-pool draws. Excluded choices are not
restored simply to fill a slot.

## Narrow final confirmation

The first confirmations left three precise matters, all now **resolved**:

1. **漏る marker-note scope:** only the first revised example contains から.
   The final note explicitly names it. “Since” also preserves the nearby
   causal ので more directly. Claude raised the note as a finding and Grok
   independently as optional; it is a shared observation, not a unique one.
   The final runtime diff changes only these two prose lines, not metadata.
2. **煩う quotation identity:** the earlier author paraphrase omitted the exact
   clause and attribution. A successful author repeat fetch retained the short
   clause `両方の何れだろうかと―・って待っていた` and printed
   `〈漱石・それから〉`. All final reviewers confirmed the article's match
   after expanding the headword placeholder and adding terminal punctuation.
   This is supplied author evidence, not their fresh page access.
3. **漏らす literal mapping:** the final packet reproduces the actual signed
   `supportMappings` row and its source blob identity, with senses
   `[1, 2, 3, 4, 5, 6]`. GPT closed its missing-literal-row evidence gap.
   The row was already correct at the first correction; this was not another
   learner-content fix.

All three final reviewers read the complete eight-file dossier. Reading a
file does not make its subject an assigned facet: Claude and Grok did not
perform GPT's quiz-safety review merely by returning the quiz evidence.
Earlier capture-time “pending” labels in immutable source evidence remain
historical; these final reports and closure provenance establish the later
disposition.

## Contributions, optional items and unsupported suggestions

On the shared initial sample, GPT uniquely established the 漸次/着々 quiz
finding and stale 暖 note, and exposed the incomplete 煩悩 inventory access.
Grok uniquely established the missing 繁雑 reading and 潤む blurred-sense
illustration gap. Claude uniquely raised the 濫 writing-default omission and
漏る bucket/use-framing concern; the adopted qualified remedies must not be
misreported as verified frequency or ungrammaticality findings. Shared
observations are identified above, including those appearing under optional
items or limits. The assignments differ; this is not a model-quality ranking.

伯爵's stray reading space and 煩雑's unmotivated literal-dirt warning were
removed as local polish. The 伯爵 observation was shared by Claude and Grok.
Other suggestions remain **optional**: additional 潟/place-name examples,
a 漏洩 comparison, sourced historical origins, an 氾濫 recognition note,
extra 潮 or 潤う sense examples, 強烈に production, 漏出's transitive pattern,
the 干潟 non-reading contrast, the うしお/塩 wording, app-meta comparison
phrasing, and an inline 乱用 reading. No new constituent is added just to
support 氾濫 and no optional expansion becomes a publication requirement.

Claude **withdrew** the claim that worry “mostly” occurs in 思い煩う and its
unsupported doubt about the original polite sentence. It also withdrew the
“strongest spelling” inference from reading-level tags and the suggestion to
mirror the two new meaning exclusions on untouched comparison cards.
The inspected builder already enforces direct exclusions symmetrically.

## Evidence, execution and validation limits

The source packet contains 175 complete inspected families, preserving all
168 original canonical families. The exact-pin census has 29 濫 spellings;
only 氾濫 has qualifying own-spelling tags. 濫伐's ichi2 is outside the stated
set; 濫造 and 濫用 cannot inherit sibling spelling or reading priority.
The row-specific 濫用 support exception is accepted within those findings.
There are five distinct rechecked Daijisen headings; the final quotation fetch
is a repeat 煩う check, not a sixth distinct entry.

Initial response counts were 91/154/78 (Claude/GPT/Grok), with 2/20/3 failed
calls retained. The first confirmations had 9/43/8 responses and 1/0/0 failed
calls. The final confirmations had 9/12/9 responses and no failed calls.
Every initial reviewer returned all thirty shared articles; every confirmer
returned the eleven revised articles, GPT returned all 36 first-confirmation
files, and all final reviewers returned all eight final files. All calls were
serial and had at most one tool request per response. These are execution
and returned-range facts, not a measure of comprehension.

The 139 initial, 36 first-confirmation and eight final evidence files remain
separate, with their inventories. Original unsuccessful accesses and reports
are not replaced by later successes. Author fetches are never relabeled as
reviewer fresh source inspections.

Thirty new articles are lint-clean. Eleven inherited errors and 45 surviving
warnings remain; five missing-Metadata warnings were removed from the base's
fifty. The conservative 漸/ざん inventory still prints its flag, while exact
full/Starter/one-holder checks have zero hits; five latent nondrawable cases
remain explicit. Twenty-nine padding regressions and the bounded reverse
checks remain recorded. Reading tests use exact-string deduplication and are
separate from meaning exclusions.

The 煩悩 bound has no curated or higher-scoring choice; one accepted choice
blocks at most thirteen of the 1,597 labels, leaving at least 1,571 after two.
The 1,000 draws stayed within the bound. This is a finite full-pool/default
model argument, not an arbitrary-subset or native-execution claim.

Final validation passed. Seven final gate outputs are byte-identical to the
first correction, and the exact-string word-reading proof differs only in its
actual snapshot. The 488 tooling tests passed during original authoring;
tooling was unchanged, and no new final full-suite run is implied. Final
manifest and package checks were rerun: 10,505 exact runtime hashes, forty
added/seventeen modified/no removed runtime files, and four packages with
10,506 files including the manifest.

Package, per-file, safe-path, export-ignore and task-media checks remain hard
gates. Legacy ZIP aggregate thresholds warn only under the 2026-12-01 owner
decision; they are not a 64 MiB stop condition. This closure itself is not a
publication receipt: at closure, 818/1,228 additions were delivered and ten
were reviewed pending delivery. Exact-SHA publication receipts record what
subsequently shipped.

No native-speaker, phone or whole-set Android acceptance is claimed.
The existing [stop-cran/kanji-cards-android#147](https://github.com/stop-cran/kanji-cards-android/issues/147)
rare-glyph issue remains separate; no checked RareHan-range character occurs
in these thirty new articles.
