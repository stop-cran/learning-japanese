## Snapshot

`f06d8352310f72560222583d65a901f83af8e2b9`, against `abd7c9422127f3d1b53e0df03548816948849403`; no uncommitted changes included. **Two meaning quizzes have reachable choices that the prompt does not adequately distinguish: 秩序 and 名称.** The word-reading quiz for 禅 has one consequential unresolved alternative. I also found a reading-table mismatch and two missing comparison links.

## Scope

Independent, blind, read-only review by GPT-6.2 Sol. I read all 27 new articles and all supplied `changed-*` and `reused-*` files. I reviewed consistency, meaning and reading quiz safety, and scoped coverage, including navigation, source records, counts, and manifest integration. General linguistic correctness and comprehensibility were not reviewed.

I checked the selection code as well as the supplied results. Meaning exclusions apply in both directions and also between wrong choices already selected; exact-title deduplication does not catch overlapping meanings. Both meaning directions use the same choice set. Word-reading mutations use a separate path and are not protected by meaning exclusions. The evidence includes 26 declared word pairs across 10,400 full-pool and 5,200 partial-pool draws, a 41-target label dossier, exact word-reading analysis for all 17 new targets, and separate kanji full-pool, partial-pool, and reverse checks.

## Verdicts

**CLEAN** means no actionable defect established within the assigned scope.

| Articles | Consistency / quiz safety | Scoped coverage |
|---|---|---|
| New kanji: 硫、碑、礁、祉、祥、禅、禍、租、秩 | CLEAN | CLEAN |
| New kanji: 称 | NEEDS FIX — comparison link | CLEAN |
| New words: 不祥事、座礁、座禅、戦禍、暗礁、発祥、硫酸、硫黄、碑、禍根、福祉、租税、称賛、記念碑 | CLEAN | CLEAN |
| New words: 名称、秩序 | NEEDS FIX — meaning choices | CLEAN |
| New word: 禅 | UNVERIFIED — reading choice `せん` | CLEAN |
| Changed passages: kanji 不、事、名、序、座、念、戦、暗、根、発、福、税、記、賛、酸; word ほめる | CLEAN | CLEAN |
| Changed passage: kanji 黄 | NEEDS FIX — reading-table placement | NEEDS FIX — no representative オウ example in the row |

The **35 required reciprocal mappings** agree with the articles: 18 from the new kanji, including 称 ↔ ほめる, and 17 to existing constituents. The reused ほめる retains its kana ID and reading, N4 level, title, and empty `kanji` array. The source ledger accounts for **26 frozen reading strings: 11 practice keys and 15 source-only**; no new word was assigned a guessed JLPT level. The pertinent records distinguish lexical spellings such as 祥い and 禅る from historical character glosses, and separate 称える/たたえる (JMdict `1351230` s1) from 称える/となえる (`1351240` s1) and 唱える (`1347490` ss1–3). Rare 称める is a spelling of the existing verb (`1603550` s1), not a new lexical card.

In the named pools, the reading checks kept the attested alternatives for 硫黄 (`1552840` s1: ゆおう), 福祉 (`1501060` s1: ふくち), and 碑 (`1702990` s1: ひ/いしぶみ) out of wrong choices for their respective prompts. The sulfur regression also accounts for the latent `ル`: it was drawable with the earlier 流 distractor, but is not drawable in the supplied current full, Starter, or one-holder cases. The named checks likewise do not draw latent 祉 `チ`; the whole-word ふくち evidence is not independent proof of a standalone character reading.

The supplied local manifest proof reports content version `96fc64a15013b84d`, **10,650 verified runtime hashes**, and 37 new paths (27 articles and 10 stroke files), 17 modified paths, and no removals. The four packages contain 10,651 paths including the manifest; the legacy ZIP aggregate measures something different. The local candidate does not change published accounting: **858/1,228 delivered** (852 N1 and six preserved N2), with 370 absent (10 local candidates and 360 not started). New-article lint is clean; the accepted-base comparison retains nine inherited errors and 72 warnings and removes six warnings.

