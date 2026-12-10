# B226 Independent Comprehensibility & Scoped-Coverage Review

- **Candidate:** `1b3cedc5c03d73153f8608a3e15dfb76f86a7c01` (parent `468eb52041cfa4993cc5e3484f0af4cb5d51b4e2`, contentVersion `bd32b311ee48ebac`)
- **Scope:** Comprehensibility and scoped coverage only. Read-only; no publication.
- **Model:** Gemini 4 Neon (`gemini-4-neon`)

## Per-Path Verdicts

| Path | Scope | Comprehensibility | Scoped coverage |
| --- | --- | --- | --- |
| `kanji/綺.md` | New (full) | **CLEAN** | **CLEAN** |
| `kanji/綾.md` | New (full) | **CLEAN** | **CLEAN** |
| `words/綾織り.md` | New (full) | **CLEAN** | **CLEAN** |
| `kanji/織.md` | Retained (changed passages & direct interactions) | **CLEAN** | **CLEAN** |
| `kanji/麗.md` | Retained (changed passages & direct interactions) | **CLEAN** | **CLEAN** |
| `words/きれい.md` | Retained (changed passages & direct interactions) | **NEEDS FIX** | **NEEDS FIX** |

---

## Actionable Findings

### Finding 1 — `words/きれい.md`: Missing `typing_hint` and typing-task guidance when kanji spellings `綺麗` / `奇麗` are marked `Wrong`
- **Severity:** Medium (Major learner friction on typing task)
- **Precise location:** `words/きれい.md`, YAML frontmatter (lines 1–9, missing `typing_hint`) and `## How the kanji combine` / `Dictionary:` (changed lines 24 and 34; direct interaction with `kanji/綺.md` and `kanji/麗.md` linking `[綺麗](../words/きれい.md)`).
- **Claim:** `words/きれい.md` has no `typing_hint` and no prose explaining what the typing task expects, even though the typing task accepts only `きれい` and marks valid dictionary kanji spellings `綺麗` and `奇麗` as `Wrong`.
- **Learner impact:** B226 introduces `kanji/綺.md` (linking `[綺麗](../words/きれい.md)` as its only common word), updates `kanji/麗.md` to pair `[綺](綺.md)` and `麗` in `綺麗`, and updates `words/きれい.md` to open `## How the kanji combine` with `In 綺麗 (きれい), 綺 supplies き and 麗 supplies れい.` and to note in `Dictionary:` that `the “usually kana” label applies to senses 2 and 3` (leaving sense 1 "beautiful" without a usually-kana restriction). An English-speaking learner who has just studied `綺` and `麗` and sees the prompt `beautiful; clean` with no `typing_hint` can reasonably type `綺麗` (or `奇麗`), only to be marked `Wrong` with no on-card cue that hiragana is required—whereas `words/綾織り.md` in the same batch and comparable kana-headword cards (`にわたって`, `ぜひ`, `ぜひとも`) explicitly prevent this mismatch.
- **Remedy:**
  1. Add `typing_hint: hiragana` to the YAML frontmatter of `words/きれい.md` (matching `にわたって`, `ぜひ`, and `ぜひとも` in `installed-stdout.tsv`).
  2. Add a concise sentence in `words/きれい.md` (e.g., in `## How the kanji combine` or `## Distinctive meaning`) noting that `綺麗` (and `奇麗`) are valid dictionary spellings, while this card's typing exercise expects the hiragana spelling `きれい`.
- **Concrete evidence:**
  - `b226-1b3cedc5c03d-type-r1/installed-stdout.tsv`:
    - `きれい	きれい	Exact	Exact	Exact	きれい	-	present`
    - `きれい	綺麗	Exact	Exact	Wrong	-	-	absent`
    - `きれい	奇麗	Exact	Exact	Wrong	-	-	absent`
    - Contrast with `にわたって	に亘って	Exact	Exact	Wrong	-	hiragana	absent`, `ぜひ	是非	Exact	Exact	Wrong	-	hiragana	absent`, `ぜひとも	是非共	Exact	Exact	Wrong	-	hiragana	absent`, and `綾織り	綾織	Exact	KanaOnly	Wrong	-	Two kanji followed by り	absent`.
  - `05-relevant-families-01.xml` (JMdict entry `1591900`): `綺麗` has `<ke_pri>ichi1</ke_pri>` and sense 1 (`pretty; lovely; beautiful; fair`) has no `word usually written using kana alone` tag.
  - `03-retained.diff` (`words/きれい.md` lines 24, 34): updated text foregrounds `綺麗 (きれい)` and states `the “usually kana” label applies to senses 2 and 3`, without adding `typing_hint` or typing-exercise guidance.
- **Confidence:** High.

---

## Path-by-Path Notes & Optional Comments

