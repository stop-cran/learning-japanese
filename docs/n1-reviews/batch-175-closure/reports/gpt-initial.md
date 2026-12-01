## Snapshot

`5aa25308b8f16e25c5e719fcb3f166ffd3d8f49c`, against `e4246b5ffb6119aecc764f92f82bb7f021c392e7`. The verdicts apply to the committed snapshot, not the earlier draft states shown in the before/after proofs.

## Scope

Independent, read-only review by GPT-6.2 Sol (`gpt-6.2-sol`): all 20 new articles, all 15 reused articles’ changed passages, the exact and end-of-line-whitespace-ignored auditor diffs, auditor source and tests, and the supplied source, quiz, manifest and packaging evidence. Assigned facets: **consistency and quiz safety** and **scoped coverage**. General correctness and comprehensibility were not reviewed.

## Verdicts

| Article | Consistency & quiz safety | Scoped coverage | Basis |
|---|---|---|---|
| `kanji/昭.md` | CLEAN | CLEAN | 昭和 supports ショウ. All three reading look-alikes are rejected; fallback supplies the wrong choices. |
| `kanji/是.md` | NEEDS FIX | CLEAN | ゼ practice and the 是非 mappings are supported; three recognition rows omit links to existing articles. |
| `kanji/晶.md` | CLEAN | CLEAN | 結晶 supports ショウ; source-only あきらか stays out of practice. |
| `kanji/暁.md` | CLEAN | CLEAN | あかつき is the selected key; the kanji meaning choices do not have the word-quiz overlap below. |
| `kanji/暫.md` | CLEAN | CLEAN | 暫定 and 暫く support separate compound and native targets; the kana article keeps its identity. |
| `kanji/曹.md` | CLEAN | CLEAN | 軍曹 and 御曹司 support ソウ and ゾウ. 層 cannot supply そう as a wrong choice for either prompt. |
| `kanji/朕.md` | CLEAN | CLEAN | チン is framed as historical recognition under the row-specific exception proposal. |
| `kanji/朱.md` | CLEAN | CLEAN | 朱印 supports シュ; priority is not transferred from the separate 朱／あけ family. |
| `kanji/朴.md` | CLEAN | CLEAN | 素朴 supports ボク. The corrected choices leave no slot for ハク in the tested pools. |
| `kanji/朽.md` | CLEAN | CLEAN | 不朽 supports キュウ; 朽ちる illustrates a source reading without making it a practice target. |
| `words/不朽.md` | CLEAN | CLEAN | Enduring value is distinguished from duration; 永遠 and 永久 are excluded. |
| `words/御曹司.md` | CLEAN | CLEAN | All three component links work in the packet; family standing is distinct from heirship. |
| `words/昭和.md` | CLEAN | CLEAN | The title targets the era in JMdict `1349820#1`, not the separate colloquial sense. |
| `words/暁.md` | NEEDS FIX | CLEAN | The article distinguishes dawn and the outcome construction; a reachable meaning choice reintroduces “occasion.” |
| `words/暫定.md` | UNVERIFIED | CLEAN | The provisional-versus-final distinction is covered; the quiz-scoring `suru-verb` tag lacks confirmed support. |
| `words/朕.md` | CLEAN | CLEAN | “Imperial I (historical)” preserves register; 私 and 僕 are excluded. |
| `words/朱印.md` | CLEAN | CLEAN | The red-seal and shrine/temple uses have separate source support; 印 and 判子 are excluded. |
| `words/素朴.md` | CLEAN | CLEAN | The label and guards distinguish unadorned character or style from ease, naivety and humility. |
| `words/結晶.md` | CLEAN | CLEAN | Both material and figurative senses are covered; 凝固’s reachable “coagulation; solidification” is not equivalent to crystallization. |
| `words/軍曹.md` | CLEAN | CLEAN | “Sergeant” matches `1248670#1`; reachable 大尉 is a different rank. |

**Reused passages.** CLEAN for the added backlinks and citations in `不`, `印`, `和`, `定`, `結`, `軍`, `非`, and `御`, including `御`’s new おん- row. `司` and `素` have correct new links but stale Notes (**NEEDS FIX**). CLEAN for the replacement choices and matching shape notes in `候` and `姓`: actual labels are “rest / what / accompany, offer” and “woman, female / mother / cheap, peaceful,” respectively. CLEAN for the new spelling links in `ぜひ`, `ぜひとも` and `しばらく`; `ぜひとも` has a separate inherited source-attribution issue below. No scoped-coverage gap established in the reused changes.

## Findings

**Demonstrated defects**

