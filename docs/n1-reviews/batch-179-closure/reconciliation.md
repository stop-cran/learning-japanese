# B179 review reconciliation

Initial snapshot: `fcc8760acefe51cf63654b5eda239c0ae0318fdb`.
Base: `d52bf3c6b3e154a42822a9138f15842417747f10`.
Confirmed revision: `de18b6e7b941b2d742d67675f97ef8278ae0bf46`.
All three original reviewers confirmed their assigned facets and scoped
coverage. No actionable defect or consequential unresolved learner claim
remains in those bounded scopes. Publication and delivery receipts are separate.

## Scope and provenance

The common sample contains ten new kanji cards, sixteen new word articles and
fourteen reused-article deltas. Claude Sonnet 5.5 reviewed correctness,
GPT-6.2 Sol reviewed consistency and quiz safety, and Grok 4.7 reviewed
comprehensibility; all included scoped coverage. All 26 complete new articles
returned to every initial reviewer. Requested, dispatch and response model
families agree. These records establish transport and attribution, not
comprehension or a general model benchmark.

All six reviewer processes were serial, with at most one tool request and
one active tool call at a time. Initial response counts were 58, 141 and 67;
confirmation counts were eight, 31 and ten. Initial unsuccessful tool-call
counts were two, six and two; all confirmations had zero unsuccessful calls.
Original reports, exact traces and failed access attempts are retained.
The author's five actual Daijisen rechecks are separately attributed, with
headings, sense scope and short cited clauses. They are not reviewers' fresh
access and do not erase the initial denied fetches.

The initial single-read trace auditor falsely reported that GPT had not fully
read `confirm-local-proofs.json`. Its actual returned text matched lines 1-450
and 451-543 exactly. Strict slice comparison and gap-free range aggregation
verify all 543 lines; nine focused assertions cover complete, overlapping,
gapped, duplicated, invalid and mismatched ranges. The failed original trace
is retained alongside the corrected trace. No reviewer was rerun, no missing
content was inferred, and the original report was not rewritten. GPT received
all nineteen confirmation files; each confirmer received the seven complete
changed articles, actual diff and source-recheck record.

## Findings and dispositions

| Observation | Evidence-based disposition |
|---|---|
| GPT: 生涯 / 人命 meaning collision | Resolved and confirmed. 生涯 now has the title "a person's whole lifetime", directly excludes 人命 and supplies a sourced comparison. Both initial full-pool directions were reachable. The distinction does not claim that a lifetime and a life that can be saved are freely interchangeable. |
| GPT: 交渉 / 関連 meaning collision | Resolved and confirmed. The new direct pair is symmetric in the native selector. Initial forward full-pool reachability was established; reverse full-pool reachability was not. The comparison preserves 交渉's relations sense without applying it to every negotiation use. |
| GPT: reverse 議論 / 交渉 collision | Resolved and confirmed. 交渉 directly excludes 議論 and contrasts discussion/argument with negotiating terms. Initial 議論-to-交渉 full-pool reachability was established, not its converse. |
| GPT: missing standalone 添う citation | Resolved and confirmed. Entry 1440810 is on the one-line Metadata field. The selected linked support remains 寄り添う; the comparison does not silently allocate an unrelated demonstrative そう. |
| Claude: unqualified "following" for 添う | Resolved and confirmed. Accompanying, staying beside and meeting expectations are explicit; following a plan or standard is separately qualified. The actual Daijisen 沿う heading, sense 2, permits 添う in that use. The physical-route spelling note was not broadened, and the valid abstract use was not deleted. |
| Claude: literal 渦中 claim not independently verified | Resolved on supplied source evidence and confirmed. The actual Daijisen first sense supports the place within swirling water; its second covers an incident or dispute. The original article already cites Daijisen. Its wording is unchanged; adding local attribution remains optional. |
| Claude: 寄り添う emotional-support claim not independently verified | Resolved on supplied source evidence and confirmed. Daijisen sense 2 supports considerate emotional support. The existing article already separates that attribution from JMdict's physical sense. No reviewer fresh fetch is claimed. |
| Grok: 漆's bare シチ note could look like a lacquer reading | Resolved and confirmed. The note connects しち and なな to JMdict's rare legal spelling for 七 and distinguishes lacquer うるし. It does not declare every possible シチ occurrence a numeral. Claude's later preference to name "JMdict's readings" again is optional, not an established remaining defect. |
| Grok: unnamed Internet-slang meaning of 淑女 | Resolved and confirmed. The warning gives "(female) pervert" as sense 2 of the same entry while retaining the ordinary lady sense as the lesson. Claude's separate same-entry wording suggestion is also resolved. |
| Claude: 生涯 example described as a promise | Resolved and confirmed as a statement spanning time. Extra career senses and the 渉外 homophone remain optional; the original report labels the overall optional item partially resolved, which is not hidden. |
| Claude: 漂流's waterborne qualification lacks a local citation | Resolved and confirmed with the inspected Daijisen sense 1 citation. The qualified "especially" wording is retained, not turned into an exclusive maritime rule. |
| Claude: 漂泊 is a homophone of 漂流 | Withdrawn by the original reviewer. Complete pinned entry 1617220 reads ひょうはく, unlike 漂流/ひょうりゅう. No fabricated homophone warning was added. |
| Grok: bare さらす note and shared-English-"add" wording | Resolved and confirmed. The unexplained extra reading was removed from 漂's learner note without altering frozen metadata or safety evidence. 添 now simply contrasts 添えて and 寄り添って. |