- **`kanji/綺.md` (CLEAN / CLEAN):** Readings (`キ` quizzed vs `あや` source-only recognition), kanji-to-kana split in `綺麗`, non-patterned meaning in `綺麗な花`, visual distractors (`奇`, `紙`, `級`), contrast with `綾` (`陵` right side; not used in `綺麗`/`奇麗`), Grade 9 explanation, and non-frozen Kanjipedia readings (`うつくしい`, `いろう`) are all clear and well-scoped. Desktop, mobile, and mobile table far-edge renders are legible with no clipping.
  - *Optional comment 1:* In `## Meaning and origin`, `奇` is linked as the sound element without a gloss (unlike `糸`, `紙`, `級`, which are all glossed), immediately before `Do not translate 綺麗 as “strange beauty.”` Glossing `[奇](奇.md)` (“strange”) once makes that warning self-contained for learners who do not yet know `奇`.
  - *Optional comment 2:* In `## Readings` (`あや` row), “Kanjipedia heads 綺 (あや)” uses lexicographical shorthand (“heads”); “lists” or “has an entry for” is plainer for learners.
- **`kanji/綾.md` (CLEAN / CLEAN):** Twill weave vs printed design explanation, clearly labeled modern-shape mnemonic (`陵`, `稜`, `糸`), readings (`リン` source-only in `綾子 (りんず)` with explicit note that `りんず` is a fabric reading rather than every occurrence of `綾子` as a name; `あや` quizzed in `綾織り`), `言葉の綾` figurative contrast, visual contrasts (`綺`, `紙`, `級`), `リョウ` (`綾羅`) outside-frozen-list note, and Grade 9 note are all clear and well-scoped. Renders are clean.
  - *Optional comment:* `綾子 (りんず)` is glossed “a smooth silk satin” (JMdict `1738630` glosses `figured satin`; Daijisen notes luster/satin weave). Mentioning “figured silk satin” or “glossy silk satin” would align even more closely with JMdict, though the current wording is accurate and learner-friendly.
- **`words/綾織り.md` (CLEAN / CLEAN):** Clear explanation of twill weave (diagonal lines from row-to-row warp/weft shift), accurate hiragana and natural translations for both original examples, exact written-unit/okurigana breakdown (`織` = `お` + visible `り`), crisp contrast with `布` and `模様` (printed diagonal stripe ≠ twill), and explicit alignment between valid dictionary spellings (`綾織`, `あや織り`), `typing_hint: Two kanji followed by り`, and the typing task (verified in `installed-stdout.tsv`), plus contrast with `綾子 (りんず)`. Renders are clean.
- **`kanji/織.md` (CLEAN / CLEAN — changed passages & direct interactions):** Updated `お.り` row, summary paragraph, `Common words`, `Notes` bullet 1, and `Metadata` accurately explain `綾織り` (`織` writes `お`, final `り` is kana; `綾` supplies `あや`), keep quiz scope clearly anchored on `シキ` (`組織`), and explicitly state `綾織り` is not added to this card's quiz. Renders (including mobile table far edge) are clean.
- **`kanji/麗.md` (CLEAN / CLEAN — changed passages & direct interactions):** Updated `レイ` row and `Common words` cleanly add `[綺](綺.md)` (`綺 supplies キ and 麗 supplies レイ`), fix the overbroad `(usually kana)` tag on `beautiful`, include `; clean`, and state that the word card uses the kana spelling `きれい`. Renders (including mobile table far edge) are clean.
- **`words/きれい.md` (NEEDS FIX / NEEDS FIX — changed passages & direct interactions):** Changed prose in `## How the kanji combine` and `Dictionary:` is clear and accurate on meaning and JMdict sense-level kana labels, and desktop/mobile renders are clean, but the missing `typing_hint: hiragana` and lack of typing-task guidance create the actionable mismatch in Finding 1.

---

## Sources & Images Directly Inspected vs Carried

- **Directly inspected (all in full, via direct `view`, one tool call per response):**
  - Shared blind packet (`b226-1b3cedc5c03d-blind`): `shared-read-list.json`, `01-snapshot.json`, `02-articles-01.txt`, `02-articles-02.txt`, `02-articles-03.txt`, `03-retained.diff`, `04-declarations.json`, `05-relevant-families-01.xml`, `06-publisher-evidence.json`.
  - Typing outputs (`b226-1b3cedc5c03d-type-r1`): `installed-stdout.tsv`, `without-target-declarations-stdout.tsv`.
  - Rendered captures (`b226-1b3cedc5c03d-render`, all 16 PNGs): `desktop-00.png` through `desktop-05.png`, `mobile-00.png` through `mobile-05.png`, and `mobile-00-table-00.png` through `mobile-03-table-00.png`.
- **Carried / not independently re-fetched:** External publisher URLs (Kanjipedia, Kotobank/Digital Daijisen/Jitsū/Nipponica, KANJIDIC2, JMdict, Joyo PDF) were evaluated from the packet's `05-relevant-families-01.xml` and `06-publisher-evidence.json` rather than live web fetches.

## Limits
- Render inspection used local Edge captures (`Python-Markdown tables/toc; local layout, not Android`), not a live Android device/phone.
- No Git or primary checkout access; no other reviews or writer rationale read.
- Retained files (`kanji/織.md`, `kanji/麗.md`, `words/きれい.md`) were reviewed only for changed passages and direct interactions with B226.