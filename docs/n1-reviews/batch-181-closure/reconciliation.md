# B181 review reconciliation

Snapshot: initial `bfc689002e636a601ed0483628f7c7509c2de1d5`; first correction
`3f5d3d6752aeebb12c71fe1b98c5414340c45748`; final reviewed teaching
`f1c4c8e44d8c153e07854b4ed5d5b000223c4285`. No uncommitted teaching is included.

Scope: ten new kanji (爽 牲 犠 狩 猛 猟 猶 獄 獲 珠), fifteen new words,
and the batch's twenty-two reused-article changes. The common initial sample
was all twenty-five new articles. Verified dispatch and response models:
Claude Sonnet 5.5 (`claude-sonnet-5.5`) for correctness and scoped coverage;
GPT-6.2 Sol (`gpt-6.2-sol`) for consistency/quiz safety and scoped coverage;
Grok 4.7 (`grok-4.7`) for comprehensibility and scoped coverage.
These are different-family facet assignments, not a model benchmark.

Verdicts: **correctness CLEAN; scoped coverage CLEAN; comprehensibility CLEAN;
consistency/quiz safety CLEAN**, within the assigned evidence and pool limits.
Initial findings were blind. Each reviewer then checked the eleven changed
articles and relevant comparisons; Claude additionally re-read all twenty-five
new articles serially. All three checked both complete final hunting articles,
their diff and all eight final evidence files. Unchanged passages carry forward
their earlier verdicts; unassigned facets and inherited historical explanations
are not certified.

## Findings and disposition

| Finding | Disposition | Evidence, impact and remedy |
|---|---|---|
| GPT: 獲 reading collision, major | **Resolved** | Exact JMdict 2854609 spells 獲る and reads とる. The single-kanji-headword inventory omitted this okurigana entry. The original selector port draws とる as wrong for える in 13/1,000 seeds in each N1 and All pool; seed 39 gives ねこ, せまい, とる. `kanji/獲.md` preserves frozen え.る and its useful teaching, but withholds `quizKunyomi`; the safety inventory now explicitly includes と.る. The remaining on prompt has no such exposure in the checked pools. High confidence in the supplied selector model, not native execution. |
| GPT: 爽/昭 and 爽/朗 meaning overlap, minor | **Resolved in bounded fixtures** | Actual clear/bright/resonant labels overlap. Two direct exclusions block both target directions and both wrong/wrong cases in six four-card fixtures without forbidden refill. The original full-pool 爽 prompt already fills its curated slots. This is not a demonstrated shipped depleted session or an original full-pool defect. |
| Claude and GPT: 珠 alias gloss, minor | **Resolved** | The canonical 玉 title was copied too broadly onto the 珠 link. The gloss is now jewel/pearl/abacus bead; canonical 玉 explicitly teaches sense 8 and retains its identity, title, reading and N3 level. JMdict 1240530 senses 8/10 especially associate 玉/珠 with beads and jewels. “Especially” is not an exclusive spelling restriction, and missing priority tags do not establish rarity. |
| Claude: 獲る spelling gloss, minor clarification | **Resolved** | The local gloss now surfaces catching, especially game, matching 1588760 sense 1. The original obtain/gain gloss was not itself disproved; the remedy is a contextual clarification, not a rule restricting all 獲る uses to game. No invented prizes example or universal prohibition was adopted. |
| Claude: 珠 voicing mechanism, initially unverified | **Resolved** | `kanji/珠.md` and `words/真珠.md` now state direct しゅ/じゅ correspondences without claiming a mechanism; the selected シュ example is 珠算. Complete families 1328790 and 1363810 support the actual readings. |
| Claude: 監獄 terminology hypothesis | **Resolved narrowly** | Fresh author inspection of the actual Daijisen entry supports the legal umbrella-name change to 刑事施設. The article adds that limited distinction and its reading/citation. Blanket archaism, frequency claims and substitution by the narrower 刑務所 were not established or adopted. |
| Grok: 犠牲 victim construction, minor coverage/comprehension | **Resolved** | The article states the abbreviation of 犠牲者 and especially-someone-killed scope from 1225450 sense 2, and supplies a translated reporting example with victims as が subject. It does not imply voluntary sacrifice. |
| Grok: 暑 recognition/quiz wording, minor; Claude optional overlap | **Resolved** | Learner language distinguishes recognizing standard ショ in 猛暑 from the card's current あつい quiz. All inherited metadata and quiz arrays remain unchanged. |
| Grok: 予 A3 source-access limit | **Resolved on supplied evidence** | The author's fresh actual Kanjipedia entry read confirms the short clause `③ためらう。「猶予」`. The teaching was already supported and was not weakened or inferred from beforehand. This is not the reviewer's own fresh fetch. |
| Grok: 猟師 family read gap | **Resolved** | Complete family 1554450 was already in the initial primary packet and was explicitly resupplied and read. It was a review read gap, not missing extraction. |
| GPT: standalone 狩猟 label, optional | **Adopted** | “Hunting wild animals” replaces “hunting game” in the quiz label and linked kanji glosses. Full word-quiz output changes only by that label; structured word-meaning results differ only at three displayed title values. |
| Grok first confirmation: orphaned game explanation and 狩場 cross-gloss, minor | **Resolved** | The label change left an explanation of English “game” without its antecedent. The final commit removes that sentence and aligns the 狩場 cross-gloss. These are exactly two English-body replacements, with unchanged Japanese, examples and raw front matter. All three original reviewers confirmed both complete articles. |

