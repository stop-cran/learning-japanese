# B188 review reconciliation

Snapshot: `fec69a37d630943e404762f99901298a14da9043`, against initial
`ecfe3a020ddd8b4be6457f8d82250f97abfed49f`. Committed content only; base
`a26b5a1ca664a251ac3af8e13f4674388526ef18`. Substantive corrections are
`0302e4c5a6d08f763aaedb6e6ef6e1cbcf17a0ad`; the final source-only commit
clarifies baseline lint accounting without changing runtime bytes.

Scope: ten new kanji, twenty new words and nineteen reused articles, with
eighteen article corrections. Actual request/dispatch/response families agree:
Claude Sonnet5.5 correctness, GPT6.2Sol consistency/quiz safety, Grok4.7
comprehensibility, each including scoped coverage. Initial reviewers had the
same complete thirty-article sample and source access. Their findings were
blind to one another; confirmations reused the original sessions. All reports
and traces remain preserved, including unsuccessful attempts.

Verdicts: **correctness CLEAN; consistency/quiz safety CLEAN; comprehensibility
CLEAN; scoped coverage CLEAN**, within the assigned learner-content scope.
These are reconciled editorial verdicts, not an exhaustive correctness or
native/device guarantee. The separate auxiliary-file delivery gate is not
green; its precise limit is recorded below.

## Findings and dispositions

| Origin | Severity/facet | Passage and demonstrated impact | Disposition and evidence |
|---|---|---|---|
| Claude D1 | Minor; correctness | `words/脅す.md`, second example: “threatened into revealing” asserted compliance absent from the Japanese. | **Resolved.** Translation now describes an attempt and explicitly leaves the outcome unstated. Full correctness replay confirms the construction and translation. |
| GPT meaning finding | Moderate; quiz safety | `words/胴.md`, title/Meaning: sampled 額 “frame; amount” can answer the drum-frame sense. | **Resolved.** One direct 胴/額 exclusion. Full1454010 s3 and1207500 s1 support ambiguous displayed English, not Japanese synonymy. Actual-initial/current full hits17→0 and13→0; partial hits100→0 in each direction.400 full and400 partial draws; sparse choices remain sparse. |
| GPT navigation finding | Minor; consistency | Eight explicit comparisons lacked links across seven articles. | **Resolved.** 肺 kanji linksはい; 肺 word linksはい/胸; 肺炎→病気, 店舗→商店, 胴→どう, 行脚→散歩, 舗装→敷く. The original prose undercount is corrected, not copied. |
| Grok1; Claude O1 | Moderate; coverage/comprehensibility | 胆's organ gloss lacked an example, while 肝's alternate-spelling explanation used mapping/sense-number jargon. | **Resolved.** 胆のう/たんのう is grounded in1419050; 大胆/落胆 are identified as figurative. 胆/きも's gallbladder/spirit recognition is distinguished from the practised courage mapping1214630 s2. The organ branch is not inferred from the 肝 entry's liver/innards sense. |
| Grok2 | Minor; coverage/comprehensibility | `words/脅かす.md` taught frightening and endangering but showed only endangering. | **Resolved.** A brief cited Daijisenおびやかす s1 clause contrasts person-intimidation with the two endangering examples. Only the lemma marker is expanded; reading and sense labels are explicit.1578075 corroborates the intimidation/endangering distinction. |
| Grok3 | Minor; comprehensibility | 脚/腸 table cells used authoring-process terminology instead of usable learner guidance. | **Resolved.** Plain recognition/practice wording retains the actual words/readings, usually-kana qualifications, the literal source-only marker and 脚気's not-a-rarity-judgment qualification. |
| Grok4 | Minor; coverage/comprehensibility | `kanji/行.md`'s old summary restrictedアン to Buddhist/old use, contradicting the updated tour example. | **Resolved.** The summary permits the nonreligious tour sense supported by1281900 ss1–2. |
| Claude U1 | Initially unverified; correctness | 胞 “cell; womb” was questioned because frozen English glosses omit those words. | **Resolved for the bounded claim.** The replay inspected the attributed character observations and complete pinned families. The body presents a womb association; missing frozen glosses are not a contradiction. Independent live retrieval remains unavailable. |
| Claude U2 | Initially unverified; correctness | 脚's supporting-leg use relied partly on character evidence not read initially. | **Resolved for the bounded claim.** The replay checked frozen supporting/base glosses, full applicable families and attributed observations. No rigid English foot/leg spelling partition is asserted. |
| Claude O2/O5; Grok optional wording | Optional polish | 脅威's pattern note and competitor gloss, 胴's vague historical aside, 胴体's “Letters,” and 肝's new 胆 comparison. | **Resolved where changed.** The note matches脅威に感じる, the competitor is seen “as a threat,” the vague aside is removed,文字 is “characters,” and 肝 links胆. These do not imply broader linguistic defects. |

The initial and corrected article sets retain ten kanji, twenty new words,
nineteen changed reused articles,39 reciprocal mappings,19 frozen reading
rows,16 selected rows and15 card-scoped offered keys. Primary identities,
levels, reading metadata and original exclusions are preserved. No new word
is assigned a guessed JLPT level.

