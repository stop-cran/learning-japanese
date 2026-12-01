# B178 review reconciliation

Initial snapshot: `bede5541a12b65bc63977b382b0395fb8dbcce37`.
Base: `2064c75d27ec605f6e35f3abaa39ecab49008f7d`.
Confirmed revision: `69dbda24e13fe4abb178def3b6c97e99044eb7cf`.
All three original reviewers confirmed their assigned facets and scoped
coverage. No actionable defect or consequential unresolved learner claim
remains in those bounded scopes. Publication and delivery receipts are separate.

## Scope and provenance

The shared sample contains ten new kanji cards, eleven new word articles and
nine reused-article deltas. Claude Sonnet 5.5 reviewed correctness, GPT-6.2 Sol
reviewed consistency and quiz safety, and Grok 4.7 reviewed comprehensibility;
all included scoped coverage. Every one of the 21 complete new articles
returned to each initial reviewer. Request, dispatch and response model
families agree. These observations establish transport and attribution,
not comprehension or a general model benchmark.

All six reviewer processes were serial, with at most one tool request and
one active tool call per response. Initial response counts were 51, 134 and
54; confirmation counts were 9, 26 and 7 respectively. Initial unsuccessful
tool-call counts were three, two and one; confirmation counts were one,
two and zero. Original reports, exact traces and failures are retained.
Public-source access denials are not relabeled as successful fresh access.
The author's six actual Daijisen rechecks are separately attributed, with
headings, short cited clauses and scope qualifications.

## Findings and dispositions

| Observation | Evidence-based disposition |
|---|---|
| GPT: 浸る / 凝る meaning collision | Resolved and confirmed. The new 浸る card excludes 凝る; the native selector applies the pair symmetrically. Actual initial full-pool reachability existed in both directions. The added comparison uses 凝る/こる 1239070 sense 2, not its distinct congeal or stiffen readings. |
| GPT: 浸す / 沈める meaning collision | Resolved and confirmed. The new 浸す card excludes 沈める, with a sourced submersion comparison. Initial forward reachability was established; reverse full-pool reachability was not. Both directions were drawable in the four-word partial pools and are now excluded. |
| Claude F1: 木の洞 must be きのうろ, not きのほら | Withdrawn by the original reviewer. The actual Daijisen ほら heading supplies the short tree-hollow example 木の―. Another valid reading does not invalidate this one; the proposed frequency preference had no evidence. The ほら row now lists only 1453850, while whole-card citations and the separately explained うろ remain. |
| Claude F2 / Grok: 浦 scenery example forces the shore sense | Resolved and confirmed. The commentary explicitly permits either an inlet view or broader coastal scenery. The example is not presented as isolating sense 2. A stronger place-name-only or frequency rule was not established and was not invented. |
| Claude F3: 浜 sentence asserts a sand-only restriction | Resolved and confirmed with two explicit negations: 浦 is not limited to water, and 浜 is not limited to sand. |
| Claude F4: unrestricted rocky-shore wording | Resolved and confirmed. The card now says sand is not required without treating every rocky coast or cliff as 浜. The actual Daijisen lexical entry supports flat land beside sea or lake water. |
| Claude F5: prefer 浸かる to the 温泉に浸る example | Withdrawn by the original reviewer. The actual ひたる entry explicitly gives 温泉に―・る. No comparative-frequency evidence supports replacing the valid example. |
| Claude F6: 浜 citation scope | Resolved and confirmed. JMdict 1490710 sense 1 supports the landscape examples; senses 2 and 3 support the separate Go and Yokohama recognition notes. Primary support selection remains sense 1. |
| Claude F6: 洪水 citation preference | Optional, not a remaining learner defect. The original article already links Daijisen, whose sense 2 supports 情報の洪水. Claude calls the citation wording partially resolved and optional; that original wording is preserved in the report. The author does not treat the JMdict-only sense number as supporting the separate figurative claim. |
| Grok: 浪 title senses lack ordinary ロウ illustrations | Resolved and confirmed with already-inspected 波浪/はろう and 放浪/ほうろう recognition examples, plus qualified historical/exam-retaker 浪人 uses. No new quiz key or exhaustive sense claim was added. |
| Grok: 浄化's institutional sense lacks Japanese illustration | Resolved and confirmed with 政治を浄化する, kana and translation. JMdict 1356630 sense 2 and the actual Daijisen political-cleanup clause support it. The non-endorsement caution remains. |
| Grok: 浜/浦 lake scope and 洪水 river-volume/abundance claims | Resolved on the supplied primary-source headings and short clauses. The reviewer did not independently fetch Daijisen. The existing information-flood collocation suffices; no extra sentence was required. |

