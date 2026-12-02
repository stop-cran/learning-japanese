# B186 review reconciliation

Snapshot: initial `2f392d076c0de131276b39184d9d606e1e0706d6`; revised and accepted
`3bff6cf29b029db71a60b70a6d2d5935fd8a461e`; accepted base and selection base
`aa067f4fb4a281bd8e287c1144fd780990c03a2d`. No uncommitted teaching is included.
Publication and its receipts are separate.

Scope: ten new kanji (糾 紋 紛 紡 累 紳 網 繁 繊 罷), nineteen new words
(糾弾 紛糾 指紋 家紋 紛失 紛れる 紛らす 紛らわしい 紡ぐ 紡績 累積 累計
紳士 網戸 通信網 繁栄 繊維 繊細 罷免), and changes/dependencies in nineteen
existing kanji (弾 指 家 失 績 積 計 士 戸 通 信 栄 維 細 免 茂 煩 雑 辞)
and three existing words (茂る 煩雑 辞める). All reviewers received the same
identified new-article sample, source access and rubric. The consistency facet
also covers counts, navigation, manifest integration, options and exclusions.
Unchanged comparison articles supply evidence, not whole-repository approval.

Verdicts: **correctness CLEAN; consistency/quiz safety CLEAN; scoped coverage
CLEAN; comprehensibility CLEAN** for the assigned scope. CLEAN means no
actionable defect or consequential unresolved claim was established, not
exhaustive correctness. Inherited gaps are not cleared.

## Review identity and execution

The actual requested, dispatched and response families agree:

| Reviewer | Assigned facet, including scoped coverage | Initial responses / failed calls | Confirmation responses / failed calls |
|---|---|---|---|
| Claude Sonnet 5.5 | Correctness | 74 / 1 | 26 / 0 |
| GPT-6.2 Sol | Consistency and meaning/reading quiz safety | 166 / 13 | 99 / 0 |
| Grok 4.7 | Comprehensibility | 130 / 4 | 87 / 9 |

Reviewer processes were serial. Initial Claude made one two-call response with
at most two concurrent reads. Its failed original trace is preserved as
noncompliant, not retroactively cleared. The original reviewer then completed
a full serial correctness replay of all current articles and common evidence,
not merely a diff check. Both other initial runs and all confirmations passed
the one-call-per-response and one-active-call trace checks.

Each initial run returned all 29 common new articles completely. Each
confirmation returned all 25 required common payloads, including current
articles, the diff, comparison articles, all 218 full families and attributed
source evidence. GPT returned all 80 confirmation payloads, including 3,113
unfiltered label rows and membership for 67 targets. Grok's nine failed
confirmation calls requested ranges beyond the end of family files; complete
returns were nevertheless verified from successful ranges. No failed call is
deleted or relabeled successful.

Claude's confirmation reports 27 files; the trace establishes 25 common
payloads. Grok's prose groups the new 紳士 article with reused text; the actual
membership remains nineteen new words, including 紳士, and 22 reused articles.
Initial GPT prose misstates the baseline lint count; its later confirmation
and exact proof establish **14 errors/76 warnings before, 14/71 after**.
Original reports are retained unchanged. These are reporting discrepancies,
not changes to source membership or evidence delivery. Hashes/ranges establish
returned bytes, not comprehension.

## Findings and reconciliation

