Snapshot: 41d1a977a99ec19435412d9df51003915df24b1c
Model: GPT-6.1 Sol (gpt-6.1-sol).

B232 R3 delta recheck — consistency/quiz safety and scoped coverage

No new actionable content finding in the assigned scope. T1 is resolved; L1 is withdrawn as a content defect, with the historical lint failure retained explicitly as a limit; the optional 半襟 citation improvement is resolved. CLEAN below means no actionable issue found within the inspected scope and bounded supplied evidence, not exhaustive quiz/device certification.

## R2 dispositions

**T1 — RESOLVED (high confidence).** words/蕗.md now has `typing_hint: 路 under 艹; not 苳 or 款冬` after tags and before quiz_exclusions. The structural instruction uniquely names the requested spelling rather than declaring dictionary-equivalent spellings linguistically invalid. JMdict 1500170 directly supports 苳 and 款冬 as alternative spellings. In both R3 raw Type outputs I inspected all 58 cases plus the summary. Installed lines 16–22 contain the hint on all seven 蕗 cases; the corresponding declaration-removed lines have no hint and identical grades. 苳 and 款冬 remain Wrong, while 蕗 is Exact and the kana forms are KanaOnly. The separate R2→R3 comparison records exactly seven changed hints and zero changed grades across 58 cases. The boundary summary's 14 changed hints is the different installed-versus-declaration-removed comparison: seven 蕗 plus seven retained 襟 cases, not fourteen R2→R3 changes. 菜蕗 is absent from these cases; I make no observed-grade claim for it. Native screen visibility remains unverified.

**L1 — WITHDRAWN as a content defect (high confidence).** The supplied base schema explicitly permits `phonetic-compound` and optional `phonetic` (docs/content-format.md:107,110); the supplied current-validator source excerpts accept the field (tools/validate.py:352,587). The frozen lean checker rejects the same metadata on all five published B231 controls, not just this batch; the combined output is 19 errors/5 warnings. Its B232 R3 output remains nine errors/six warnings. The supplied inventory lists 201 published cards with a phonetic key; the disposition records 245 with the tag and 46 tagged without a field, consistent with omission being permitted. Keeping 衿's field omitted while explaining the two sourced sound-element forms is not a schema violation. Do not remove supported metadata or relabel the cards structure-unclassified to satisfy this stale checker. Limit retained: lean lint is still exit 1, not a pass. The separate `current-validator.txt` says `0 error(s)` but belongs to the R2 disposition package; I do not misrepresent it as an independently executed R3 validation. R3 raw results separately record audit exit 0.

**Optional 半襟 citation — RESOLVED (high confidence).** kanji/衿.md Common words now identifies 半襟 as Digital Daijisen's heading; Metadata adds its direct source link and JMdict 1479200 alongside 1902370. The supplied publisher heading はん‐えり【半襟】 and the two JMdict entries support the spelling relationship and collar identity. A Weblio URL using 半衿 while the linked source heading is 半襟 is not an identity mismatch here.

## Changed-passage regression review

- kanji/蕉.md, 集 look-alike: the revised wording distinguishes 集 from 焦, not from an unspecified entire component. 集 and 焦 share 隹, with 木 versus 灬 below; the no-艹 statement is consistent. No quiz declaration changed.
- kanji/蘭.md, Meaning/Notes/Metadata: foreign-word spellings including 阿蘭陀 are consistent with the supplied source clause about transliteration. `a 蘭 word card` removes the prior card-type ambiguity. JMdict 1002690 is correctly お盆, including the festival sense used here. No standalone 蘭 word has been reinstated.
- kanji/衿.md, Meaning: 金 in the variant form versus 今 in ordinary 衿 reconciles the supplied Shinjigen `音符金…(または今…)` account with the ordinary visible form. Links still name the intended component cards. I inspected the supplied text/source identification, not the original gaiji image myself. The 半衿/半襟 change is supported as above.
- words/芭蕉.md, Meaning/Distinctive meaning: the pointer now anticipates the poet example without redefining every plant occurrence as a personal name. The supplied Digital Daijisen clause explicitly explains せを as an old spelling of しょう; the article attributes はせお and its historical spelling rather than changing the selected ばしょう reading. `In the spelling exercise, write 芭蕉` preserves the exact-spelling boundary. No new identity, link or quiz inconsistency found.
- words/蕗.md, Distinctive meaning: JMdict 2060110 marks つわぶき as a whole-spelling gikun reading for 石蕗; the added warning not to assign つわ to 石 alone is appropriate. The new hint is addressed under T1.
- The six byte-identical scopes identified in revision bindings retain my R2 scoped conclusions: kanji/蔦.md, kanji/蕗.md, words/蔦.md, words/蘭学.md, kanji/学.md and words/襟.md.

## Per-path verdicts

| Path | Consistency / quiz safety | Scoped coverage |
|---|---|---|
| kanji/蔦.md | CLEAN | CLEAN |
| kanji/蕉.md | CLEAN | CLEAN |
| kanji/蕗.md | CLEAN | CLEAN |
| kanji/蘭.md | CLEAN | CLEAN |
| kanji/衿.md | CLEAN | CLEAN |
| words/蔦.md | CLEAN | CLEAN |
| words/芭蕉.md | CLEAN | CLEAN |
| words/蕗.md | CLEAN | CLEAN |
| words/蘭学.md | CLEAN | CLEAN |
| kanji/学.md | CLEAN | CLEAN |
| words/襟.md | CLEAN | CLEAN |

