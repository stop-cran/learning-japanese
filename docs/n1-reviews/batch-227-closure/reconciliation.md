# B227 review and reconciliation: 緋・翔・翠

Reviewed snapshot `69cb08e3642560efc44fcd7fdfa9a89a3b400125`, content version `25cd072f2b4ea883`. All rounds share signed public parent `d9f6ea3c7ac9b117e00784a333bde172c56fbc0d`. Review closure is not delivery; private draft ancestry is not published.

Practice ヒ through 緋色 (ひいろ, scarlet), ショウ through 飛翔 (ひしょう, soaring flight), and スイ through 翠玉 (すいぎょく, emerald). The six other frozen readings remain visible for recognition. The three support words are new, unlevelled identities. Each is linked in both directions to both its constituents.

| Article | Extent | Correctness | Consistency / quiz safety | Comprehensibility | Scoped coverage |
|---|---|---|---|---|---|
| `kanji/緋.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/翔.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/翠.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/緋色.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/飛翔.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/翠玉.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/玉.md` | changed passages and direct interactions | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/色.md` | changed passages and direct interactions | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/飛.md` | changed passages and direct interactions | CLEAN | CLEAN | CLEAN | CLEAN |

The three reviewers worked separately and serially on the same initial sample. On revised snapshots they received their own findings, the actual diff and unchanged-file bindings. [Execution records](review-execution.json) distinguish the response/usage model, returned text ranges and requested images; image requests alone do not prove pixel exposure.

- correctness: `claude-opus-5.5` — [initial](reports/correctness-initial-1.md), [delta-r2](reports/correctness-delta-r2-1.md).
- consistency: `gpt-6.1-sol` — [initial](reports/consistency-initial-1.md), [delta-r2](reports/consistency-delta-r2-1.md).
- comprehensibility: `gemini-4-neon` — [initial](reports/comprehensibility-initial-1.md), [delta-r2](reports/comprehensibility-delta-r2-1.md).

## Findings and decisions

**kingfisher-whole-word-and-jade — resolved.** The bird is usually written in kana (JMdict 1390090). When 翡翠 is read かわせみ, it is the reading of the whole word; when it is read ひすい, 翠 supplies すい. On a jewelry label the latter means jade, but ひすい can also name the bird (2869691). This does not invalidate the independently documented reading of the single character 翠.

**emerald-word-choice — resolved.** The card recommends learning エメラルド first for conversation and recognizing 翠玉 in descriptions. JMdict gives the loanword gai1 and the dictionaries gloss 翠玉 with it. The revised original ring example reads a description. Geological Survey of Japan specimen M14677 shows the loanword in writing too: the card does not teach a spoken/written division or a frequency statistic.

**scarlet-character-and-headword — resolved.** Kanjipedia distinguishes the character's deep-red/red-silk meanings from its あか word entry's vivid red. The title keeps red silk, the あか row says vivid red, and the あけ row explicitly says 緋 is ひ rather than あけ in 緋色. The single-character scarlet noun is backed by JMdict 2857752; an additional 緋衣 example is not needed to explain the distinction.

**scarlet-spelling-cue — resolved.** R1 marked the legitimate scarlet noun 緋 Wrong without asking for the compound. R2 asks for a word ending in 色, and the article explains why. In both rounds 緋色 is Exact, ひいろ is KanaOnly and 緋 is Wrong. Across the 24 probes only the six hints on 緋色 change between versions; within R2, removing target declarations changes 12 hints across 緋色 and 翠玉 and no grades. Neither observation implies global synonym acceptance.

**mixed-word-classification — withdrawn.** All three reviewers identified the same taxonomy question in different report sections. The repository's type contract at the signed parent explicitly uses kango for an on-first mixed compound. 緋色 already explains the on ひ plus kun いろ. All three original reviewers accepted the supplied rule; no type/tag edit or new schema value is warranted.

**two-flying-verbs — resolved.** The godan 翔る has past 翔った (かけった); the separate ichidan flying verb (2872558) can be written 翔ける or 翔る. Both spellings are now shown, distinct from the ordinary running verb 駆ける. This strengthens the source-only explanation without adding an unsafe quiz key.

**tobu-publisher-heading — resolved.** The original shared evidence did not include the heading for Kanjipedia word entry 0003420000. The R2 exhibit records the actual 翔ぶ entry, reading とぶ and response hash. The word card for the ordinary spelling remains 飛ぶ; the outdated spelling flag comes from JMdict 1429700, not from link availability.

**suru-verb-frame — resolved.** Adding する turns the noun into a verb; it does not mark its subject. 鳥が飛翔する shows the subject with が and the intransitive verb in use, consistent with entry 1485610.

**retained-tama-link — optional.** The retained 玉 article already links JMdict in its metadata. Its additional citation identifies the continuation and entry 1653690 for 翠玉; repeating the same hyperlink is cosmetic.

**ring-translation — optional.** The Japanese explicitly quotes the kanji on the description, immediately followed by its kana and the English translation. Repeating 翠玉 a third time within the translation would be a translation preference, not a missing reading or meaning.

## Evidence boundaries

The [literal parent/candidate trial](evidence/reading/r2-literal-installed-receipt.json) uses the actual Android core, reconstructing ordered, manifest-verified inputs on both sides. All 18 observed collision arms involved the inherited 竜 reading りん; both N1-only samples returned it in 15/128 draws. No B227 member supplies リン. The preliminary five-row proposals and their collisions did not ship.

The [restricted pools](evidence/adjudication/r2-pool-boundary.json) and [Type comparison](evidence/adjudication/revision-comparison.json) separately test selected reading keys, spelling grades and displayed hint data. Unavailable singleton or source-only questions are not passes. These are JVM results, not native UI, font, scheduler, or handset acceptance.

The [historical classification](evidence/adjudication/r2-historical-classification.json) and [citation delta](evidence/adjudication/r2-metadata-delta.json) distinguish older assumptions and inherited diagnostics from current authoring errors. [Acceptance](acceptance.json) records remaining limitations. Neither the local 528-test result nor the 2,353 required reciprocal pairs constitutes overall N1 completion or public delivery.