Five source-only disposition rows now list only entries supporting the stated
reading: 泌/ヒ, 洞/ほら, 津/シン, 浄/きよい and 浸/シン. The broader complete
families and whole-card citations are retained. The four newly inspected
comparison families bring the adopted packet from 133 to 137; all four
complete entries, alternate readings, restrictions and senses were read.

Claude's initial verdict table omitted kanji/浦 despite a full returned read.
Its same-session confirmation explicitly reread and rated that card CLEAN
for correctness and scoped coverage. The seven revised articles are CLEAN
in the corresponding assigned facets after confirmation. Unchanged articles
and reused deltas retain their bounded initial verdicts; no confirmation is
misrepresented as a fresh review of every inherited claim.

Other expansions remain optional: extra inventory readings, active 分泌する,
additional 安泰 forms, a shore-only 浦 example, 洞窟, 天津, 砂浜, link presentation,
and polishing the old 厳重 label. 安泰's scalar "even" translation was not
established as wrong merely because も can also mean "too." The unchanged
沈める article's other senses and homophone citation were not independently
reaudited. No speculative coverage quota was introduced.

## Contributions and evidence limits

The 浦 ambiguity is shared by Claude and Grok, including their different
facet/severity labels. Claude supplied the ambiguous 浜 negation, rocky-shore
qualification and sense-citation improvement; its categorical 洞 and
温泉 criticisms were withdrawn. Grok supplied the ordinary ロウ recognition
and political 浄化 illustration gaps. GPT supplied the two demonstrated
meaning collisions and confirmed their exact correction. All three reports
retain external-source access limits. Their different facet assignments do
not justify ranking models.

The author's rechecks resolve precise claims but are not independent fresh
reviewer fetches, corpus-frequency measurements or native-speaker approval.
Full returned text and archive hashes do not establish comprehension.

## Mechanical evidence

Only two runtime front-matter changes follow the initial review: the added
word exclusions above. All titles, identities, readings, levels, tags,
written-kanji arrays, prior exclusions and kanji quiz metadata are preserved.
The nine reused articles are byte-identical to their initial-review versions.
The 18 reciprocal mappings, 21 frozen reading dispositions and eleven
selected raw rows remain; distinct-stem deduplication yields ten prompts.

The 29 direct word pairs have 11,600 full-pool and 5,800 four-word partial-pool
draws. That all-pairs "before" is explicitly a counterfactual, not a commit.
The two review additions also have 800 actual-initial-snapshot comparisons
and 400 partial-pool draws. Their four directions introduce no new cutoff
label. Excluded choices are not restored just to fill a slot.

All 21 new articles are lint-clean, and all 488 tooling tests passed.
Nine inherited reading-row errors and 39 inherited warnings remain; three
metadata warnings were removed from the base's 42, not the four initially
guessed. The original failed expectation is retained.

Before initial review, classical 浸す/かす exposed a Starter-plus-貸 collision.
The corrected 浸 distractors 書/学/友 fill all three wrong slots in the exact
tested full, Starter and Starter-plus-貸 pools. The older conservative
reading-options audit still exits 1 with its provider flag; it was not
weakened or described as clean. The printed 香水/こうずい word flag predates
this batch. Ten latent nondrawable kanji-reading collisions and three new
reverse KANJIDIC2 name-only 津/つ observations remain explicit.

Initial-to-correction diagnostic output is byte-identical except for the
exact two-pair word exclusion delta. Final committed checks are separately
compared with the confirmed evidence. A direct proof invocation omitted
the established n1lib harness and failed; the pinned-source harness rerun
passed without installing packages or changing dependencies.

No native, phone, arbitrary-pool or whole-set Android acceptance is claimed.
Android #147 remains separate; no checked RareHan-range code point occurs
in the 21 new articles. Delivery still requires exact publication receipts.