Optional: additional 老舗/ろうほ, figurative 行脚 or 大胆 contexts, extra
子/鼓 reading examples, dual spelling labels and kana spacing remain
nonblocking. A second 胞 word article is not required: 細胞's validさいほう
mutation was independently found unsafe before initial review and the
unreviewed runtime word was withdrawn. Both readings remain recognition
information. Grok's optional reference to 胆（い）is not present in the
reviewed card and is not adopted as teaching or a frozen reading.

## Actual review delivery and process limits

| Stage | Actual model | Responses | Max tools per response / concurrent | Unsuccessful calls | Exact returned scope |
|---|---|---:|---|---:|---|
| Initial correctness | claude-sonnet-5.5 |65|2 /2|1|All30 shared articles; noncompliant seriality preserved |
| Initial consistency/quiz | gpt-6.2-sol |220|1 /1|12|All30 shared articles |
| Initial comprehension | grok-4.7 |72|1 /1|3|All30 shared articles |
| Full serial correctness replay | claude-sonnet-5.5 |26|1 /1|0|All25 common confirmation payloads |
| Consistency confirmation | gpt-6.2-sol |88|1 /1|1|72 of73 supplied confirmation payloads |
| Bounded coverage attempt | gpt-6.2-sol |2|0 /0|0|No new reads or evidence |
| Comprehension confirmation | grok-4.7 |109|1 /1|18|All25 common confirmation payloads |

All reviewer process intervals are serial. The initial Claude two-tool
response is not retrospectively relabeled compliant; the later full replay
supplies the required serial correctness review. Its report says “every
confirm-*” file, but the trace establishes25 required common payloads, not73.
Those common files contain all49 complete new/reused articles, eight
comparison articles, the eighteen-article diff, all244 full pinned families,
frozen metadata and attributed external observations.

**The strict73-file consistency delivery gate remains failed.** GPT made
one misaddressed request at the session-state root instead of the authorized
packet directory. The attempted completion made no tool calls because the
reviewer declined to retry; its report adds no evidence. Do not retry again.
`confirm-ledger-requiredReciprocalPairs.txt` is still not claimed as read.

This is a bounded redundant-extract limit, not a missing learner article,
dictionary family or distinct source claim. GPT fully received both the23
support mappings and16 supplementary mappings, all common learner/source
payloads, and all2,721 printed meaning labels with target memberships.
`b188_reconcile_coverage.py` verifies those returned mapping lists equal the
current committed lists, and the fresh current-tree audit verifies all39
required pairs and their exact set equality. That author mechanical check
does not become independent linguistic review. GPT's substantive verdict
remains CLEAN with the extract limit explicit; no consequential unsupported
count or learner claim remains solely dependent on the unread duplicate.
The original failed traces are retained, not rewritten to create a green gate.

Grok's18 confirmation failures are out-of-bounds range probes, not denied
access. Exact full or joined-range returns nevertheless cover every required
common file. No identical failed request was repeated in that confirmation.
No denied external URL was retried; no permission was expanded. Initial
failures, including repeated basename attempts at different/incorrect paths,
remain in their traces; no blanket claim that every initial failed request
was unique is made.

## Source, mechanical and delivery boundaries

- The short Daijisen intimidation clause was actually inspected by the author.
  Reviewers received attributed notes, not a fresh successful web retrieval.
  Its exact external wording is therefore not independently reverified;
  pinned1578075 corroborates the intended sense.
- Characterトウ is not evidence that the standalone noun胴 has lexicalとう.
  The inspected1454010 noun family listsどう only. No false grading was
  established, but universal non-attestation is not claimed.
- The exact base has five errors/72 warnings. The reused draft retains five
  errors/69 warnings; missing-Metadata warnings on店,行 and足 are removed.
  Three verified alternate-primary-array warnings yield a raw combined5/72.
  The initial source wording conflated remaining and base counts. The separate
  source-only correction and37 preserved partial packet files record this.
- Exact reused-passage checking caught 肝's unrecorded missing final newline.
  Restoring the baseline EOF made the actual change match the recorded Notes
  replacement. The first pair-regression invocation lacked the local legacy
  module setup; the existing wrapper then ran the actual regression.
- Raw reading-options exit1 is retained: its static 膜/ばく fallback set
  over-approximates already-filled curated slots. Six exact modeled pools,
  22 one-holder cases and600 samples reconcile that diagnostic. Ten latent
  collisions remain. Ports and samples do not certify arbitrary future pools.
- Final manifest `dff532232c0f4032` binds10806 runtime hashes. Packages contain
  10807 files and38,427,201 compressed bytes. Word-reading evidence binds5599
  actual word files;20 targets/2000 draws and four reverse cases have no
  reported problem. Meaning evidence covers39 word pairs,34 kanji pairs and
  46 full-label targets; ten older meaning prompts and six reverse reading
  cases show no new collision.
- Hashes, returned ranges and model records establish evidence delivery,
  not comprehension, native-speaker approval, phone rendering or native
  selector execution. Untouched baseline text is not globally approved.
- No new checked rare Han occurs in the thirty new articles. The owner-directed
  Android font additions remain after all N1 authoring and final reconciliation.
- This is local acceptance, not delivery. Signed fast-forward publication,
  exact-SHA CI, immutable ZIP comparison, public-package verification and the
  durable receipt/checkpoint remain required. Legacy ZIP guards warn only;
  package/per-file/task-media/export-safety limits remain hard.
