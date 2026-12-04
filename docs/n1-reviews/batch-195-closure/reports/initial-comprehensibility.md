Snapshot: ff8843d33e3df69a78b28bdb05475bc7ea859cfd (base 409bf86e6db7e641f5fdf9eb4b2676a6e6c57e1b, content version 641c31271095e13a)

Scope:
- Shared sample read in full: snapshot.txt (all); common-01.txt (1-400, EOF); common-02.txt (1-450, EOF); common-03.txt (1-450, EOF); common-04.txt (1-450, EOF); reused-01.txt (1-450, EOF); reused-02.txt (1-450, EOF); changed-01.txt (1-450, EOF).
- Supporting files consulted: stroke-evidence-01.txt (1-200, EOF); comparison-01.txt (1-200); grep of comparison-*.txt for 辵/辶 and stroke-order diagram/two-dot.
- Rendered reader evidence inspected: b195-render-metafix/results.json (all 76 capture records parsed) and b195-scroll-metafix/results.json (all 23 scroll records parsed); 14 PNG captures visually inspected: b195-render-metafix/mobile-12.png through mobile-21.png (all 10 new kanji cards on 390px mobile), mobile-27.png (words/待遇.md), desktop-21.png (kanji/遷.md on 1280px desktop), and b195-scroll-metafix/mobile-14-right.png (kanji/逓.md) and mobile-21-right.png (kanji/遷.md).
- Reviewer model: Gemini 4 Neon (gemini-4-neon).

Verdicts:
- New kanji cards (kanji/迭.md, 逐.md, 逝.md, 遇.md, 遍.md, 遭.md, 遮.md, 遵.md): comprehensibility NEEDS FIX; scoped coverage CLEAN.
- New kanji cards (kanji/逓.md, 遷.md): comprehensibility NEEDS FIX; scoped coverage CLEAN.
- New word articles (words/境遇.md, 変遷.md, 左遷.md, 待遇.md, 普遍.md, 更迭.md, 逐一.md, 逓減.md, 逝去.md, 遭遇.md, 遭難.md, 遮る.md, 遮断.md, 遵守.md): comprehensibility CLEAN; scoped coverage CLEAN.
- Reused articles (kanji/一.md, 会.md, 去.md, 境.md, 変.md, 守.md, 左.md, 待.md, 断.md, 普.md, 更.md, 減.md, 難.md; words/会う.md): comprehensibility CLEAN; scoped coverage CLEAN.

Findings:
1. Moderate; comprehensibility; kanji/{迭,逐,逓,逝,遇,遍,遭,遮,遵,遷}.md (header metadata line and "## Meaning and origin"); Every new kanji card names the radical as "辵 (no. 162)" and "辵, movement" and then switches without explanation to "辶" ("辶 takes three of them", "two-dot 辶", "along the road 辶", "no 辶"). Because 辵 and 辶 look substantially different, an English-speaking beginner cannot be expected to know that 辶 is the combining/enclosing form of radical 辵. Remedy: explicitly bridge 辵 and 辶 on each card, matching existing 辵 cards in this repository (e.g. "**Key (radical):** 辵 (as 辶, no. 162)" and/or "辵 (written 辶 on the left and bottom), movement"). Evidence: all 10 new kanji cards in common-01.txt and common-02.txt omit the 辵→辶 mapping, whereas existing 辵 cards in comparison-14.txt and comparison-15.txt (e.g. 道, 遅, 逃, 逆, 迷, 述) explicitly state "辵 (as 辶, no. 162)" or "The radical 辵 appears as 辶." Confidence: high.
2. Minor; comprehensibility; kanji/遷.md ("## Readings", みやこがえ row) and kanji/逓.md ("## Readings", かわ.る and たがいに rows); kanji/遷.md states "The source lists みやこがえ, moving the capital. No JMdict entry for this reading was identified in the pinned snapshot; the usual word is 遷都 (せんと)." The phrase "in the pinned snapshot" is internal build/review jargon that is opaque to a learner, and "The source lists..." in both 遷.md and 逓.md has an unclear antecedent because the preceding prose names only Kanjipedia while Metadata cites KANJIDIC2, Kanjipedia, and JMdict. Remedy: name KANJIDIC2 (or "Character dictionaries") instead of "The source", and replace "in the pinned snapshot" with learner-facing wording such as "No common word using this reading is practiced here; the usual word is 遷都 (せんと)." Evidence: common-01.txt (kanji/逓.md, Readings rows かわ.る, たがいに) and common-02.txt (kanji/遷.md, Readings row みやこがえ). Confidence: high.

Optional:
- kanji/遭.md ("## Readings", あ.わせる row): ひどい目に遭わせる (ひどいめにあわせる) gives kana but no English gloss for the idiom ("put someone through a terrible experience"), which a beginner may misread literally via 目 ("eye").
- kanji/遇.md ("## Meaning and origin", mnemonic): 隅 ("a corner") is given without a kana reading (すみ), though it is linked in Notes.
- All 10 new kanji cards ("## Meaning and origin"): "as the stroke-order diagram shows" assumes the app UI that embeds stroke diagrams; in GitHub/Markdown-only views (including the rendered browser captures), no diagram is shown. Saying "in the standard modern stroke order" avoids a dangling reference outside the app.
- kanji/待.md ("Metadata:" line in changed-01.txt): two back-to-back "Additional word pair: [JMdict](...), continuation snapshot 2026-12-01, entries ..." sentences could be merged into one.
- Narrow-screen table discoverability (b195-render-metafix): on 390px viewports, the "Typical words" column starts partially cut off on the right without a visible scrollbar cue, though b195-scroll-metafix confirms all 23 kanji tables scroll horizontally and fit every cell cleanly.

Limits:
- Did not inspect primary-01.txt, families-01..11.txt, frozen-01.txt, external-01.txt, source-record-01.txt, quiz-*.txt, or comparison-02..35.txt beyond targeted grep, as my facet is comprehensibility and scoped coverage rather than source correctness or quiz safety.
- Visually inspected 14 of 99 PNG captures (all 10 new kanji mobile views, 1 word mobile view, 1 desktop view, and 2 scrolled-right mobile views) plus parsed all 76 render records and 23 scroll records in results.json; did not inspect native Android rendering or touch-scroll discoverability on a physical phone.
- Did not verify target files of outgoing relative links outside the shared sample.