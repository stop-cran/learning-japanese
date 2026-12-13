Snapshot: 48fe19a6a4036a0a7004b32925c8070e9ae2eec9

Independent consistency/quiz-safety and scoped-coverage review, R1. Model: GPT-6.1 Sol (`gpt-6.1-sol`). Reviewed against tree e640978bf6028db44cd2a8a622742298b2c26800 and base bd649f2008fc9d48be8883d065ffb434cf2656df, as identified by the frozen packet. No commands, validation execution, regeneration, edits, Git operations, external publication or other agents were used. All execution results below are supplied evidence, not executions by me.

## Result

No actionable introduced defect found in the fifteen article scopes. The recognition-only allocation and the eight explicitly one-way Type alternatives are consistent with the supplied sources, displayed prompts and observed installed grades. One comparative-evidence defect needs correction if the Type packet is to demonstrate the effect of this batch's main retained change: its control does not remove any of the eight new retained declarations. This does not invalidate the observed installed grades or establish a runtime bug.

`CLEAN` below means no defect found within the assigned article/passages and direct interactions, not exhaustive application, linguistic, font or publication certification. Coverage means the authored scope/allocation is reasonably supported, not that every possible reading is exercised.

| Path | Consistency / quiz-safety | Scoped coverage | Basis |
|---|---|---|---|
| `kanji/勺.md` | CLEAN | CLEAN | Identity, three strokes, radical 勹, source-backed ladle/measure explanation, recognition-only シャク and reciprocal 一勺 link agree. Empty reading projections avoid the attested せき trap. |
| `kanji/只.md` | CLEAN | CLEAN | Identity, five strokes, radical 口, attributed structure accounts, recognition-only ただ and source-only シ are distinguished; reciprocal 只今 link and donor-risk explanation agree. |
| `words/只今.md` | CLEAN | CLEAN | ただいま family, greeting/time senses, aliases versus primary spelling, eleven exclusions, eight incoming Type exceptions and three deliberate non-exceptions are explained without claiming global interchangeability. No outgoing alternatives is justified by the greeting clue. |
| `words/一勺.md` | CLEAN | CLEAN | いっしゃく, approximately 18 ml, narrower active sense versus historical/area discussion, 一/勺 links and two conservative measure exclusions agree. No outgoing alternatives is justified. |
| `kanji/一.md` | CLEAN | CLEAN | Changed 一勺 example/link/source citation matches the new word and its いっ reading interaction. No broader reallocation implied. |
| `kanji/今.md` | CLEAN | CLEAN | Changed 只今 example/link/source citation matches ただいま and the 今 component; unrelated retained material is not re-cleared. |
| `words/ただ.md` | CLEAN | CLEAN | Added 只 navigation is supported by family 1538900 and preserves the kana-primary identity and spelling caveat. |
| `words/今.md` | CLEAN | CLEAN | “now” plus noun/adverb/time permits 只今's present-time sense; explicit one-way declaration and explanation agree. |
| `words/現在.md` | CLEAN | CLEAN | “the present; currently” plus time/adverb permits 只今; kango/wago does not distinguish the displayed Type prompt. |
| `words/さっき.md` | CLEAN | CLEAN | “a moment ago” plus noun/adverb/time fits 只今's attested just-now sense; acceptance is prompt-level, not a claim about register in every sentence. |
| `words/先程.md` | CLEAN | CLEAN | “a short while ago” plus noun/adverb/time overlaps the same attested sense; the fuller article retains usage distinctions. |
| `words/すぐに.md` | CLEAN | CLEAN | “immediately; right away” plus adverb/time fits the immediate-response sense of 只今. |
| `words/早速.md` | CLEAN | CLEAN | “at once; without delay” plus adverb/time/action is compatible with 只今's immediate-action use; the added note does not erase contextual differences. |
| `words/まもなく.md` | CLEAN | CLEAN | “soon; shortly” plus adverb/time fits the source's in-a-minute/shortly/soon sense, rather than relying merely on vague temporal association. |
| `words/直.md` | CLEAN | CLEAN | “soon; before long” plus adverb/time/multiple-readings does not supply a reliable distinction from 只今's imminent-time sense; the exception is explicit and one-way. |

