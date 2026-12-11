# B230 review and reconciliation: 茅・茜・莞・菖・菫

Reviewed snapshot `33777f56e2f77983d3b1c277a488184cd6183013`, content version `239a4cbf650ac5c7`. It is a signed merge of the signed correction candidate `5962fc2e519ff5bcc25fcc2b5f0e369543e08c79`, a child of public `main` at `3be75931523c3e62bef4453ab4e756b8294b34ea`, with public `main` at `4fd41ba93b43eb3ca69a36ba6d4e7d290270b99b`. Main moved during review for issues #81 and #82, whose commits touch no kanji/, words/, strokes/ or B230 source path. The batch was selected at `7deb3cd3b5d842db4a813145a5e52f2407b857ee`. `5962fc2e519ff5bcc25fcc2b5f0e369543e08c79` was frozen and checked but never reviewed on its own; the reviewers compared the merge with the first snapshot they reviewed, `295c43bb6b69ec2d906e9cdbc71de3750c582078`. Review closure is not delivery; private draft ancestry is not published.

Practice 莞's on reading カン through 莞爾 (かんじ, smiling, a literary word) and 菖's ショウ through 石菖 (せきしょう, Japanese sweet flag). 茅, 茜 and 菫 have no reading question: sources also give 茅 the reading ち, and 字通 gives あか for 茜 and くさ for 菫, so a choice that is actually right could be marked wrong. All three stay in the meaning quiz, and their readings remain visible through the words 茅 (かや), 茜 (あかね) and 菫 (すみれ). The five support words are new, unlevelled identities, and the seven word-kanji pairs, including retained 爾 and 石, link in both directions.