## Findings

1. **Moderate · Meaning quiz · `words/秩序.md`, front matter and “Distinctive meaning.”** The card answers **“order; regularity; discipline”**, but the fallback actually sampled **体系 — “system; organized whole”** (`meaning-reach-29.txt`, label `L0301` in `meaning-labels-1.txt`). JMdict `1422520` s1 includes *system* and *method*, and the article itself explains the organized-arrangement sense. Without context, a learner can defend the competing label. The reverse cutoff listing also places 秩序 among choices for 体系 (`gate-word_quiz-26.txt`); that reverse result is modeled, not a sampled draw. Add a direct 体系 exclusion or make the labels distinguish the intended senses, then cover both directions and fallback. **High confidence** in the sampled collision.

2. **Moderate · Meaning quiz · `words/名称.md`, front matter, “Meaning,” and “Distinctive meaning.”** The card answers **“name; designation”** and excludes only 名前 and 名. The sampled set includes **題名 — “title of a work; heading”** (`meaning-reach-08.txt`, `L2530` in `meaning-labels-6.txt`); **地名 — “place name”** is also reachable (`gate-word_quiz-15.txt`). JMdict `1531620` s1 includes *name*, *title*, and *designation*. In the reverse direction, the bare prompt **“name; designation”** does not say why a place name is ineligible; the existing-target diagnostic also places 名称 in the reverse 地名 pool (`gate-word_quiz-27.txt`). This is not a claim that the terms freely substitute in sentences. Exclude the overlapping pairs or make the tested distinction visible in the prompt and choices. **High confidence** in reachability and the underqualified prompt.

3. **Minor · Reading-table consistency and coverage · `kanji/黄.md:28–34`.** The edited オウ row still gives only linked **硫黄 いおう** under “Typical words,” while correctly calling it a special whole-word reading. JMdict `1552840` s1 and the recorded Kanjipedia heading **硫黄 (いおう)** support the word reading, not using it to demonstrate productive 黄/オウ. Keep the reciprocal link in “Common words,” where it already appears, and use an independently verified オウ example in the reading row. **High confidence.**

4. **Minor · Navigation · `words/秩序.md`, “Distinctive meaning”; `kanji/称.md`, あ.げる row.** The explanatory contrasts name existing cards without linking them: 制度 and 方法 in the former, ordinary 上げる in the latter. The word-target records and title inventory confirm the destinations. Link those first substantive comparisons. This is separate from the 35 required reciprocal mappings, which are present. **High confidence.**

## Optional

In the source ledger, label JMdict `2261020` s1 as a **contrast** rather than leaving it undifferentiated beside `1295080` s1 in the 禍/わざわい row: the former is the separate archaic まが family, while the latter supports わざわい. The article itself preserves that distinction. In `kanji/禅.md`, change “the historical しずか gloss below” to “above” or omit the direction.

## Limits

**Consequential unresolved claim — `words/禅.md`, written-word reading.** JMdict `1396420` ss1–2 verifies the taught Buddhist noun **ぜん**. The word-reading proof shows **せん** as the sole generated mutation, so it appears in every modeled draw for the bare spelling 禅 (`b184-word-reading-proof.txt`, `gate-word_quiz-14.txt`). The character’s documented セン reading does **not** establish a standalone lexical reading; 禅譲 is **ぜんじょう** (`1802290` s1). The cited public dictionary pages could not be fetched independently, and the supplied excerpts do not settle whether bare 禅 can historically be read せん as a word. This is **unverified**, not a demonstrated false answer. A Buddhist sense cue or suppression of `せん` would remove the risk pending exact lexical evidence. The separate kanji-reading path already excludes セン from wrong choices.

The packet’s ports and draws are bounded evidence, not native execution or a guarantee for other pools. I did not independently verify every dossier label or all 216 dictionary families, recompute package hashes, or perform phone, Android, or native-speaker checks. Supplied public-dictionary observations are identified as such, not counted as fresh verification.
