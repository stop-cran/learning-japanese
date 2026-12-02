# B187 review reconciliation

Snapshot: initial `b4a04a61402e984d4002d4b7d054ab9ad4832148`; corrected
`7dee7e709acf242ef50523799c02bf01d68d6863`; base and selection base
`2992cfd92059e193779106e2596375667db0a8b0`. Both candidate commits are signed;
publication is a separate step. No uncommitted teaching is included.

Scope: ten new kanji (羅 翁 耐 聖 聴 肖 肝 肢 肥 肪), twenty new words and
21 changed existing articles. The common initial sample is all 30 new articles.
Reused-article verdicts concern the changed passages and direct integration,
not unrelated historical prose. Scoped coverage remains separate from the
assigned correctness, consistency/quiz-safety and comprehensibility facets.

## Review identity, delivery and verdicts

Three blind initial reviews use the same identified candidate and source access:
Claude Sonnet 5.5 correctness, GPT-6.2 Sol consistency/quiz safety, and Grok 4.7
comprehensibility, each including scoped coverage. Exact traces verify actual
request, dispatch and response models, serial reviewer processes, and at most
one tool request per response and one concurrent tool call. All 30 new articles
and complete reused/diff payloads returned in each initial review.

Initial failed calls remain preserved: Claude 1 (denied web fetch); GPT 21
(19 denied view requests, one denied web fetch and one beyond-end range);
Grok 2 (one denied web fetch and one failed view). No denied request was
retried or bypassed. Successful full payload delivery is recorded separately
from those failures. It does not prove comprehension.

Original reviewers confirm the corrected candidate with their own original
findings and the actual diff. The view-only confirmation packet has 69 payloads,
24 common, including all 51 new/reused articles and 244 complete pinned
dictionary families. GPT's complete packet adds all label and integration
evidence. Initial packet/report bytes remain unchanged.

- Claude confirmation: per-article correctness CLEAN and scoped coverage CLEAN
  for all 30 new and 21 reused articles. The report's higher-level heading uses
  PASS; its explicit per-article verdicts use CLEAN. It retains an independent
  source-retrieval limitation, not a consequential unresolved teaching claim.
- GPT confirmation: consistency/quiz safety CLEAN and scoped coverage CLEAN for
  every assigned new/reused article and direct integration. Unchanged 臍/主要
  comparisons are checked only for the corrected pairs, not as full teaching
  reviews. All four initial findings are resolved.
- Grok confirmation: comprehensibility and scoped coverage accepted for all
  assigned articles, with no remaining consequential learner-text defect or
  changed-passage regression. Its report uses “confirmed,” not CLEAN; this
  reconciliation records CLEAN in the report-contract sense of no actionable
  defect established within scope, not exhaustive correctness.

All confirmations returned the full required payloads with zero failed tool
calls: Claude26 responses/24 payloads, GPT82/69, Grok35/24. All model identities
and process/tool seriality passed. All three assigned facets and separate
scoped coverage are accepted; no actionable finding remains unresolved.

## Findings reconciled against evidence