For retained 学 and 襟 these verdicts cover only the changed passages and direct B232 interactions, not an unrestricted audit of inherited content.

## Quiz, integration and coverage conclusions

Selected kanji prompts remain 蔦 つた, 蕉 ショウ and 蕗 ふき. Source-only/recognition-only readings remain distinct from selected prompts. Empty reading selectors on 蘭 and 衿 are deliberate conservative protection against the historical-source タク/ツツム collisions, not missing coverage. Those historical glosses should not be elevated to equivalent standard modern readings. The withdrawn standalone 蘭 word remains outside the four new words; the earlier sparse-pool 卵/蘭 probe justifies avoiding another donor without claiming to fix the inherited pool limitation. 蘭学 supplies the intended word support; retained 襟 supplies 衿's えり support and is correctly declared newArticle:false.

Supplied R3 comparison records byte-identical outputs for all four selector trials and the complete literal-installed reading trial versus R2; the only front-matter delta is the hint. My R2 inspection of forward/reverse meaning and reading options therefore remains applicable as bounded evidence, not a fresh exhaustive R3 enumeration. Broad semantic exclusions do not assert synonym equivalence. Alternative spellings of 蕗 and 襟 remain distinguished from related-but-non-equivalent distractors.

The R3 pair summary records 2,393 required/active pairs, all 810 frozen pairs active, no required absences or directional failures, and 3,193 checked article blobs; three nonadjacent reading leads remain explicitly recorded rather than hidden. Revision-bound manifest/source integration is consistent with the stated five-kanji/four-word addition and the six intended reciprocal relationships. No extra article or unrequested scope expansion found.

Metadata scanning is not a clean zero-gap run: 18 whole-run leads and eight part-of-run matches remain. The supplied contextual review accounts for eight inherited 学 leads, named reference titles 字通/説文解字/名義抄, and constituent 伽羅 within cited 伽羅蕗. The latter is not a newly taught standalone vocabulary item. Added お盆 and 半襟 IDs are directly supported and remove the two prior pending leads. The strict contextual raw assertion remains exit 1; contextual disposition is not a scanner pass.

## New actionable findings

None. No new severity/remedy item is warranted from the inspected delta. No additional optional content suggestion.

## Exact material read and limits

Let F = <writer-files>.

Read in full, lines 1–EOF, in the requested order (one direct view at a time):

1. `F\b232-41d1a977a99e-blind\shared-read-list.json`, then every listed file: `01-snapshot.json`, `02-articles-01.txt`, `02-articles-02.txt`, `02-articles-03.txt`, `02-articles-04.txt`, `03-retained.diff`, `04-declarations.json`, `05-relevant-families-01.xml`, `05-relevant-families-02.xml`, `06-publisher-evidence.json`, `08-article-delta.diff`, `09-revision-bindings.json`. This included all nine new articles in full and supplied retained context; retained verdict scope remains restricted as noted.
2. `F\b232-41d1a977a99e-delta-evidence\revision-sources.json` and `jmdict-entries.xml`.
3. `F\b232-r3-revision-comparison.json`; `F\b232-41d1a977a99e-gates-r3\results.json`, `lint.txt`, `meta_scan.txt`, `quiz_safety.txt`; then `F\b232-r3-historical-classification.json`, `b232-r3-metadata-delta.json`, `b232-r3-metadata-context.json`, `b232-r3-source-check.json`, `b232-r3-type-boundary.json`, `b232-r3-pool-boundary.json`, `b232-r3-pairs-summary.txt`; then `F\b232-41d1a977a99e-literal-installed\receipt.json`.
4. `F\b232-l1-lint-disposition.json`; `F\b232-l1-lint-schema-evidence\schema-lines.txt`, `base-phonetic-cards.txt`, `lean-lint-published-and-candidate.txt`, `current-validator.txt`.
5. Additionally read `F\b232-41d1a977a99e-type-r3\installed-stdout.tsv` and `without-target-declarations-stdout.tsv`: requested lines 1–100 for each; each returned the entire file, actual lines 1–59 (58 cases and summary). No other R3 raw TSV was sampled. R2 raw coverage remains exactly that recorded in my original R2 report; I do not claim new raw R3 selector/literal-row inspection.

All execution results, hash equality, counts and manifests above are supplied evidence I inspected, not commands or tests I ran. I used direct read-only views only: no Git, commands, edits, tests, agents, other reviewers' reports or publication. No fresh live source fetch or original gaiji image inspection. The installed receipt still reports inherited 竜/りん collisions on both parent and candidate (N1 11/128 versus 8/128; named two-card arms 128/128), not a newly introduced B232 defect and not a pass. Its 27,648 unavailable draws are unavailable, not successful trials. Finite seeds and the six selected-prompt pool arms do not prove safety for every deck or seed; no Android import, handset, native screen, IME, handwriting or scheduler verification was performed.