- **Minor · meaning quiz · `words/暁.md`, `title`, `quiz_exclusions` and “Distinctive meaning.”** The “dawn; occasion of a hoped-for outcome” card can draw 時, “time; moment; occasion,” at score 7 in the full word pool; the reverse inventory also lists 暁 for 時 (`gate-word_quiz-3.txt`, `gate-word_quiz-6.txt`). This is not just a related time word: JMdict `1239280#2` explicitly gives “occasion,” usually in the outcome construction the article teaches. The Japanese-to-English prompt supplies no sentence to distinguish that sense from the competing label. Add a direct `暁–時` guard and check both directions. This does not make the words interchangeable, nor make 日の出 “sunrise” another correct answer to the dawn sense. **High confidence in reachability; moderate in ambiguity.**
- **Minor · consistency · `kanji/司.md` and `kanji/素.md`, Notes immediately after Common words.** “The other kanji in the common words is [会]” became false when 御曹司 was added. The corresponding list in 素 omits 朴 after adding 素朴. The reciprocal breakdowns and JMdict `1270470#1` and `1397390#1` identify the missing constituents. Update the lists or narrow the notes to the examples they actually describe. **High confidence.**
- **Minor · navigation · `kanji/是.md`, Readings rows `これ`, `この`, `ここ`.** The substantive examples are unlinked despite existing kana articles (`labels-1.txt`). Link the kana labels without promoting the spellings to practice: JMdict `1628530#1` and `1288810#1` support rare 是 for これ and ここ, respectively; the supplied Kanjipedia observation supports 是の, with の retained. No reverse link or metadata change is needed. **High confidence.**
- **Minor · inherited source attribution · `words/ぜひとも.md`, “The source’s ‘not taking no for an answer’ gloss.”** Pinned JMdict `1610700#1` gives “by all means,” “at all costs,” and “absolutely,” not the quoted wording. The supplied Daijisen observation supports emphatic invitation, not that English attribution. Use the pinned gloss or identify the source of the other wording. The new spelling link is unaffected. **High confidence against the pinned record.**

**Consequential unresolved claim**

- **Minor · metadata and quiz scoring · `words/暫定.md`, `tags: [kango, noun, suru-verb, decisions]`.** JMdict `1304450#1` marks a common noun that can take の, not a する verb. The article teaches 暫定的な／に, and the supplied Daijisen observation does not establish する use. The tag adds two points per matching candidate in `Words.kt:197–199`; the current tier is 決定, 可決 and 決心. Confirm the tag from an exact entry or replace it with a supported tag and recheck target and reverse choices. This is not a claim that 暫定する never occurs. **High confidence in the evidence gap and scoring effect.**

**Integration and quiz evidence.** The 24 reciprocal pairs reconcile as 13 member plus 11 supplementary pairs. The three kana-headed articles retain their IDs, levels and empty `kanji` lists; their spelling mappings explain the two new lint warnings. The 24 frozen readings reconcile to 12 practice keys and 12 source-only dispositions. Row 517’s exception is limited to 朕／ちん, JMdict `1431650#1`, explicitly dated imperial self-reference. The manifest evidence reconciles 30 additions, 15 modifications and no removals, with 10,339 matching runtime hashes and indexed package version `6fc59aa34715881a`. Of 1,228 tracked additions, 768 are delivered (762 N1 and six N2 placements); 460 are absent, including these ten drafts, leaving 450 not started.

All ten kanji have three distinct, semantically defensible curated **meaning** choices in the full pool; none enters the 11 older full-pool meaning fallbacks. For **reading**, the supplied exposure model shows zero open slots for 朴／ボク in full, Starter and the six one-holder pools. The older ハク flag is a candidate-superset result. The revised `候／コウ` and `姓／ショウ` choices also block 曹’s そう in the tested padded pools without changing the existing targets (JMdict `1272690#1–2`, `1375190#1`). The auditor override requires exact recorded edits, unchanged other metadata, indexed replacement cards and four distinct raw titles; it does not prove semantic safety. The exact diff includes CRLF-to-LF churn absent from the substantive diff.

`Words.kt:169–205` confirms symmetric direct exclusions in both meaning directions, including between wrong choices. The nine newer pairs—暁–明け方, 朕–僕, 結晶–収穫／功績, 御曹司–坊っちゃん, 素朴–純情／謙虚／謙遜, and 暫定–臨時—go from drawable to blocked in all 18 bounded directions. `Words.kt:256–267` deduplicates exact **reading strings**, not provider words. For example, 朕 can draw `じん`, `ちじん` and `ちてん` as three distinct wrong strings; 暁’s attested obsolete `あかとき` does not draw. No additional reading collision was established in the inspected target or reverse evidence.

## Optional

Add JMdict `1400370#1–2` to `words/御曹司.md` beside the explanation of historical 曹司. The supplied family supports the explanation; the extra citation would make it easier to trace.

## Limits

I inspected the supplied pinned entries and source excerpts. Fresh public fetches for 暫定 were denied; the external dictionary observations remain supplied paraphrases, not independently fetched entries. I did not reproduce the full dictionary search for row 517, independently hash the archive, or run the tools. Printed tiers and sampled word-option checks do not certify every tie outcome or arbitrary reduced pool. No native execution, device or native-speaker verification, or publication was performed.
