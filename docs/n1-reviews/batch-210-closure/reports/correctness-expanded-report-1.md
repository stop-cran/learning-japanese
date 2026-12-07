B210 expanded review: Correctness facet and Scoped coverage

## Snapshot
- Snapshot: 8e681945b0c762b3504be9428eb998f1834bc587
- Integrated base: 1fe8f3b5f6728febec851b7ea5b4ea8ce3ddd359
- Selection base: 5bb77c76a45629d2f11dc3ac1ba9dcf2b7f90873
- contentVersion: 8a2225bdb5d1b89f
- Manifest: db4da3b8…46b0d4. I took this from your message; I did not recompute it.
- Unpublished.

## Scope
Assigned facets: Correctness and Scoped coverage. Consistency, quiz safety, comprehensibility and the mechanical gates are unassigned and not reviewed.

Exposed response model: Claude Opus 5.5 (claude-opus-5.5).

Fresh reads this round (strictly serial, read-only, no access denied):
- snapshot.txt, read in full.
- A listing of the packet's 216 files. I did not read inventory.json's content.
- revision-from-initial-01.txt and revision-from-initial-02.txt, read in full. Together they are the whole learner diff from bb68643c and include the complete new bodies of 押印.md and 捺印.md.
- From primary-01: the complete entries 1180480 (押印), 1459700 (捺印) and 1180530 (押捺).
- source-publisherObservations-01: the 押印 and 捺印 blocks.
- scope-supportMappings-01, read in full.
- scope-supplementaryMappings-01: the 押印 and 捺印 rows.
- Fresh direct fetches:
  - Kotobank 押印-448724 (Digital Daijisen and Nihon Kokugo Daijiten headings)
  - Kotobank 捺印-588908 (Digital Daijisen and Nihon Kokugo Daijiten headings)

Not freshly read this round:
- changed-01/02, reused-01/02 and common-01/02 as whole files. For the eighteen original scopes I rely on my earlier full reads at bb68643c plus the revision diff.
- families-*, comparison bodies (including 署名, 印象, 印 and 判子 at this snapshot), catalogs, the mechanical packet, stroke evidence and frozen KANJIDIC2 rows.

Pixel and rendering coverage: none.

## Correctness verdicts
New, independent sample:
- **words/押印.md: CLEAN.**
  - JMdict 1180480 has the spelling 押印 and the reading おういん, both news2/nf32 with no flags. Its sense is affixing a seal, as a noun and as a transitive or intransitive suru verb. This matches the article's title, its "noun; 押印する" claim and its tags.
  - 「署名して押印する」 is confirmed in the Digital Daijisen heading おう‐いん【押印】, which lists 捺印 and 押捺 as synonyms.
  - The original example ここに押印してください。 is natural and correctly translated. The notes on て and に are correct.
  - The reading split オウ + イン and the "press a seal" composition are correct.
  - The 判子 contrast (the implement) and the 署名 contrast (signing) are correct. So is the caution that 押印 does not exclude a signature, which the example itself shows.
- **words/捺印.md: CLEAN.**
  - JMdict 1459700 has 捺印 and なついん, untagged and unflagged. Its sense is affixing a seal, as a noun or intransitive suru verb, with a cross-reference to 押印.
  - Digital Daijisen なつ‐いん【×捺印】 gives the act and, separately, the stamped impression, which supports the article's second-sense statement. It also gives 「契約書に捺印する」, confirmed.
  - The original example is natural and correctly translated. ナツ + イン is correct.
  - Distinguishing the impression from mental 印象 and from the broader 印 (しるし, "mark") is accurate.
  - Selecting only the action sense for practice is consistent with JMdict's single sense.

Retained deltas and changed passages (checked against the revision diff):
- **kanji/印.md: CLEAN.** The イン row and the common words add 押印 and 捺印 with correct readings and glosses. The JMdict entries 1180480 and 1459700 are cited correctly.
- **kanji/押.md, kanji/捺.md: CLEAN.**
  - 押's オウ row adds 押印. 捺's ナツ row adds 捺印.
  - Both cards cite their entries correctly.
  - 捺's source-only rows are unchanged.
- **kanji/敦.md: CLEAN.** Adding 崇 to the esteem overlaps and to the quiz exclusions is semantically sound, since 崇 means revere or respect.
- **kanji/義.md: CLEAN.** Only the wording changed ("Other kanji in these examples include"); every claim in that note stays the same.
- **words/押捺.md: CLEAN.**
  - 押印 and 捺印 are now links.
  - The new statement that JMdict records 押なつ as a spelling is confirmed in 1180530; the form carries no flag.
  - The typing hint (write 捺 for なつ) and the typing paragraph make no inaccurate linguistic claim.
- **words/押す.md: CLEAN.** The typing note extends the 押す seal sense (1180470 sense 3) to the three seal nouns, and correctly says the reverse does not hold for the general "push" clue.
- **words/速い.md: CLEAN.** The 速 typing hint and its note asks only for this spelling and explicitly does not deny the speed sense of other spellings. That is accurate.

Unchanged since my bb68643c review (the diff touches nothing in them; prior confirmations carried):
- CLEAN: 捷, 敦's teaching apart from the 崇 delta, 斐, 於, 敏捷, 斐然, 正義の名において, 惇厚, and retained 敏, 然, 正, 名.
- The B156 policy dispositions are carried:
  - 敏捷, 斐然 and 敦厚: resolved CLEAN.
  - 於 through 正義の名に於て: CLEAN under the coordinator's stated bounded interpretation (exact whole spelling, reading and sense). My caution is preserved: if the owner reads the mark check as covering shorter forms, it reverts to open.
  - 押捺: news2 qualifies.

## Scoped coverage
CLEAN for all 21 scopes. The two new articles are covered in full and fresh. The ten retained deltas are covered through the complete revision diff. The eleven unchanged scopes are carried from my earlier complete reads, not re-read.

## Findings
None. No actionable correctness defect was established.

## Optional
1. 押印.md could mention the Digital Daijisen and Nihon Kokugo Daijiten note that 押印 came into use in place of 捺印 through postwar kanji and legal-terminology reforms. That would tell learners why both words exist. It is not a frequency claim.
2. The policy basis for 捺印 differs from that of the primary support words:
   - 捺印 is untagged, and its mapping role is "quiz-collision-repair", not primary support.
   - 捺 already has a tagged support word, 押捺, so B156 point 2's untagged route does not formally apply to this extra peer article.
   - I see no correctness problem; the row's rationale was not in this packet.
3. Carried from earlier: 捷い can also be read はしっこい; 斐然's second example teaches no usage; the first-person 正義 example sounds rhetorical.

## Limits
- The fetches are current Kotobank pages, not pinned captures.
- I did not re-read the full comparison bodies of 署名, 印象 and 印 at this snapshot. I relied on the catalog-level glosses shown in the diff and on my earlier 判子 read.
- I did not use the changed-* integrated-base diff separately. I treated the revision-from-initial diff as the learner-scope delta. Any integrated-base-only change outside it was not reviewed.
- No rendering, native Android or device verification.
- No dictionary entry is reproduced; only short attested clauses are quoted.