| Finding and evidence | Disposition | Result and boundary |
|---|---|---|
| GPT: moderate, meaning safety. Bare 紛れる drew 溶け込む “dissolve into; blend in,” 浸る “be immersed; be absorbed in,” and 凝る “become stiff; get absorbed.” Initial label IDs L2006/L1953/L0754 and complete entries 1505010 s1/s5, 1546090 s2, 1362570 s2, 1239070 s2 establish the overlap. | **Resolved** | `words/紛れる.md:8` adds three direct exclusions. Corrected exact forward/reverse witnesses contain no forbidden hit. This does not claim general Japanese synonymy. |
| GPT: moderate, meaning safety. Bare 紛糾 drew 対立 “opposition; confrontation,” L1247; entries 1505040 s1 and 1410290 s1 support the dispute/confrontation branch. | **Resolved** | `words/紛糾.md:8` adds the direct pair, verified in both directions. The original modeled reverse limitation is superseded only for the exact reproduced witness. |
| All three: minor, references/comprehensibility. 紛 and 罷 Notes pointed “below” to preceding reading rows. | **Resolved** | Both now say “readings table above.” No source sense or reading changed. |
| Claude/GPT, also Grok's optional section: minor source-label defect. 糾弾's citation labeled the 糾 character URL as the word. | **Resolved** | The footer names Kanjipedia, 糾; JMdict 1230180 remains the word evidence. |
| GPT: minor source/navigation defects. Substantive 通信 mentions lacked its existing article link; 信 omitted 1433330. 紛らす and 紛れる footers omitted explicitly taught senses. | **Resolved** | Both 通信 links and 1433330 are added. 紛らす cites senses 1–2 and 紛れる cites 1, 2, 4, 5. Definitions and whole constructions remain source-bound. |
| Grok: minor comprehensibility. 糾 compared 正す/質す without the shared reading and could imply a strict spelling wall. Entries 1320660/1376630/1610220 qualify the distinction. | **Resolved** | All three are explicitly ただす. 正す is ordinary for rectify and irregular in the usually-kana inquiry/ascertainment families. The long caveat moved outside the table. |
| Grok: minor scoped coverage; GPT's optional section independently identified the same issue. 累's title included trouble without a usable recognition example. | **Resolved** | Existing complete entry 1957080 supplies recognition-only noun 累/るい, trouble or harmful involvement. No new kun, practice card or invented compound is introduced. |
| Claude F1: minor, low–medium-confidence UNVERIFIED adult-male use of 紳士 after a denied independent fetch. Original author evidence and the exact lexical link already covered it. | **Partially resolved; retrieval limit remains** | Local attribution now explicitly identifies Kanjipedia for respectful adult-male use, separately from JMdict “gentleman.” Original reviewer accepts bounded correctness and no consequential unresolved claim. No fetch was retried or bypassed; author evidence is not independent retrieval. |
| Claude F4: low-confidence naturalness concern about the author-written daily-score 累積 sentence. The review did not establish a grammar error or a ban on score usage. | **Resolved by replacement** | `累積赤字が増えている。` uses the actual Daijisen compound. The article distinguishes its modifier from the sentence's intransitive verb and preserves transitive/intransitive guidance. Only the compound, not the entire new sentence, is attested. |
| Claude: optional subject-bearing English translation for 紡ぐ; Claude/GPT: optional 紋 footer entry 1957010. | **Resolved** | “I spin yarn from wool” and the existing crest/pattern family citation are added. Grok confirms that adding an English subject is not a defect in the Japanese. |
| Grok's initial limits: 累1957080, 苦し紛れ1685060 and 罷り通る1849240 not located. | **Resolved as an evidence-discovery gap** | All were already in the initial packet. The complete confirmation families were returned and the original reviewer confirms their relevant senses. No newly invented source claim is inferred from initial non-discovery. |

Confidence is high for the sampled four-pair exposures, local reference/citation
defects and corrected source matches. The old 累積 sentence's idiomaticity was
not established either way. The lack of independent external retrieval stays
explicit; neither source reputation nor reviewer agreement substitutes for it.

## Optional and unsupported suggestions

- Grok's spun-yarn example, primary-spelling link labels and remaining long
  table cells are **optional**. 紡績 already explains the abbreviated spun-yarn
  noun; 繁/罷 already explain the retained primary spelling. The consequential
  糾 warning was moved. No extra example is manufactured for a quota.
- Grok's proposed 士 note is **optional**, already covered by 紳 and 紳士.
- Claude's new 罷/署 phrasing note is **optional**, not a demonstrated defect.
  The current passage compares character meanings; it does not license 署 as
  a standalone replacement for 署名. The linked 署 article explicitly explains
  signing and office compounds. No source rule restricting the character to
  only the office sense is adopted.
- Claude's new 紛らわしい note is **optional/unsupported as an error**.
  The article calls 紛らす a “related verb,” not its derivational source, and
  warns learners to retain わ. The complete related 1504980/1505000 entries
  do not justify rewriting that sentence as a false etymology claim.

