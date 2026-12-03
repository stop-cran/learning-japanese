# B190 Confirmation: Correctness and Scoped Coverage

## Snapshot
- Confirms af2c3fe9dc57730b08cd7c3941ae2d50ce0c1c33 against b5c7955c2f3854b0449bcbd9271ca4828701a323.
- Reviewer: Claude Sonnet 5.5 (claude-sonnet-5.5).
- I read every packet file serially. That is all six article files, the comparison file, the contract, the diff, both external files, the evidence JSON, the frozen metadata and all nine family files (177 families).

## Scope
- Facet: correctness and scoped coverage, which I judge separately.
- Reviewed: 10 new kanji, 18 new word articles, 14 changed reused articles, the 7-article diff and the 2 comparison articles (諸侯, しぼむ).
- Comprehensibility and quiz safety are not reviewed.
- The initial report's "28 new word articles" was a counting slip. The correct split is 10 kanji and 18 words.

## Verdicts
**Correctness: CLEAN for all of these.**
- Kanji: 藻, 虐, 虜, 虞, 蛮, 衡, 衰, 衷, 褐.
- Words: 均衡, 平衡, 恐れ, 折衷, 捕虜, 海藻, 藩, 藩主, 藻, 虐げる, 虐待, 虜, 蛮勇, 衰える, 衰退, 衷心, 褐色, 野蛮.
- Reused: 主, 勇, 均, 平, 待, 心, 恐, 折, 捕, 海, 色, 退, 野, いじめる. Each compound's reading allocation matches its parent card.
- Comparisons: 諸侯 and しぼむ are consistent with JMdict 1344250 and 1427460.

**Correctness: CLEAN except one minor wording residual.**
- 藩 kanji: see F3.

**Scoped coverage: complete for all 10 kanji.**
- On/kun readings, strokes and radicals match `confirm-frozen`.
- All seven unverified 虞 verbal rows, plus 虜 とりく and ロ, are retained as source-only.

**Examples and constructions.** I re-checked every particle note and translation, and they hold.

**Trace-dependent claims** rest on author observations, not independent fetches. They are the 褐 go-on clause, the 衷心 model clause, the 蛮勇 model clause and the 藩 formation account.

## Findings and reconciliation
- **F1 (褐 カチ as go-on): resolved.**
  - Page 0000980400 is recorded with the quote 「カチ」は呉音.
  - The note adds no practice key.
  - Go-on カチ against kan-on カツ fits the usual -チ/-ツ pattern, which is my background knowledge, not a fetch.
- **F2 (衷心 clause): resolved.**
  - `confirm-source-evidence.json` now records 「―より同情する」, which expands to 衷心より同情する.
  - The older `external` paraphrase is superseded.
- **O1 (虐 / いじめる): resolved.** The 虐 card and the いじめる article now agree on いじ + める in 虐める, recognition-only.
- **O6 (藩 formation): partially resolved.**
  - The Meaning paragraph is fixed and matches the fresh observation.
  - See F3 for the remaining line.
- **L3 (footer IDs not opened): resolved.** 1218560, 1360930, 1427360, 1434250, 1477720, 1481670, 1592250 and 1591430 are all present and match their uses.
- **L6 (changelog wording on the 虐 card): resolved textually.** It belongs to the comprehensibility facet.

**F3 (minor, residual wording, `kanji/藩.md` Notes).** "The historical enclosure meaning is separate from the modern domain explanation" is an unchanged line. It reintroduces a chronology the fresh observation says is not established. It also labels the domain sense "modern", although the card's own opening calls 藩 a historical domain. Suggested wording: "The enclosure meaning is listed separately from the domain sense." I did not flag this line initially.

**Regressions in the changed passages.** None found in the 虞 cells, 虐, 平衡, 藩主 or 衰える. The 虞 rows keep the source-only boundary.

## Optional (unchanged, still optional)
- O2: おそれがある register and the negative form.
- O3: the 蛮勇 "savage valour" gloss.
- O4: the 衰える footer cites 1173860 (栄える) and 1600620 (はえる) without using them in the prose.
- O5: the 虐待 article uses 濫用, while the ichi1 spelling of 1549120 is 乱用.
- 海藻 and 藩 mention わかめ/昆布 and 藩士, but their footers omit the supplied entries (1324440, 1579150, 1681770).
- The 虐 card omits the ten-stroke annotation note that the 衷 card carries.

## Limits
- Kanjipedia claims rest on author observations. The attributions for 蛮勇 (0005783900) and 衰 (0003747300) remain unverified because the author's re-fetches were denied.
- The 虞美人草 Kanjipedia page failed with HTTP 500, so グ rests on JMdict 1245270 alone.
- I made no web requests and have no native-speaker or device verification.
- 諸侯 has `quiz_exclusions: []`, while 藩主 now lists 諸侯. I did not assess that.