All three newly adopted comparison families were read in full: 関連 1216060,
議論 1226160 and 人命 1369400. They bring the source packet from 142 to 145
complete families, including readings, restrictions and all senses.
The broad earlier 222-family extraction remains unadopted and is not
represented as a complete author read.

Other expansions remain optional: source-process wording on 渓/渉/滋,
a literal 渦中 sentence, 漂う's wandering sense, 添う's marriage sense,
additional Kanjipedia readings, alternate spellings and related words.
GPT's optional 添付 title narrowing did not establish a second defensible
answer and was not promoted into a defect. Grok inspected 人命/関連/議論 as
contrast targets, not as fresh whole-article reviews. Unchanged articles and
reused deltas retain their bounded initial verdicts; confirmations are not
fresh reviews of every inherited claim.

## Contributions and evidence limits

GPT established the three direct quiz pairs and the missing 添う citation.
Claude identified ambiguous following wording, source-attribution questions
and the 生涯 example label; its proposed 漂泊 homophone was withdrawn.
Grok identified the unexplained 漆 reading and uninformative 淑女 slang warning,
plus the optional bare-reading and shared-English-word improvements.
Claude and Grok both discussed 淑女's sense boundary, with different specific
remedies. Related observations are not counted as new findings merely because
their facet or severity differs. The disjoint facet assignments do not justify
a model ranking.

The author rechecks resolve precise claims but are not independent reviewer
fetches, corpus-frequency measurements or native-speaker approval. Standalone
渓/たにがわ remains explicitly source-only and unquizzed rather than invented
as a modern support word. Full returned text and archive hashes do not prove
comprehension.

## Mechanical evidence

Only two word exclusion lists and one new-word title change after initial
review. All identities, readings, levels, tags, written-kanji arrays, prior
exclusions and kanji quiz metadata are preserved. The fourteen reused articles
are byte-identical to their initial-review versions. The 27 reciprocal support
pairs and 22 frozen reading dispositions remain; sixteen selected raw rows
yield fifteen offered stems because 添える and 添う share そ.

The 46 direct word pairs have 18,400 full-pool and 9,200 four-word partial-pool
draws. That all-pairs "before" is explicitly a counterfactual, not a commit.
The three review additions also have 1,200 comparisons against actual initial
metadata, including 生涯's old title, and 600 partial-pool draws. Their six
directions introduce no new cutoff or sampled label. All partial counterfactuals
expose their pair; exclusions leave two wrong choices rather than restoring
the excluded word to fill slots.

Actual fallback labels were inspected, including the 淑女 person-role set,
生命 biology set and 寿命/命令. Native-order samples can go below the older
printed cutoff for 女性 and 寿命. The complete results remain available;
different titles or printed cutoff membership alone are not proof of safety.
Meaning exclusions do not protect word-reading choices: the separate native
builder deduplicates exact reading strings, not provider words.

All 26 new articles are lint-clean, and all 488 tooling tests passed.
The exact base comparison retains 37 inherited reading-row errors and
54 surviving warnings; five Metadata warnings were removed from the base's 59.
The conservative reading-options auditor still exits 1 with 漆/しち. Eight
before/after checks preserve the original Starter-padding hit and its fix:
本/休/来 fill the necessary slots in the tested pools. Current production,
Starter and one-holder checks show no drawable ordinary or name-only hit;
four latent nondrawable inventory collisions remain explicit. Eleven reverse
meaning prompts and 22 reverse reading checks found no newly reachable
ordinary or name-only collisions.

Initial-to-correction outputs differ only by the exact three-pair/title word
quiz delta and two 添う metadata-scan warnings removed by its new citation.
Seven final committed diagnostic outputs are byte-identical to the corrected
state; the exact-string word-reading proof differs only in its snapshot field.
All fifty runtime paths were preserved against unchanged main. The committed
manifest has 10,465 verified hashes, with 36 additions, fourteen modifications
and no removals relative to the batch base.

Author preflight failures are retained: the first exact diagnostic matcher
treated a 関連 candidate line as globally unique although it also occurs for
添付; the corrected matcher removes it only in the 交渉 section. The first
confirmation packet exceeded the per-record size cap on a full fallback tier;
its partial files are retained and complete labels are split into indexed
groups, not dropped. The paginated-read audit correction is documented above.
No runtime validator, quiz rule, evidence bytes or publishing budget was
weakened.

No native-speaker, phone, arbitrary-pool or whole-set Android acceptance is
claimed. Android #147 remains separate; no checked RareHan-range code point
occurs in the 26 new articles. Delivery still requires exact publication receipts.