## Contributions, without a model ranking

Unique useful observations in this common sample: GPT established four
sampled meaning ambiguities and missing substantive 通信 links/sense citations;
Grok established the usable ただす spelling qualifications; Claude raised the
specific 累積 example/evidence concern, 紳士 attribution concern and 紡ぐ English
translation. These last concerns differ in evidentiary strength and are not
all established linguistic errors.

Shared observations include both backward references (all three), the 糾
source-link label (including Grok's optional section), the 累 trouble branch
(Grok finding and GPT optional), and 紋's footer (Claude/GPT optional). Changing
severity or placing a note under Optional does not make it a unique discovery.
Assignments differ, so this is not a general model benchmark.

## Exact evidence and integration

The correction changes 14 learner articles, four source files and the
regenerated manifest. Original titles, readings, levels, primary identities,
written-kanji arrays and selected practice keys are preserved. Only two
selector headers change: four added direct word exclusions.

- Exact initial/current meaning evidence: eight directions, 1,600 full and
  1,600 partial draws, zero corrected forbidden hits. Sparse pools retain two
  eligible wrong options rather than reintroduce an excluded pair.
- Wider corrected evidence: 54 word pairs, 21,600 full and 10,800 partial
  draws; 51 kanji pairs and 153 partial fixtures/30,600 before-after draws;
  57 full-pool kanji targets/5,700 draws. Guards are direct, not transitive.
- Committed word-reading evidence binds all 5,559 word files, nineteen
  targets/1,900 draws; no attested reachable wrong key. Ten reverse meaning
  prompts and ten reverse reading checks have no newly exposed collision.
- Four reading probes compare captured and corrected target metadata on the
  same current corpus: 74 named two-state cases/7,400 draws. This is not a
  complete historical-corpus replay. Three raw fallback-superset warnings
  remain, separately explained by curated choices filling the actual slots.
- The unfiltered dossier contains 67 targets, 6,700 samples and 3,113 labels.
  Promotion flags describe a guards-removed counterfactual, not a complete
  initial-to-corrected ranking difference.
- Canonical audit: 42 reciprocal mappings, 22 frozen rows, fifteen selected
  rows and thirteen scheduled keys, 218 complete inspected families. Three
  selected 紛 rows share the normalized まぎ stem. Recognition reuses preserve
  茂る, 煩雑 and 辞める; absence of priority tags is not a rarity judgment.
- Structural validation and package checks pass; all 10,726 committed runtime
  hashes match manifest `ad72b8b0d5fda48b` (SHA-256
  `de36a705ae9723213a3846391662219c30fbd51e5c165e612ced76607d27e81b`).
  Four packages contain 10,727 files including manifest, totaling 38,327,473
  compressed bytes. Raw Git hashes, canonical LF manifest hashes and review
  extract hashes are separate. Existing 免 remains CRLF.
- Base lint is 14 errors/76 warnings; candidate is 14/71, with no error or
  warning in the 29 new articles. The retained 紡/糸 token warning compares an
  operation with its material. No raw diagnostic is suppressed.

Unchanged-main integration preserves all 61 reviewed runtime paths and both
frozen source inventories. The source set has 878 published additions before
this batch and 888 in the still-unpublished reviewed tree. No merge or re-root
was required. The initial 214-family packet, all original reports, twenty
initial proof/source captures, failed draft and six-option intermediate remain
separate from corrected evidence.

Limits: supplied pinned excerpts and author-attributed external observations,
bounded Python ports, named pools and changed-passage review only. No
native-speaker, phone, native-selector, arbitrary/multiple-borrow pool,
live-loader, font or whole-set acceptance. No checked rare Han occurs in the
29 new articles; inherited U+2EAF in 績/細 is preserved. User-directed Android
font work follows all N1 authoring and final reconciliation. Package/per-file/
task-media/export safety remain hard; legacy ZIP aggregate warnings do not
block publication. No actionable or consequential unresolved B186 claim
remains; publication still requires its own signed delivery and exact receipts.
