Snapshot: bb724476fd9be98366cbc34a4405789103594ebe
Model: GPT-6.1 Sol (model ID: gpt-6.1-sol)

Independent read-only delta recheck: consistency/quiz-safety and scoped coverage. Base 552bab5ec40907b5f043731c5e25b06347e92c80; prior reviewed R4 7319917ece33fd879383b69fce9aab3d56174344. Supplied tree ccb28e1c74451b0645a5a7116e3752ae43ef70f3, manifest SHA-256 ae19ec3ae3d5be3c3deb1662b74509da766992605e33960fa080df5fbf9a15c7, contentVersion 207685cea5d6f77f. I read the frozen material directly, in the requested order, one call at a time. No commands, execution, edits, other agents, other reviewers' reports, GitHub actions or publication.

Result: the three hints remove the specific learner-facing ambiguity identified at R4 on a hint-aware Type screen. F2 is resolved, including acceptance of the supplied 賢明 disposition. F1 and F3 are partially resolved: their runtime remedy is intelligible and follows the supplied B227 cards, but it directly conflicts with the supplied content-format contract's explicit near-synonym prohibition. That documentary conflict needs an explicit disposition, rather than being described as contract compliance. I do not require two new word articles as the only remedy. No other introduced consistency regression found in the inspected delta.

Reconciliation

- F1 / 錯綜: PARTIALLY RESOLVED. “Second kanji has 糸 beside 宗.” specifies 綜, excludes 雑, and avoids the inadequate 糸-only cue that also describes 紛糾's 糾. The added article sentence teaches exactly this difference and links to the intended 綜 card. 錯雑 remaining Wrong is now understandable as answering a different explicitly requested spelling, not proof that the synonym is illegitimate. However, 錯綜/錯雑 are different words with different readings, and the author expressly says no honest distinction fits the title. This meets the contract's prohibited near-synonym case; see D1.
- F2 / 聡明–聰明: RESOLVED, confidence 0.94 for the inspected content/contract. JMdict 1596470 presents 聰明 as an older spelling of the same word; the 14-stroke cue selects modern 聡 and the article explicitly explains it. The linked 聡 card and supplied source records corroborate the form/count. No claim about an unsupported KANJIDIC2 count for 聰 was added. Unchanged Wrong grading is consistent with asking for the modern form on the hint-aware screen.
- F2 / 賢明: WITHDRAWN as an actionable ambiguity, confidence 0.87. The unchanged “wise and quick to understand” title and Synonyms paragraph deliberately teach the Digital Daijisen distinction between rapid understanding and wise/appropriate judgment. The supplied headed extracts support that distinction. Kanjipedia synonymy and overlapping JMdict glosses do not establish complete equivalence or require acceptance. 賢明 staying Wrong is acceptable on this evidence; no extra cue or article is required by this recheck.
- F3 / 栄耀–栄華: PARTIALLY RESOLVED. The 光-left cue excludes 華 and the article explains the requested spelling. The changed dictionary attribution also accurately separates Digital Daijisen's 極める from Kanjipedia's きわめる. The same documentary contract conflict as F1 remains; see D1.
- Optional 綸子 qualification: RESOLVED. The ledger and publisher packet now say “not selected as evidence of a regular リン allocation for 綸,” not that 綸子 cannot show 綸's own reading. This properly bounds the editorial decision and preserves the cited 唐音/綾子 explanation and B226 history.

Actionable finding

D1 — Medium / P2 — Explicit typing contract and the chosen near-synonym remedy disagree.
Locations: words/錯綜.md:8,29; words/栄耀.md:8,29; docs/content-format.md:235–238 at the supplied base, with typing_alternatives validation at :281. The delta's revision-sources.json and typing-contract.md reproduce the rule and rationale.
Claim/impact: the contract says a collision where title/tags fit two words and no honest title distinction exists is not a spelling problem: “do not hide it behind a cue,” use typing alternatives. These two revisions deliberately use component cues for exactly that case. The absence of 錯雑/栄華 articles explains why alternatives cannot currently name them; it does not supply an exception to the prohibition. The complete 緋色/翠玉 precedent cards demonstrate an established contradictory practice, not an amendment to this explicit rule. Calling the remedy compliant leaves future authoring/review with incompatible instructions. This is a content-policy consistency finding, not evidence that the new cues fail to discriminate on screen.
Remedy: explicitly reconcile the contract with the narrow, reviewed uncarded-synonym precedent (or record a clearly authorized exception without claiming compliance). If the prohibition is retained unchanged, choose a compliant remedy, such as supported alternative articles/declarations or a genuinely defensible title distinction if one is found. Do not invent lexical differences, broaden synonym acceptance indiscriminately, or add articles solely as the assumed default. The minimal scope-preserving route is a deliberate policy/exception disposition, but the snapshot supplied does not contain one.
Evidence: both changed articles and hints; exact contract text; complete precedent cards; revision-sources.json admits different-word near-synonym collisions and inability to supply an honest title distinction; installed Type rows 5 and 32 still grade 錯雑 and 栄華 Wrong. B227 reconciliation quotation is supplied provenance, not independently read reconciliation-file content.
Confidence: 0.98 that the explicit documentary conflict exists; 0.86 that it needs resolution before treating these two consistency verdicts as CLEAN. This refines the R4 findings in light of newly supplied policy evidence, rather than adding a new lexical defect.