| Underlying observation | Reconciliation | Evidence and impact |
|---|---|---|
| Ordinary 太る called a rare recognition spelling in `kanji/太.md` | Resolved; all three confirmed | All three initial reviews identified the same problem. JMdict 1408220 marks 肥る, not 太る, rare. Removed the qualifier from 太る and retained recognition-only 肥る elsewhere. Claude's original reference to a core N3 **word** is imprecise: the word remains N4, while the kanji card is N3. No level changed. |
| `words/視聴.md` calls 試聴 another spelling | Resolved; Claude confirmed | JMdict 1312520 and 1312070 are different lexical entries sharing しちょう. Text now says another word with the same reading; obsolete 視聴/してい is separately qualified. |
| 肝 can draw 臍's “navel; central point” label | Resolved; GPT confirmed | Actual sampled label, complete 肝1214630 sense3 and 臍1571170 sense3 establish the displayed-English overlap. Added only the direct exclusion and comparison citation. 臍 sense2's central bump is reading-restricted and not the basis for this guard. |
| 肝心 can draw 主要's “main; principal” label | Resolved; GPT confirmed | 肝心1590870 sense1 includes main/essential; 主要1326320 sense1 supplies main/principal. Added one direct exclusion and comparison citation. No unrestricted Japanese synonymy is asserted. |
| 肥's grouping stemこ conflated with queued answer | Resolved; GPT confirmed | Inspected Android `ReadingKey.stem` versus `key`, `quizReadings` versus `quizKeys`. The first raw `こ.える` survives shared-stem grouping; full queued/displayed key is `こえる`. Only explanatory prose/source notes changed, not selected rows or selector input. Grok independently objected to the same sentence as jargon, not the technical mechanism. |
| Starter 聞 note loses practical ask/listen examples and introduces editor prose | Resolved; Grok confirmed | Restored 音楽を聞く / 先生に聞く, removed entry-number prose and reconciled both 聞く article sections. Official/legal 聴く questioning remains qualified against JMdict1591110 sense3; 訊く is separate2843441. Claude/GPT confirmed the revised lexical boundaries. Grok's statement that 聴 “now agrees” describes consistency with the revised passages: 聴 itself was unchanged in this correction. |
| Frozen-metadata/priority-tag jargon in 羅/肖/肢, unclear textile reading and 足 transport sense | Resolved; Grok confirmed | Recognition versus practice is stated plainly; 薄物 hasうすもの; standalone textile羅/ら is distinguished from wholeもうら/られつ. 足 transport means a ride/means of transport, not 肢. Literal `source-only here` row markers remain for the existing auditor. |
| 四肢 appears unqualified in 四's starter common words | Resolved; Grok confirmed | Added anatomical/formal cue consistent with the word article. This is teaching register guidance, not a claimed JMdict register flag. |
| 耐震工事 sentence lacks exact-headword attestation | Resolved as a productive-combination explanation; Claude/Grok confirmed | No exact headword in the pin and no later exact public attestation was obtained. Full 耐震1410370 and 工事1278130 establish components, not a quoted sentence. Text explicitly explains the productive noun combination and avoids an engineering guarantee. Neither reviewer proved the original sentence ungrammatical. |
| Kanjipedia-only readings/uses could not be independently retrieved | Partially resolved as an evidence-access limit, not a remaining teaching defect | Author-inspected character and lexical observations were supplied and attributed. Claude accepts them with retrieval limits; no denied fetch was retried. 翁 Noh-mask/ceremonial use rests on the supplied lexical observation, not JMdict1576720. Frozen 聴 headstrong/naughty glosses are not asserted as teaching. |
| 経典 framed as Buddhist-only | Resolved; Claude confirmed | JMdict1251620 includes other religious scriptures. Widened the comparison, without adding unrelated coverage. |
| 肝 カン ledger reason discusses 肝心/心 instead of allocation | Resolved in source records; scope limitation retained | Corrected the reason. Claude explicitly did not inspect the updated disposition file during confirmation; GPT received and inspected the complete 69-file packet including the updated records. Do not treat Claude's “per your statement” as independent verification. |
| 羅馬 citation could better support wholeローマ | Resolved optional suggestion; GPT confirmed | Added the actual supplied Kanjipedia lexical URL. Whole spelling support is not evidence for a constituentロ reading. |

Claude's followup shorthand “the header lists only ラ” must be read as the
recorded standard-reading field, not the entire entry. The supplied record also
lists additional outside-table あみ/つらなる/うすぎぬ. Frozen うすもの is independently
supported by JMdict1690510. The source ledger and learner text preserve these
layers; the original report is not rewritten.

## Optional and withdrawn suggestions

- Claude's 肥やし `Nを肥やしにする` concern was withdrawn as a defect: topical/
  additive も and 自分の do not invalidate the pattern. An extra note is optional.
- Extra 肥える wealth example or replacing the dictionary-supported cat example
  with 太る, additional 忍耐 object/する examples, 肝心の, bare 耐震の, official 聴く,
  stronger 羅列 listing nuance, and additional 選択/選択肢 contrast remain optional,
  not necessary prerequisites to these articles' stated questions.
- New links from unchanged `words/選択.md` and `words/脂.md` are optional; neither
  is a missing required reciprocal mapping. No unrelated expansion was made.
- Exposing quiz-exclusion rationales in learner prose is optional. Exact paired
  senses and occurrence evidence remain in the contributor records.
- The pre-existing 太 reading-table separator style and other unassigned old
  prose are not represented as newly reviewed or fixed.
- Grok's further Latin羅 example, 聴/訊く note, 聖地 slang and residual wording
  polish remain optional. None is needed to resolve the original findings.

## Contribution comparison, not model ranking

