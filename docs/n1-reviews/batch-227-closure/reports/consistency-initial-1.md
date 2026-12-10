B227 R1 independent consistency/quiz-safety and scoped-coverage review

Candidate: 2d6bd0ed3f260534bbbe9cd26d3593fe0b7ce47f
Base: d9f6ea3c7ac9b117e00784a333bde172c56fbc0d
Model: GPT-6.1 Sol (gpt-6.1-sol).

Outcome: No demonstrated must-fix content or quiz-safety defect in the inspected scope. One metadata-label question remains UNVERIFIED, not an asserted bug. Manifest/link integration and runtime conclusions are limited to supplied evidence, not independent execution.

Per-path verdicts
| Path | Consistency / quiz-safety | Scoped coverage |
| --- | --- | --- |
| kanji/緋.md | CLEAN | CLEAN |
| kanji/翔.md | CLEAN | CLEAN |
| kanji/翠.md | CLEAN | CLEAN |
| words/緋色.md | UNVERIFIED — type/tag classification only; inspected meaning, reading and quiz evidence otherwise CLEAN | CLEAN |
| words/飛翔.md | CLEAN | CLEAN |
| words/翠玉.md | CLEAN | CLEAN |
| kanji/玉.md | CLEAN | CLEAN |
| kanji/色.md | CLEAN | CLEAN |
| kanji/飛.md | CLEAN | CLEAN |

CLEAN means no defect found within the stated inspected evidence, not exhaustive deck/handset acceptance. Retained-path verdicts apply only to changed passages and direct interactions, not inherited material generally.

Article findings and coverage
• 緋: identity/title, 14 strokes, 糸/120, 非 phonetic, selected ヒ and empty quiz kun agree across article/declarations. あけ/あか are visibly source-only; the article does not allocate あけ to 緋色. The scarlet/red-silk distinction is explained without making objects colored 緋色 necessarily silk. Listed distractor labels are disjoint from the taught meaning; color/silk overlap exclusions are declared.
• 翔: identity/title, 12 strokes, 羽/124 and historical 羊 phonetic agree. The prose explicitly avoids claiming modern 羊/翔 reading identity. Selected ショウ is supported by 飛翔; source-only かける distinguishes the supplied godan and ichidan entries, and とぶ's outdated spelling is disclosed. 翔った (かけった) is compatible with the specifically identified godan form. 飛/翔 semantic overlap is acknowledged and excluded rather than portrayed as disjoint.
• 翠: identity/title, 14 strokes, 羽/124 and 卒 phonetic agree. Selected スイ is allocated correctly in すいぎょく; source-only かわせみ is not incorrectly extracted from the whole-word 翡翠 reading. Rare 翠 for みどり is disclosed. Emerald, blue-green, kingfisher and jasper/jade distinctions are not collapsed.
• 緋色: identity/ひいろ, both original examples and their readings/translations, の construction, reciprocal links, and ひ + いろ allocation are coherent. The two い morae are retained. Color overlap is qualified rather than treated as exact shade equivalence. Classification reservation below.
• 飛翔: identity/ひしょう, long vowel, noun/suru/intransitive usage and both examples agree with supplied entry 1485610. The aircraft comparison is an emphasis, not an exclusive restriction to birds. The bookable-flight distinction is appropriately narrow. Reciprocal 飛/翔 links and readings agree.
• 翠玉: identity/すいぎょく, jewel/color allocation, examples and reciprocal links agree with entry 1653690. エメラルド is correctly described as the same gemstone; 宝石 is a category, 碧玉 jasper and 翡翠 jade, not equivalent answers. The explicit two-kanji 羽 hint explains why the spelling exercise requests 翠玉 rather than エメラルド.
• 玉, 色, 飛: each changed reading-row example, common-word addition, explanatory note and additional JMdict entry matches the corresponding new word. All six required reciprocal pairs are visible in article text. No raw reading metadata changes occur in their supplied diff; no new baseline pair activation is declared. Edits remain direct support for the three new pairs.