## Evidence and execution

There are nine completed accepted reports (three initial, three first
confirmations, three narrow final confirmations) plus one retained unsuccessful
final attempt. Reviewer processes never overlapped. Initial Claude made three
paired responses with at most two tool calls; its strict trace correctly failed
that protocol check. Its serial complete-sample re-read does **not** make the
initial run serial. All subsequent confirmations use one request/call per
response. Actual dispatch and response models agree with the requested families.

The first final Claude attempt returned none of eight files: a new sibling
directory required unavailable interactive approval. Its UNVERIFIED report,
receipt, trace and raw-log hash remain. Byte-identical copies were supplied
inside the original approved packet root, without changing permissions or
retrying the denied paths; every final2 reviewer then returned all eight files.
Public-source fetch denials and other failed path attempts remain recorded.
Raw runtime logs stay in the session; published traces contain returned-text
hashes, not private runtime instructions or complete proprietary page bodies.

Two report-count/optional-list qualifications are retained rather than silently
editing reports. GPT's first confirmation says thirty payloads, but its exact
trace verifies all **31** required files. Claude's first confirmation repeats an
old “unexemplified 犠牲 sense 2” optional item even while explicitly accepting the
new victim example; the accepted finding and actual text resolve that omission.
The reviewer suggestion about prizes is not adopted as an exclusive linguistic
rule. Shared 珠 observations are one underlying defect, not two unique findings.
The 暑 observation occurs as optional in one report and actionable in another;
different labels do not establish unique discoveries.

The batch retains **157 complete pinned families, 24 frozen reading rows,
14 selected rows, 13 offered keys and 41 reciprocal support pairs**.
狩's か.る and か.り share one offered stem. The original unpublished 狩り
draft and its attested がり wrong-option failure are preserved separately;
tagged 狩場 replaced that draft without transferring its tag to 狩り場.

Bounded author evidence covers 42 direct kanji pairs (126 partial fixtures,
25,200 before/after draws; 43 full-pool targets/4,300 draws), 44 word pairs
(17,600 full and 8,800 partial draws), fifteen word-reading targets/1,500 draws,
eleven reverse meaning prompts and twenty-six reverse reading cases. The
focused actual repair covers three reading pools/3,000 remaining on draws and
six before/after meaning fixtures. Meaning exclusions do not protect reading
questions. Three latent 珠 name-reading overlaps remain nondrawable in the
specified pools.

The final two prose edits leave every selector input unchanged. The final input
identity record carries forward earlier bounded probes; it is **not** a new run
of those samples. Validation, manifest generation, exact-base audit and
exact-commit package checks were rerun. Manifest `9558d0b7381a35d3` has
10,540 verified runtime hashes (35 additions, 22 modifications, zero removals);
four packages contain 10,541 files including the manifest. Publication remains
subject to exact-SHA CI, public-package verification and immutable-ZIP integrity.
Legacy aggregate ZIP warnings are informational, not a blocker.

## Optional and limits

Additional examples for nonprincipal senses, a full 狩る sentence, a 猛 prefix
note and incidental wording polish remain optional. Claude's broader proposal
to replace every ordinary “game” phrase is only partially adopted: the orphaned
explanation and mismatched cross-gloss are fixed; unchanged contextual
game-hunting wording is not an established defect. No further expansion is
required to force agreement.

Six inherited lint errors and 62 inherited warnings remain, plus one explicit
爽 alias warning for the unchanged kana-primary さわやか mapping. 獲's earlier
alias warning disappears because its kun row is unselected, not through falsified
canonical metadata. The initial corrected row's missing literal source-only
marker and the old two-warning assertion were corrected and rerun. The
Windows JSON newline expansion was fixed in a separate signed commit with
identical JSON values; no history was rewritten.

These are supplied-source reviews, bounded ports and exact byte checks, not
native-speaker, phone, native selector, arbitrary-pool or whole-set acceptance.
The native source was inspected at Android
`3944f78a8a812e8e1c3ec5c3825eaf05dcbacab5`, not executed.
[stop-cran/kanji-cards-android#147](https://github.com/stop-cran/kanji-cards-android/issues/147)
was freshly confirmed open on 2026-12-02 and remains separate; no checked
RareHan-range codepoints occur in the twenty-five new articles.