## Actionable evidence finding

**E1 — Medium evidence severity; high confidence. Type comparison is a no-op for the actual changed declarations.**

Location: `b240-48fe19a6a403-type-r1/report.json`, `targetMetadata`, `changes: []`, `gradeChanges: []`, and the limit saying “The control removes only the declared targets' Type declarations from the current draft”; corroborated by both complete 64-case stdout files. The targets are 一勺 and 只今, neither of which declares a typing alternative. The actual additions are on 今, 現在, さっき, 先程, すぐに, 早速, まもなく and 直. Both stages still grade those eight prompts with input 只今 as `Alternative`.

Impact: this packet demonstrates the installed acceptance behavior, exact/kana/reverse negatives and selected controls, but it does not demonstrate that adding the eight retained declarations caused those eight acceptances. Identical stages cannot serve as an ablation of this batch's principal retained behavior change. This is not evidence that the articles or grader are wrong, and the report's narrow control limit is disclosed rather than concealed.

Remedy: have the authorized executor compare installed content against a control removing precisely the eight newly added `[只今]` declarations while retaining the two new word cards and all other fields. Record the eight `Alternative` versus `Wrong` outcomes and unchanged selected controls, bound to the same snapshot/input identities. Alternatively, describe the existing evidence strictly as installed-behavior checks, with the retained-declaration differential explicitly UNVERIFIED. No article edit follows from this finding alone. I did not perform or regenerate this experiment.

## Substantive review observations

### Identities, navigation, integration and mappings

The four full new articles consistently separate kanji readings from whole-word readings, historical/source forms from active word identities, and dictionary evidence from authored examples. I found no mislabeled local destination in the inspected article links. All four required pairs are reciprocal in the article text and declarations: 勺–一勺, 一–一勺, 只–只今 and 今–只今. The added ただ→只 link is recognition/navigation, not a new selected 只 reading question.

The snapshot distinguishes raw-blob hashes from normalized content hashes; the retained 今 card's CRLF normalization is not itself a mismatch. The recorded retained diff is 14,926 bytes with raw SHA-256 2322083397798252749267522b5a8b119c176bbb146ce5715229265b48a8c14b. Supplied audit evidence records two new kanji, two new words, eleven changed reused articles, four required reciprocal pairs, no activated baseline pairs, fresh manifest and preservation of runtime fields outside recorded changes. Its content version 37f9b149db3cfcdb and manifest SHA-256 fdd1ba0c05446c8663b8face33c2daecc6c72eaef5b209e22edb83a7386bc98d agree with the installed Type/reverse-word reports. This supports integration; I did not independently hash repository blobs or rebuild a manifest.

The supplied global pairs summary reports no required/frozen absent pairs and no failed directions (2,457 active required pairs, 810 frozen active, 3,264 article blobs checked). The link report records 119 local checks and HTTP 200 external destinations. HTTP reachability is not claim support; I judged the dictionary/publisher extracts separately. The reverse-word source screen reports no retained-primary written-form claimant whose attested reading collides with newly added whole-word donor keys いっしゃく or ただいま. That is a pinned-source join, not an exhaustive semantic or runtime proof.

### Reading allocation and other claimants

Keeping 勺 シャク and 只 ただ as recognition examples, with both new kanji's quiz reading arrays empty and 只 シ source-only, is coherent and preferable to introducing a false-choice question merely to fill a coverage cell. 一勺 and 只今 provide lexical recognition support, not a claim that the corresponding bare-kanji questions became safe.

The supplied initial native preselection report actually contains 勺 シャク questions offering attested せき: all 128 draws in each of fifteen セキ two-card pools, including 席. That directly supports the stated target-question hazard. It also contains 只 ただ versus 暫 しばらく; the supplied historical-reading extract explains why treating every such form as certainly wrong is unsafe.

The 但 ただし→ただ and 徒 あだ→ただ hazards are linguistically supported by complete family 1538900, which lists 但 and 徒 among rare written forms of ただ. The B204 counts (12/64 and 5/64) are reported in publisher evidence, not independently re-executed or reproduced by the R1 preselection protection set I inspected. Recognition-only 只 removes the new ただ donation mechanism; do not describe the narrower R1 preselection screen as a fresh reproduction of those two historical rows.