All three reviewers shared the same initial sample. All found the 太る rarity
defect. GPT uniquely established the two sampled meaning ambiguities and exact
stem/key mechanism. Grok's wording objection overlaps the same 肥 passage but
does not independently identify that mechanism. Claude uniquely identified the
試聴 lexical-identity defect and the narrower optional 経典 scope correction.
Grok supplied the practical 聞 examples/consistency, 足 explanation, reading aids,
and starter 四肢 register concerns.

耐震 attestation was mentioned in Claude's optional observations and in Grok's
unresolved finding; different labels do not make it unique to Grok. Source
retrieval limitations overlap across the reports. This is evidence about the
bounded shared sample, not a general model benchmark or native-speaker test.

## Candidate checks and exact scope

The corrected runtime difference is 40 additions (10 kanji, 20 words, 10 strokes)
and 21 modifications, no removals. Manifest content version `7a683778b1bd8b4c`,
SHA256 `6c9df2898ac31e6bebcc8dbf1996e37b64ee98852debf88c1447d58333a390b9`,
binds 10,766 runtime files. Four checked packages contain 10,767 files including
the manifest. Final package total is 38,378,370 compressed bytes.

Exact-base audit, structural validation, quiz safety, raw reading options and
package checks pass. All 30 new articles have zero lint errors and exactly two
source-verified alternate-primary-array warnings. Raw legacy lint remains
11 inherited errors and 64 warnings: 62 inherited plus those two. The exact
base had 11 errors and 69 warnings. The current auditor checks exact alternate
spellings, selected senses, primary array preservation and reciprocal links;
the old warning text is not suppressed or relabeled as a clean global gate.

The first corrected audit rejected replacing the required literal `source-only`
row marker; it was restored without undoing the plain-English explanation.
That failed output is retained. The first focused regression adapter read
B186's ledger and stopped at its pair assertion; the corrected B187 run
completed. Neither failed attempt is represented as passing.

There are 244 complete pinned families, 25 frozen reading dispositions,
16 selected rows and 14 queued card-scoped keys. The 41 reciprocal mappings
are 23 direct support plus 18 supplementary, with zero newly activated baseline
pairs. Primary arrays stay unchanged for たえる/耐える, 聞く/聴く and 太る/肥る;
聴す is search-only recognition evidence, not a mapped support word.

The focused actual-initial/current two-pair regression covers four directions,
800 full and 800 partial draws, zero corrected forbidden hits. Sparse pools
retain two wrong choices. Full-pool hits were 肝→臍2, 臍→肝2, 肝心→主要4 and
主要→肝心46 before correction, all zero afterward. Each sparse direction was
100 before, zero after. This differs from the all-29-exclusions-removed
counterfactual, which has 11,600 full and 5,800 partial draws.

The unfiltered label dossier contains 1,888 indexed word/title records across
47 targets and 4,700 samples, not necessarily unique English strings.
GPT's confirmation notes unchanged 主要 options for 重要/重大 as an older-card
overlap outside the repaired pairs, not leakage or a claim that the entire
corpus is ambiguity-free. Kanji proof covers39 pairs,117 partial fixtures and
48 full targets. The20 word-reading targets/2,000 draws bind all5,579 word
files and the corrected manifest; five older しし targets and22 reverse kanji
reading checks show no newly drawable attested wrong key in tested cases.
Exposure separately retains six latent collisions and two additional name-only
one-holder cases, with zero production/Starter/non-name one-holder hits.

No new checked rare Han occurs in the30 new articles. Ten stroke hashes match
the pinned source/converter. No new word JLPT level is guessed. Full source
membership and prior baseline preservation are verified mechanically, not
reclassified as fresh linguistic review.

## Limits and publication boundary

At review closure, B187 remains unpublished: 888/1,228 additions delivered and
340 absent, ten of which are accepted local candidates. All three confirmations
are accepted; publication is still pending. Exact source/tool hashes and Python selector ports are not native
execution, device rendering, native-speaker approval, arbitrary-pool safety,
nanori correctness or whole-set Android acceptance.

Source observations are attributed to author retrieval; confirmations had no
fresh external retrieval. Short source clauses and paraphrases are retained,
not full scraped dictionary pages. Historic source pins and original reports
remain intact. Public exact-SHA CI, immutable ZIP, package-release integrity,
durable receipt and issue checkpoint are separate publication requirements.
Legacy aggregate ZIP limits warn only under the December-1 owner decision;
per-package/per-file/task-media/export-safety limits remain hard.