| Article | Extent | Correctness | Consistency / quiz safety | Comprehensibility | Scoped coverage |
|---|---|---|---|---|---|
| `kanji/茅.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/茜.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/莞.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/菖.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/菫.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/茅.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/茜.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/莞爾.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/石菖.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/菫.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/爾.md` | changed passages and direct interactions | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/石.md` | changed passages and direct interactions | CLEAN | CLEAN | CLEAN | CLEAN |

The three reviewers worked separately and serially on the same initial sample. On the revised snapshot they received their own findings, the actual diff, the merge binding and unchanged-file bindings. Where a delta report carries an unchanged article's verdict forward, the cell above comes from that reviewer's r1 report at the identical runtime hash. [Execution records](review-execution.json) distinguish the response/usage model, returned text ranges and requested images; image requests alone do not prove pixel exposure.

- correctness: `claude-opus-5.5` — [initial](reports/correctness-initial-1.md), [delta-r2i](reports/correctness-delta-r2i-1.md).
- consistency: `gpt-6.1-sol` — [initial](reports/consistency-initial-1.md), [delta-r2i](reports/consistency-delta-r2i-1.md).
- comprehensibility: `gemini-4-neon` — [initial](reports/comprehensibility-initial-1.md), [delta-r2i](reports/comprehensibility-delta-r2i-1.md).

## Findings and decisions

**kaya-example — resolved.** words/茅.md's second example no longer says the grass grows tall in autumn. It now reads 川原には茅が高く茂っている。 (かわらにはかやがたかくしげっている。), "Thatching grass grows tall and thick on the riverbank," with 川原 (JMdict 1590760) and 茂る (JMdict 1533740). At delta-r2i the correctness reviewer checked its naturalness, reading and translation, and the comprehensibility reviewer checked it in the captures.

**kan-rush — withdrawn.** Not changed. Digital Daijisen's 莞 entry gives フトイ and, as a further sense, mats woven from イ (藺), the soft rush, and Kanjipedia places い (藺) in the rush family (イグサ科). "Mats woven from rush" is therefore correct, and "woven from it" would have pointed at フトイ. The reviewer withdrew the suggestion at delta-r2i.

**kin-look-alike — resolved.** 菫's look-alike note now ends "…without 艹: 勤 adds 力 on the right and 謹 adds 言 on the left." The correctness and comprehensibility rechecks both confirmed it.

**sekishou-common-words — withdrawn.** Kept. Retained cards list their batch's support word under Common words as well as in its reading row: 外苑 on 外 in B229, and 肇国 on 国, 落胤 on 落 and 束脩 on 束 in B228. The reviewer withdrew the item at delta-r2i as house convention.

**name-usage — optional.** Not applied. 茅ヶ崎, 茅場町 and the given names あかね and すみれ are outside these cards' scope; the reviewer accepted this at delta-r2i.

**unverified-wordings — resolved.** Each wording was located as a short clause in a hashed research capture and supplied to the reviewer: Digital Daijisen for 石菖's fragrance and other names, for 莞爾 and for 菫's plant description; 字通 for 茜, 茅, 莞 and 菖; and Kanjipedia's Shinjigen account for 茜's sound shift. The reviewer marked every wording resolved at delta-r2i. One residual remains: 字通's 莞 clause shows the lending character as an image that the capture drops, so its identity is unconfirmed; the card does not name it.

**g1-phonetic-lint — withdrawn.** The frozen 2026-11-25 hand-off linter rejects the optional phonetic field and the phonetic-compound tag on the five new cards. docs/content-format.md documents both (lines 107 and 110, unchanged in meaning after the upstream merge), tools/validate.py accepts phonetic, and the repository validator reports 0 errors. At base 3be75931, 191 published kanji cards already carry phonetic and 235 carry the tag, and the lean linter gives the same two errors on the published B229 controls 芙, 芹, 苑 and 蓉. The reviewer withdrew G1 as a content defect at delta-r2i. The linter still exits 1 with the same 13 errors and 3 warnings, three of them inherited 爾 and 石 diagnostics outside the changed passages; this is recorded as a limit, not described as a pass.

**kaya-hint — resolved.** words/茅.md's typing hint changed from "Not 蚊帳, a mosquito net" to "矛 under 艹; not 萱 or 蚊帳", and Distinctive meaning now says that 萱 is a correct spelling elsewhere but the exercise does not accept it (JMdict 1209310; Digital Daijisen heading かや【×茅／×萱】). Across the 71 shared Type cases no grade changed and only the ten 茅 hints changed; 萱 and 蚊帳 still grade Wrong. The consistency and comprehensibility reviewers marked it resolved.

**sumire-annotations — resolved.** 菫's Meaning and origin now reads "a 墨入れ (すみいれ) or 墨壺 (すみつぼ), an ink holder", with JMdict 2835779 and 1521660 added to its Metadata line, and the 菫花色 gloss is now hiragana, きんかしょく, matching 菫青石 きんせいせき. The correctness reviewer checked the 墨入れ and 墨壺 wording against Digital Daijisen's すみれ etymology.

**taru-label — optional.** Not changed. words/莞爾.md already explains in plain English that the word is used with として or と before the verb; the reviewer kept the suggestion optional.

**explanatory-word-ids — resolved.** The r1 scan reported 端午の節句 and 尚武 on 菖 and 墨入れ and 墨壺 on 菫 as words named without their JMdict entries. r2 added 2138430, 1349340, 2835779 and 1521660 to the two Metadata lines, and whole-run gaps fell from 13 to 9. The remaining leads are the named references 字通 and 説文解字, and 石菖 on retained 石, whose entry 2416110 sits on 石's separate Words line beside the inherited 石油 and 宝石, which the scanner does not read; the metadata context records each.

**sumire-word-alignment — optional.** Not applied. words/菫.md still names 墨入れ (すみいれ) alone. The reviewer called this slightly asymmetric with the kanji card but not an error, and aligning it would need another revised snapshot and review round.

**ink-pot-gloss — optional.** Not applied. "An ink holder" covers both the inkpot senses and the carpenter's ink-line sense of 墨壺 (JMdict 1521660); the reviewer said the current wording is not wrong.

## Evidence boundaries

The [literal parent/candidate trial](evidence/reading/r2i-literal-installed-receipt.json) uses the actual Android core, reconstructing ordered, manifest-verified inputs on both sides. Every observed collision involved the inherited 竜 reading りん, on the published parent and on the candidate alike (N1 pool: 9 of 128 draws on the parent, 14 on the candidate, as the pool grows); no B230 member supplies リン. Its 34,048 unavailable draws are not passes, and the null draws for 茅, 茜 and 菫 are the intended absence of a reading question.

The [restricted pools](evidence/adjudication/r2i-pool-boundary.json) and [Type comparison](evidence/adjudication/revision-comparison.json) separately test selected reading keys, spelling grades and displayed hint data. The homophones 蚊帳, 漢字, 感じ and 石匠 and the alternative spelling 萱 grade Wrong against the requested words; hints name the distinction but do not change grading. These are JVM results, not native UI, font, scheduler, or handset acceptance.

The [historical classification](evidence/adjudication/r2i-historical-classification.json) and [citation delta](evidence/adjudication/r2i-metadata-delta.json) distinguish older assumptions and inherited diagnostics from current authoring errors. The frozen hand-off linter still exits 1 on this snapshot (13 errors, 3 warnings): ten errors reject the documented optional `phonetic` field or the `phonetic-compound` classification that the current [content format](../../content-format.md) permits, and three are inherited 爾 and 石 diagnostics outside the changed passages. The repository validator reports no errors. [Acceptance](acceptance.json) records remaining limitations. Neither the local 539-test result nor the 2,374 required reciprocal pairs constitutes overall N1 completion or public delivery.