Per-path verdicts

| Path | Consistency / quiz-safety | Scoped coverage | Basis |
|---|---|---|---|
| kanji/綜.md | CLEAN | CLEAN | Revised 綜麻 attribution supported; no reading/quiz change. |
| kanji/綸.md | CLEAN | CLEAN | R4 carried forward; byte-identical binding and full reread. |
| kanji/耀.md | CLEAN | CLEAN | R4 carried forward; byte-identical binding and full reread. |
| kanji/聡.md | CLEAN | CLEAN | R4 carried forward; unchanged; directly supports modern-form hint. |
| words/錯綜.md | NEEDS FIX | CLEAN | Specific prompt ambiguity addressed; D1 contract disposition missing. |
| words/聡明.md | CLEAN | CLEAN | Modern-form cue resolves F2; 賢明 disposition accepted. |
| words/経綸.md | CLEAN | CLEAN | R4 carried forward; byte-identical binding and full reread. |
| words/栄耀.md | NEEDS FIX | CLEAN | Cue and source attribution sound; D1 contract disposition missing. |
| kanji/明.md | CLEAN | CLEAN | R4 carried forward, limited to changed passages/direct interactions. |
| kanji/栄.md | CLEAN | CLEAN | Same limit; 耀 allocation note remains correct. |
| kanji/経.md | CLEAN | CLEAN | Same limit; required citation remains present on Word evidence line. |
| kanji/錯.md | CLEAN | CLEAN | Same limit; added 錯綜 example keeps サク allocation. |

CLEAN means clean within the article/delta evidence inspected, not comprehensive integration, runtime or N1-completion certification. Aggregate raw manifest/membership/progress/selection/stroke-body verification remains UNVERIFIED; scoped article coverage is distinct from that limitation and from the held 耶 owner decision.

Changed-passage and behavior checks

All three hint values meet the supplied syntactic contract: one top-level unquoted declaration, plain single-line value, no forbidden character/prefix/control/null literal. Their Unicode code-point lengths are 27 (錯綜), 26 (聡明), and 29 (栄耀), within 1–32. They do not print the complete expected kanji or word. English wording is permitted although language-neutral components are preferred; no hints were placed in shared tags. F2 is a genuine spelling-form distinction; D1 concerns permitted use, not format.

The 綜麻 revision separates JMdict's bobbin/reel gloss from Kanjipedia's coil-of-spun-thread definition and removes the unsupported loom qualification. Both underlying excerpts are visible in the shared packet. The 栄耀 phrase preserves reading/meaning while correcting which source prints the kanji verb. New links from 錯綜 and 聡明 point to the appropriate full new kanji articles read here. Component claims match those cards and supplied publisher records; changed labels do not redefine word identities. Titles, tags, constituent arrays, reading selection, quiz projections, distractors, exclusions, typing alternatives and strokes show no changes in the article delta. Eight reciprocal pairs still agree across full article links and declarations. No unrelated article expansion is present.

I directly compared both complete R5 typing TSVs visually: 48 cases plus summary, same row order, grades, identity/availability cells and controls; only column 7 in rows 1–18 and 27–35 differs, i.e. 27 parsed-hint cells, nine for each hinted word. The other 21 cases retain identical hints. The boundary record's 27 changes and zero grade changes agree. Correct spellings remain Exact, primary hiragana/katakana readings KanaOnly; specified variants/synonyms remain Wrong. The ちょっと/少し Alternative and existing hiragana-hint controls are unchanged. This is inspection of supplied replay outputs, not execution by me.