Quiz evidence inspected
1. Kanji reading stdout shows only ヒ/ショウ/スイ selected and empty kun projections; reported trials cover All, N1-only, N1-and-easier and Starter+target with no flagged attested wrong choices. The installed-order driver parses explicit quiz projections, checks parent+three additions equals candidate, and inspects protected retained-target readings. Its sampled candidate rows show available new on questions in full/reversed/starter/N1 pools; singleton on and all new kun questions are unavailable, NOT passes. The receipt reports 31,744 unavailable draws overall. The reported 竜/りん collision exists in both public parent and candidate, including 15/128 N1 draws each; supplied evidence does not establish a new B227 regression there.
2. Kanji meaning stdout covers the 16 declared overlap pairs, both pair orders/targets and full-pool summaries, with no reported violations. Word meaning stdout covers all 14 declared pairs in JpToEn and EnToJp, with both insertion orders and direct reverse-target checks. Inspected full-pool options for 緋色/飛翔 do not introduce an equivalent alternative. Sparse partial meaning outputs can have three options; I do not characterize them as four-option trials.
3. Word reading stdout explicitly reports four choices for all 12 target/pool arms. Inspected alternatives distinguish ひいろ from ひろ-like errors, ひしょう from shortened/voiced alternatives, and すいぎょく from すいきょく/へきぎょく. Reading alternatives need not be meaning-exclusion partners: ひこう and へきぎょく are not correct readings of the target spellings.
4. Both typing stdout files were read completely. The 24 cases in each show target spelling Exact, target kana KanaOnly, and the listed different words Wrong; removing target declarations changes the 翠玉 hint but not these grades. Thus I do NOT credit quiz_exclusions with changing typing equivalence. 赤 versus 緋色 and 飛行 versus 飛翔 have semantic overlap, which alone does not establish spelling equivalence. エメラルド is a true semantic synonym but absent from the installed word inventory; its Wrong result is observed only in this supplied target-specific, explicitly hinted spelling exercise, not proof of global synonym grading safety. 翡翠 is also absent. 飛しょう is marked search-only in the supplied lexical family and absent from installed content; the observed rejection is not evidence that an ordinary accepted spelling was removed.

Unverified classification / optional follow-up (not a demonstrated blocker)
words/緋色.md front matter says type: kango and tags: [kango, noun, color], while “How the kanji combine” explicitly teaches on+kun ひ + いろ. Ordinary reading classification calls this mixed/重箱読み, not an all-on compound. Impact depends on this repository's type contract (broad kanji-word bucket versus linguistic origin/reading classification); that contract was not supplied, so I cannot confidently prescribe a schema value or call it a functional defect. Remedy if type means all-on/Sino-Japanese classification: use the existing supported mixed classification consistently; otherwise no change is required. Confidence: high in the on+kun fact, low in any claimed downstream effect. Severity unassigned pending contract verification. This is the sole reason for the UNVERIFIED cell.

Integration and scope limits
The snapshot, declarations, source-check, family excerpts, stroke receipt and runtime receipts agree on the candidate and supporting identities; selected source senses/flags and required pairs are internally consistent. Actual manifest entries, full source-selection/membership/progress files and destination files were not in the nine-file shared sample. Therefore I verified intended relative-link destinations and reciprocal text, NOT actual filesystem resolution, manifest completeness, signatures, hashes, source extraction or publication. Those integration aspects remain UNVERIFIED independently. Article bindings and reported execution counts are supplied claims, not hashes I recomputed or tests I ran. Publisher evidence consists of supplied headings/terms/hashes; I did not fetch live dictionaries. The shared sample is sufficient for the six new articles and narrowly scoped retained interactions; it does not establish overall N1 completion or exhaustive family coverage. No stroke geometry/rendering review or handset trial was performed.

Exact read coverage
First read shared-read-list.json, then its nine files in exactly listed order, each fully: 01-snapshot.json; 02-articles-01.txt; 02-articles-02.txt; 02-articles-03.txt; 03-retained.diff; 04-declarations.json; 05-relevant-families-01.xml; 05-relevant-families-02.xml; 06-publisher-evidence.json. All six new article bodies were inspected in full. Retained article text was supplied in the article bundles, but review judgments were confined to changed passages/direct interactions.
Additional complete reads: blind/07-strokes.json and family-index.json; literal-installed/receipt.json and Installed.kt; b227-r1-pool-boundary.json, b227-r1-type-boundary.json, b227-r1-metadata-delta.json and b227-r1-source-check.json. No additional full-family files were read.
TSVs (1-based ranges): literal-installed/stdout.tsv 580–750 only; kanji/reading-r1/stdout.tsv 1–EOF (35 lines); kanji/meaning-r1/stdout.tsv 1–100 then 101–EOF (131 total lines); words/reading-r1/stdout.tsv 1–EOF (13 lines); words/meaning-r1/stdout.tsv complete lines 1–196, 205–218 and 225–238, plus line 197 as displayed before tool truncation (198–204 and 219–224 not read). Both type-r1 stdout files 1–EOF (25 lines each). Word-meaning reads requested 121–EOF and 189–204 were truncated; I have not counted their undisplayed tails as read. All paths use the assignment's b227-2d6bd0ed3f26 prefix unless named as supplementary siblings.

No commands, Git, primary checkout, edits, other reviewers, agents or publication used. No permission denial encountered. No findings requiring a code/content fix are asserted.