The inherited 竜 and 錯 rows remain inherited defects, not successful acceptance cases and not reasons to expand this batch. The corrected report preserves 竜 at 7/128 N1 collisions in both published/proposed decks and its eight リン pairs at 128/128. It preserves 錯 at 4/128 in both N1 decks and fourteen おく/そ pair pools at 128/128. The initial proposed 16/128 竜 and 8/128 錯 results are not the corrected snapshot; first-recorded collision output cannot establish the cause of every changed initial draw. Unavailable draws are unavailable, not passes.

The installed new-kanji reading stdout selects zero questions, consistent with the empty projections. It therefore supplies no passing reading-question draws for either new kanji. The word-reading stdout does exercise both new words across four pools (64 per word/pool) without a protected reading appearing as wrong: しこん and publisher-attested いっせき are not drawn. Sparse three-choice outcomes are disclosed, not four-choice successes. I did not equate historical たたいま evidence with a demonstrated modern false distractor.

### Type declarations and the 43-match screen

I applied the supplied content-format rule to the entire shown clue, rather than assuming dictionary overlap creates universal equivalence. The Android source at fb79ecd86659, `WordQuizScreen.kt` line 51 and lines 164–178, confirms that the Type/English prompt filters out wago, kango and gairaigo. Therefore origin tags cannot justify rejecting 只今 for 現在 or 早速. Other shown tags still matter.

All eight added directions have specific lexical support: current time (今/現在), very recent past (さっき/先程), immediate response/action (すぐに/早速), and imminent future (まもなく/直). The supplied JMdict 1538960 senses and the publisher's present-time, just-returned and immediate-service examples support those uses. I found no honest title distinction established by the packet that both preserves each retained card's intended sense and reliably excludes 只今 in these bare prompts. Register or sentence-context distinctions cannot be silently assumed when absent from the prompt.

I agree with the three expressly named non-declarations: 直ちに retains an additional shown reasoning cue; もうすぐ includes “almost”; 今に includes “even now”. A shared immediate/soon sense warrants conservative meaning-choice exclusion but does not make 只今 fit each complete Type clue. Likewise the screen's other rejected candidates retain differentiating clues such as welcome-home versus I'm-home, provisional “for the time being”, simultaneity, duration, sudden change or “eventually”. The screen's 43 title matches (8 added, 19 not added, 16 unrelated matches) are a documented search boundary, not a theorem that no possible prompt outside that pattern can collide.

No outgoing alternatives on 只今 is consistent: the eight retained answers do not cover the “I'm home!” clue and greeting/interjection information. No outgoing alternatives on 一勺 is also consistent: a named, numerically identified unit does not justify accepting another measure merely because it shares a measurement tag. The two-sided explanatory paragraphs preserve directionality; they do not imply reciprocity or transitivity. There is no need to expand this batch into pre-existing collisions among retained time words themselves.

Both supplied Type stdout files show the expected installed outcomes: the eight retained→只今 inputs are `Alternative`; exact primary spellings remain `Exact`; relevant kana-only inputs remain partial `KanaOnly`; reverse 只今→今/さっき/すぐに and the three deliberately excluded directions are `Wrong`. Unauthored written aliases and reading strings are not silently promoted to authored alternative identities. E1 limits only the differential claim, not these observed outcomes.

### Forward/reverse meaning and exclusions

All nine new-kanji exclusion pairs and thirteen new-word exclusion pairs are exercised by supplied sparse/full meaning output in both directions and input orderings, with no protected pair offered in those rows. The curated kanji distractor labels inspected in `04-declarations.json` are distinguishable from the two new titles. Sparse output may contain fewer than four options; that is not evidence of four-option coverage.

The eleven exclusions on 只今 match its broad greeting/time card's conservative meaning-choice safety needs. In particular 直ちに, もうすぐ and 今に can overlap an individual time sense while still failing the whole Type prompt; excluding them from meaning options does not contradict withholding a Type alternative. The output shows those protected pairs are filtered, not that all eleven words are fully interchangeable.

