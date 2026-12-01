# B176 review reconciliation

Initial snapshot: `5e5aa3476b37e5464d649ecbb3e72e133636a4a0`.
Base: `2669fda9206efe12aac2e969ec122f90425c28d1`.
Corrected and confirmed snapshot:
`5eb2831fc28ffde7d5a60e9ef6915d7509e5d5d0`.

## Scope and evidence

The shared sample comprises ten new kanji cards, eleven new word articles and
seven reused-article deltas. Claude Sonnet 5.5 reviewed correctness and scoped
coverage; GPT-6.2 Sol reviewed consistency/quiz safety and scoped coverage;
Grok 4.7 reviewed comprehensibility and scoped coverage. Requested, dispatch and
response models match in each retained trace; all 21 complete new articles were
returned to each reviewer. These observations do not prove comprehension.

All three reviewer processes ran serially. Claude's initial run nevertheless
made two concurrent reads in one response, at `2026-12-01T16:09:22.208Z`, of
`words-桟橋.md` and `external-1.txt`. Its strict serialization assertion failed.
The report and failed trace are retained unchanged; GPT and Grok had one call
per response and maximum concurrency one. A strictly serial same-session
confirmation is required. Later compliance cannot erase the initial deviation.

Public dictionary fetches were denied to reviewers. Their pinned-family reads
are distinguished from the author's fresh named-heading checks in
`author/supplemental-evidence.json`. No native-speaker, phone or Android acceptance
is asserted.

## Findings and dispositions

| Observation | Evidence-based disposition before confirmation |
|---|---|
| Claude: construction-board reading/source on 桟橋 unclear | Corrected to explicitly identify Daijisen **さんばし sense 2**. The hypothesis assigning this sense to さんきょう is withdrawn by author reconciliation: the actual headings contradict it. The original footer already cited Daijisen. |
| GPT: reachable 枠/箱, 棟/峰 and 廃棄/終了 meaning pairs | Resolved in the draft by three direct exclusions; exact entries and displayed-label rationale are recorded. Roof ridge, outlined field and legal termination remain distinct teaching scopes. |
| GPT: 栽培/育苗 consequential uncertainty | Resolved in the draft after inspecting complete family 1160750 and the named Daijisen heading. The broad English cultivation label can describe seedling raising. A direct pair protects that label without claiming unrestricted Japanese interchangeability. |
| GPT: substantive navigation links | Resolved in the draft: 私 on both 某 cards, 外科 on 病棟, 岸 on 桟橋 and 墓 on 棺. Added complete comparison families preserve lexical restrictions. |
| GPT/Grok: 核 chronology and sense coverage | Removed unsupported “older”; cited senses 1–5, distinguished standalone nuclear-weapons short form from full 核兵器, and explained fruit pit/さね versus 実/み. |
| GPT: 枢/からくり and 楼/たかどの lack exact lexical examples | Explicit qualified source-only dispositions apply the existing Large card expansions allowance. Frozen metadata remains intact; neither reading is selected for practice. No invented modern examples or selected-support exception. |
| Grok: 枢 mechanism/hinge explanation | Resolved in the draft with mechanism/trick gloss and a noun-versus-quick-turn-adverb distinction. |
| Grok: 棺 has quiz-author wording | Resolved in the draft with direct かん/ひつぎ and 柩/きゅう guidance. |
| Grok and Claude optional note: 桟 shelf reading | Added sourced outside-table たな recognition note, without changing frozen metadata or practice. |
| Grok: 鐘 word and kanji practice confused | Explicitly distinguishes linked word しょうろう from retained single-kanji practice かね. |
| Grok: 橋 leaves voiced ばし implicit | Explains はし→ばし. The suggested “not さんきょう” rule is not adopted: JMdict recognizes さんきょう for the pier word. |
| Claude optional: 楼/数 component position | Clarified that the right-hand 米-over-女 group of 楼 appears on 数's left. |
| GPT optional: mirrored 枢/核 pair | Removed only 核→枢; the symmetric guard remains declared on 枢. |

Other suggested extra examples, broader outside-table inventories and general
pipeline-wording polish remain optional. No finding quota or scope expansion
was imposed.

## Contribution boundaries

The three established meaning pairs, the consequential 育苗 check, substantive
navigation gaps, 核 abbreviation/citation problem and source-only documentation
gap were GPT observations. Grok supplied the mechanism/hinge, 棺 wording,
word-versus-kanji practice and voiced-reading clarity findings. Claude raised the
walkway allocation uncertainty, but Grok also retained it as a limit; this is not
a unique discovery. 核's “older” concern is shared by GPT/Grok; 桟/たな and 楼's
component orientation overlap Claude's optional observations. Different labels
do not make equivalent observations unique. Disjoint facets do not support
ranking models.

## Mechanical correction evidence and limits

The four new direct pairs are checked against the actual signed initial
snapshot, in both directions: 1,600 full-pool before/after draws and 800
four-word partial-pool draws. Excluded choices are not restored to fill a slot;
two wrong choices remain. No new cutoff labels appear. Newly sampled 栽培/育苗
labels were already in the old modeled tiers and do not establish new reachability.
The original 29-pair author counterfactual remains separate from this correction.

The first correction audit ran before manifest regeneration and failed as stale.
The regenerated manifest and subsequent exact batch audit pass; that sequencing
failure is preserved rather than silently replaced. All 21 new articles are
lint-clean. One pre-existing 病/ヘイ omission and sixteen surviving old warnings
remain outside the changed passages. The printed 卯/ぼう flag was already
drawable at base; one latent nondrawable kanji-reading collision remains.
Bounded Python/native-source models do not certify every future pool.

## Final original-reviewer confirmation

All three original reviewers confirmed the corrected snapshot, in serial
processes and with strictly serial tool calls: Claude 11 responses, GPT 27,
Grok 8. Actual dispatch/response models matched their initial families.
Every confirmer received all seventeen complete revised articles, both diff
files and the source-recheck record. GPT additionally received every one of
the twenty bounded confirmation files. Exact return checks and original
reports are retained; they are evidence of transport, not comprehension.

Claude withdrew its unsupported construction-walkway allocation hypothesis
and confirmed correctness/scoped coverage. GPT closed all four meaning-pair
findings, including the formerly unresolved seedling comparison, and confirmed
consistency/quiz safety/scoped coverage. Grok confirmed all six clarity topics
and scoped coverage. All three report no open actionable finding or regression
in their assigned revised scope. The unchanged articles retain their original
bounded verdicts; unassigned facets are not retroactively claimed reviewed.

The final dispositions above are **resolved**, except the explicit unsupported
reading hypotheses (**withdrawn**) and enumerated nonblocking expansions
(**optional**). The later serial confirmations do not erase Claude's initial
two-read protocol deviation. Public-source access remains attributed: the
named author rechecks are not independent reviewer fetches. Neither the clean
bounded verdicts nor the passing mechanical checks establish whole-set,
native-speaker, Android or phone acceptance.