For R4→R5, revision-comparison.json lists exactly those 27 hint changes, no changed grades, and equal SHA-256 values for all four selector stdout files and the complete literal installed reading stdout. Its witness differing-field lists agree with revision-allowed.json: stage identity/manifest bindings; kanjiInput hash from full-body serialization of revised 綜; Type hint observations/count and stage-aware limits; metadata receipt binding; pairs ledger hash/revision/version and consequent summary hash. No behavioral discrepancy is indicated by those lists. I did not recompute hashes or independently compare the complete raw R4/R5 selector/literal outputs in this delta recheck. Therefore byte identity is well-supported supplied evidence, not my independent hash certification. The phrase “three hint cells per hinted Type row” in the comparison/allowed limits is imprecise: there is one parsed-hint cell per row, across three words; the detailed lists and raw TSVs unambiguously show 27 cells, not 81.

Raw check status and scope

results.json has lint=1 and the other eight gate modes=0. The raw lint file contains 23 errors/12 warnings; the separate control-card lint disposition reports 33 errors/11 warnings from its different expanded invocation, not the same run. Its canonical-schema excerpts and unchanged retained rows support the R4 stale-checker/inherited-content disposition. I accept that content disposition without calling lint passing. The supplied suite log reports 546 tests OK; other check modes report exit zero. I executed none of them.

meta_scan exits zero while printing 25 whole-run gaps and 20 part-of-run matches. metadata-context preserves strict-assertion exit 1, correctly explains the four named-work 字通 matches and 経綸's visibly present retained citation, and carries the inherited leads. No new metadata defect identified; the strict check is not green. The pair summary reports no missing required/frozen pairs or direction failures. The link receipt reports 173 local links checked and 61 external URL records with status 200; it does not enumerate local target blobs, so local resolution is a supplied receipt, supplemented here by semantic checking of the changed links and the twelve target articles. Reachability does not prove dictionary support.

Carry-forward limits: recognition-only removal is not a successful available reading draw. The R4 inherited 竜→りん rate of 7/128 in both N1 pools, eight two-card リン collisions, unreplayed final 陶 and 12,544 unavailable draws remain disclosed limitations, not introduced failures or passes. Held 耶 still does not establish complete N1 coverage or impossibility of future support. The future merge with owner commit ecce9e031aec6377b1f1da7ed815e781ef941979 is outside this reviewed tree; I did not inspect it or certify its resulting manifest/import.

Optional suggestions

Correct the “three hint cells per hinted Type row” receipt wording to “one hint cell in each of 27 rows across three words.” This is reporting precision only, not a replay failure. No need to normalize hint capitalization/punctuation, add unsourced 炫耀/聡哲 glosses, or broaden this batch's articles for cosmetic uniformity.

Exact read coverage for this delta recheck

Root F = <writer-files>. Every file below was read fully (1–EOF), except the explicitly ranged publisher evidence; no full-read output was truncated.

F\b239-bb724476fd9b-blind\: shared-read-list.json; 01-snapshot.json; 02-articles-01.txt; 02-articles-02.txt; 02-articles-03.txt; 02-articles-04.txt; 02-articles-05.txt; 02-articles-06.txt; 03-retained.diff; 04-declarations.json; 05-relevant-families-01.xml; 05-relevant-families-02.xml; 06-publisher-evidence.json (1–470, 471–940, 941–EOF, covering all 1,410 lines); 08-article-delta.diff; 09-revision-bindings.json. Read exactly in that order after the list.

F\b239-bb724476fd9b-delta-evidence\: revision-sources.json; typing-contract.md (full supplied base sections and both full precedent cards); r4-r5.diff (full, including the ledger delta).

F\: b239-r5-revision-comparison.json; b239-r5-revision-allowed.json.

F\b239-bb724476fd9b-type-r5\: installed-stdout.tsv; without-target-declarations-stdout.tsv (both all 48 cases and summary).

F\: b239-r5-type-boundary.json; b239-r5-checks.log.

F\b239-bb724476fd9b-gates-r5\: results.json; lint.txt; meta_scan.txt; quiz_safety.txt.

F\: b239-r5-pairs-summary.txt; b239-r5-source-check.json; b239-r5-metadata-context.json; b239-l1-lint-disposition-r5.json; b239-bb724476fd9b-links.json.

No additional R5 selector/literal TSV sampling, live pages, images or native screens were read in this recheck. The Android source/Type pre-answer behavior and unchanged R4 conclusions are carried forward from my prior review; that source was not reread here. Complete raw manifest, membership, progress ledger (beyond its exact delta), selection XML/JSON and runtime stroke arrays were not directly inspected. Supplied bindings, hashes, link probes, executions and source captures were assessed rather than regenerated. No access denial occurred. This is the complete original delta report, sent once.