一勺–斗 and 一勺–坪 are conservative same-domain safeguards, not equal amounts or strict synonyms. The article/source distinctions (approximately 18 ml versus 18 litres; volume versus land area, with historical 勺 area usage separately identified) matter. Their sparse exclusion trials demonstrate enforcement, not a measured frequency of otherwise ambiguous full-pool draws. I found no harmful acceptance created by these two exclusions and would not infer additional typing alternatives from them. The supplied post-exclusion option audit leaves distinguishable measurement distractors; the reverse-word screen and inspected reverse lists yielded no further actionable introduced claimant.

### Scope, rejected candidates and gate dispositions

The rejected-support decisions are reasonable: bare 勺 does not repair the unsafe standalone question; 勺水 is rare; 宝玉と勺杖 is a named march; 只/只管 have spelling/reading limitations; 只管打坐 is a specialized untagged term with missing 坐 support; archaic しこん and long greetings/proverbs/quotations are not necessary additions to force a selected reading. Untagged 只者/只中/真っ只中 are not made mandatory by their dictionary existence when 只今 already provides priority-backed recognition. The complete supplied families retain rarity, reading restrictions, kana-primary and archaic flags, so these judgments do not rest on gloss-only hits.

I accept the structure-tag lint disposition on the supplied evidence: schema line 107 explicitly permits pictograph/compound, the dated lean checker hard-codes structure-unclassified, nine published controls reproduce that rejection, and the current validator transcript reports zero errors. The cited formation accounts support the chosen tags. This is not an article defect requiring false unclassified tags. The actual gate status is still eight zero exits and lint exit 1, not “all gates passed”.

Stroke evidence consistently records three/five source paths and dictionary strokes, sixteen points per stroke and separately identified source/runtime hashes. This is provenance/count evidence, not my visual inspection of stroke animation. The rare-character report has U+201A2 only in retained 今; the retained diff does not introduce it. I did not inspect the reported newer Android RareHanTest or verify actual glyph rendering, so font support remains unverified rather than a new B240 defect.

## Exact read coverage and limits

I first read `-blind/shared-read-list.json`, then all eleven listed files fully and in order, one direct view per response: `01-snapshot.json`; all five `02-articles-*.txt`; all of `03-retained.diff`; `04-declarations.json`; both `05-relevant-families-*.xml`; all of `06-publisher-evidence.json` (ranges 1–400, 401–800, 801–1198). Thus the four new articles were read in full; retained review conclusions concern only changed passages and their direct interactions despite their surrounding text being supplied.

Additional full reads: blind inventory, family index and all three full-family XML files; `07-strokes.json`; initial and corrected native preselection JSON reports (not their TSVs); `-type-r1/report.json`; both complete 64-case Type stdout files; new-kanji reading stdout and new-kanji meaning stdout; new-word reading stdout; the complete new-word meaning stdout (1–110, 111–182 actually returned before truncation, then resumed at 183 through EOF with a 183–230 request). Accordingly the installed meaning stdout was ultimately fully read, not only sampled. The large new-kanji reading report was inspected for its binding/result/limits; I did not independently validate its large input-hash map. `without-target-declarations.json` was additionally sampled at 1–140 only, not read in full.

Other reads: Android `b239-WordQuizScreen-fb79ecd86659.kt` lines 1–230; full links JSON, reverse-word-screen JSON, gate results JSON, audit.txt and word_quiz.txt; full pairs summary, rare report, lint-disposition JSON and its schema-lines/current-validator transcripts. `reverse-kanji.json` was sampled only at 1–180, 181–410 and 411–640. I do not claim a complete reverse-kanji report review. I did not read the remaining preselection/final TSVs, all other raw gate logs, the Android strings file, package/check log siblings or actual app/font/rendering outputs. Publisher summaries of those artifacts were treated as supplied evidence where relevant, not as my inspection or execution of the underlying material.

No external dictionary pages were fetched independently; linguistic source judgments are against the packet's complete pinned families and publisher extracts. No hash was recomputed. Finite native draws and source-screen joins do not prove exhaustive prompt uniqueness. Phone/UI/importer/database/scheduler behavior, stroke animation and fonts remain UNVERIFIED. These limits do not reveal an article fix, but E1 should be addressed before representing the Type evidence as a before/after demonstration of the eight retained declarations.