# B206 review closure

**Snapshot:** initial `27f0c05ca057d1db4e4dd7b48db6dc40bda6da3e`; corrected learner `b53d172f397de43874395f39146358922d5bb5d0`; docs-only successor `426eef6f49fae0aafc96bca9f917b791cf03119d`. Accepted base `12d2748770667f2a39a975d090d441b1b11e4733`; selection base `20e595c19eafc868c33585278e17019ec2756234`.

**Scope:** 奎・嬉・孟・宏・宥, four new word articles, retained deltas of 春・壮・うれしい;14 frozen reading dispositions, five selected keys and seven reciprocal pairs. Correctness, consistency/quiz safety and comprehensibility were assigned separately to three blind reviewers of the same initial12-article sample; each also assessed scoped coverage.

**Verdicts:** CLEAN within the assigned scopes, not exhaustive certification. Three changed articles received bounded confirmations; the other nine carry initial verdicts under exact unchanged bytes. 宏壮's unchanged body carries its original visual review.

| Article | Correctness | Consistency / quiz safety | Comprehensibility | Scoped coverage |
|---|---|---|---|---|
| `kanji/奎.md` | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/嬉.md` | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/孟.md` | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/宏.md` | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/宥.md` | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/奎.md` | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/孟春.md` | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/宏壮.md` | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/宥める.md` | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/春.md (delta)` | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/壮.md (delta)` | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/うれしい.md (delta)` | CLEAN | CLEAN | CLEAN | CLEAN |

| Facet | Actual response/usage model | Initial | Source addendum | Qualification addendum | Fix confirmation |
|---|---|---|---|---|---|
| correctness | claude-opus-5.5 | 38 | 15 | 4 | 4 |
| consistency | gpt-6.2-sol | 112 | - | - | 27 |
| comprehensibility | gemini-4-neon | 32 | - | - | 15 |

Response and usage counts match. Eight observed review segments are serial, with one direct tool call per response and no overlapping calls or parallel wrappers. Launch and exposed response/usage labels agree; no hidden backend identity is inferred.

**Findings:**

- **C2-1 — Minor, word Meaning quiz safety, resolved:** The original direct guard set omitted 莫大 despite overlapping displayed size glosses and observed full 宏壮-target exposure. Add the direct 莫大 exclusion, leaving both titles and all readings unchanged. Native23-pair red774 =768 bounded partial/neutral exposures +6 full 宏壮-target exposures; green0 across17664 guarded partial and6912 full draws. Full 莫大-target was0 before and after. Original correctness and consistency reviewers confirmed the bounded correction.

- **C2-optional+C3-1+C3-2 — Minor, comprehensibility, resolved:** Standalone kanji references lacked the word lesson's seasonal/historical-recognition cue, particularly on retained N4 春. Qualify both Readings rows and both Common words bullets as seasonal or historical writing. All three original reviewers confirmed their assigned facets. Comprehensibility freshly inspected six desktop/mobile/right-table captures. These cues do not claim exclusivity, rarity or an obsolete seasonal sense. C2's optional observation and C3's two locations share one underlying concern; different labels and severity do not make a unique model discovery.

**Review corrections (original reports preserved):**

- **C1-comparison-coverage — resolved:** The original19/102 comparison counts were wrong. Its source addendum completes 大 and identifies24 complete bodies;97 packet bodies remain not fully reviewed. 壮大/広い actual bodies were not read; their dictionary comparisons are not cross-article validation.

- **C1-mengzi-rationale — withdrawn:** Proper-name status does not disqualify the spelling-side news2 support. C1 retracted that rationale; Nikkoku's olderもうじ and the native64/64 wrong-option control support the installed 孟春 choice instead.

- **C1-register-unverified — withdrawn:** C1's temporary UNVERIFIED overlooked JMdict1277960's explicit formal-or-literary flag. The final addendum restores CLEAN; Daijisen's silence on register is not a contradiction. No learner edit was needed.

- **C1-macro-phonetic — resolved:** Fresh Kanjipedia0002181100 gives 厷 as text in the phonetic analysis. The unviewed 字通 gaiji no longer leaves the claimed phonetic unsupported; no glyph-image inspection is invented.

**Writer diagnostics:**

- **stale-spring-exact-edit — resolved:** The first post-review audit exited1 because the retained Spring after-text/hash still described the pre-cue edit. Signed docs-only426eef6 repairs that exact record; the new audit and validate both exit0. Runtime and manifest are unchanged from b53.

- **reverse-bind-changed-set — resolved:** The first carried-input helper omitted retained 春 from its raw changed-path expectation. V2 includes the observed six kanji plus 宏壮; all7862 reading-consumed records equal the prior input. This rebind is not a rerun.

- **directory-delivery-audit — resolved:** The new delivery auditor initially called read_bytes on a successful directory-view target. V2 records listings without file-read credit; C2's18 complete files and C3's7 complete files/six explicit image results then passed. This path-kind bug was not an access denial.

The initial correctness receipt is view-only and misses the snapshot's14 lines. Its preserved supplement and an independent exact-string comparison confirm the complete snapshot in the successful shell result. This is not a fabricated fresh view. The failed reverse binder created no directory because its assertion precedes OUT.mkdir; code and diagnostic evidence are retained.

**Optional:**

- **C1, Honorific 子 in 孟子 — optional:** Unapplied; the existing warning against literal first-child translation remains.

- **C1, An attested seasonal phrase for 孟春 — optional:** Unapplied; safe metalinguistic examples were not reopened merely for polish.

- **C1, Additional 宥める/鎮める nuance — optional:** Unapplied; existing overlap qualification remains sound.

- **C1, S17 source URL slug — optional:** Preserve the historical observation. Its slug omits 八 but entry591810 resolves to the correct 二十八宿 heading; learner links already encode the correct heading.

- **C3, January/一月 link-label polish — optional:** Unapplied and nonblocking; no missing meaning or wrong reading established.

**Limits:**

- CLEAN is a bounded no-actionable-defect verdict, not exhaustive linguistic certification. The three reviewers share the identified initial sample but have different assigned facets; their results are not a model benchmark.

- Four secondary publisher claims remain carried as stated above. Reputable pinned primary evidence and fresh source addenda support the adjudicated claims; an unchanged source record is not a fresh publisher retrieval.

- Initial12 image requests each returned an explicit PNG result. Five encoded byte lengths match saved files; seven differ for an unestablished reason. Do not equate that with five deliveries or assert exact returned pixels. Six fresh confirmation images have explicit results and matching encoded lengths, still not proof of comprehension.

- Static Edge/GFM plus responsive-CSS captures do not establish native Android, system-font, accessibility, physical-phone or live-interaction acceptance. Android issue147 remains a separate pre-existing font/test limitation.

- Legacy reading_options exits1 and legacy lint exits1 with9 errors/5 warnings. They are preserved diagnostics, not clean gates. The current native fixed-pool/slot-fill evidence and current schema reconcile them; changed donors or arbitrary sparse states need rechecking. meta_scan exits0 with12 whole-run gaps and3 substring signals already dispositioned in the original author evidence, not a claim of zero warnings.

- The real JVM selector-fragment runs use documented stand-ins and serialization. Finite literal cases are not semantic completeness. The23-pair word suite reports17664 counterfactual draws separately from17664 guarded partial and6912 full draws; the counterfactual is not a pre-batch or guarded-success run.

- Word Reading reports1024 guarded draws/0 assertion violations plus a separate positive control for 孟子/もうじ. All11 WordCard fields are serialized, but Type grading and the15 existing typing_hint records are outside Reading/Meaning consumption and outside this acceptance.

- Earlier kanji native execution is carried under2050 unchanged headers. Reverse-word execution is carried under7862 equal consumed rows. The retained-kanji reverse analysis remains a selector port, not a fresh native reverse replay or exhaustive publisher audit.

- The corrected word runs executed before the learner commit on dirty initial HEAD; their5812 word hashes are bound to b53. This timing is preserved rather than relabeled as an execution on the later clean commit.

- Local indexed packages and the exact local Git archive pass at426eef6; they are not public delivery. Accepted accounting remains1055/1228 with173 absent until exact-SHA CI, GitHub signatures, immutable ZIP and published-package receipts are verified.

- Original reports, failed diagnostics and narrower confirmation scopes remain preserved. Private event transcripts, opaque image identifiers, generated binaries and full proprietary publisher pages are not publication artifacts.

**Accounting:**1,055/1,228 frozen additions delivered at the accepted base;173 absent. These five reviewed local candidates remain unpublished at closure. Publication receipts, not this document, advance those counts.

The named reports, delivery/model receipts, raw-input map, source bindings, failed attempts and bounded acceptance remain independently inspectable. Hash equality establishes custody, not comprehension.
