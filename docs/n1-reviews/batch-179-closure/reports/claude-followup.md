# B179 confirmation: de18b6e7b941b2d742d67675f97ef8278ae0bf46 vs fcc8760acefe51cf63654b5eda239c0ae0318fdb

## Snapshot
- Revision id as supplied. I did not hash-verify it. I did not read `confirm-manifest-1.txt` or `confirmation-inventory.json`, but the seven articles I read match the seven in `confirm-diff-1.txt`.
- Reviewer: Claude Sonnet 5.5.
- Facet: correctness plus scoped coverage. Comprehensibility, quiz and label safety, and consistency are **not reviewed**.

## Scope
- **Read in full:**
  - `confirm-articles-1.txt`: the seven changed articles, 添, 漂, 漆, 交渉, 淑女, 漂流 and 生涯.
  - `confirm-diff-1.txt` and `confirm-source-evidence.json`.
  - `confirm-families-1.txt`, which holds the JMdict entries.
  - `confirm-comparison-1.txt` and `confirm-comparison-2.txt`: 人命, 関連, 議論, 沿う, 渦中, 寄り添う, 添える, 漆, 添付.
- I did not re-read the other 19 sample articles byte for byte. The 渦中 and 寄り添う texts I saw match my earlier reading. The diff shows no change to the rest.

## Verdicts (changed articles)

| Article | Correctness | Scoped coverage |
|---|---|---|
| kanji 添 | CLEAN | CLEAN |
| kanji 漂 | CLEAN | CLEAN |
| kanji 漆 | CLEAN | CLEAN |
| 交渉 | CLEAN | CLEAN |
| 淑女 | CLEAN | CLEAN |
| 漂流 | CLEAN | CLEAN |
| 生涯 | CLEAN | CLEAN |

I found no regression in any revised passage.
- **添:** "meeting expectations" and "accompanying, staying beside" match JMdict 1440810 senses 1 and 2. Following a plan or standard rests on Daijisen 沿う sense 2, per the author recheck. JMdict marks the 添う spelling only on 沿う sense 3 (expectations).
- **漆:** the 七 family 1319210 has 漆 as a rarely used kanji form, with s_inf "漆 is used in legal documents". Its しち and なな readings are not restricted.
- **交渉:** 議論 matches JMdict 1226160. 関連 matches 1216060.
- **淑女:** sense 2 of 1337350, "(female) pervert", Internet slang, is stated correctly.
- **生涯:** the 人命 comparison matches JMdict 1369400, "(human) life". Example 2 is now described accurately.
- **漂流:** the waterborne citation is hedged by "especially".

The unchanged 渦中 and 寄り添う are CLEAN for correctness, now on supplied source evidence (see Findings).

## Findings: reconciliation of my earlier items

1. **Original Finding 1 (添 "following" wording): RESOLVED.**
   - The note now lists accompanying, staying beside and meeting expectations. It treats following a plan or standard as a separate, Daijisen-supported use.
   - Author recheck: Daijisen 沿う sense 2 permits 添う/副う for 方針や基準. This confirms my original hedge that a Daijisen sense might justify it.
   - The 沿う caution and the metadata (1440810 plus a Daijisen link) are added.
   - Provenance: author recheck, not my fresh access.
2. **Original Finding 2 (渦中 "middle of swirling water"): RESOLVED on supplied evidence.**
   - The article is unchanged. The record cites Daijisen sense 1, 水のうずまく, with sense 2 for the incident.
   - It is consistent with JMdict 1172350's broader "vortex / maelstrom / whirlpool" sense 1. Local attribution was optional and is not adopted.
   - The article already cites Daijisen on its Dictionary line.
3. **Original Optional 1 (寄り添う emotional sense): RESOLVED on supplied evidence.**
   - Daijisen sense 2 (気持ちを思いやって) is recorded.
   - The article already attributes this sense to Daijisen and the physical sense to JMdict 1219640. The constructions are unchanged and correct.
4. **Original Optional 2 (淑女 wording): RESOLVED.** The text now reads "sense 2 of the same entry", with 1337350 sense 1 taught and sense 2 noted separately.
5. **Original Optional 3 (生涯): PARTIALLY RESOLVED.**
   - The example 2 wording is fixed.
   - "Career" (JMdict sense 1) and the homophone 渉外 remain unmentioned. That is optional and not required.
   - The title is now narrower ("a person's whole lifetime"). The body still covers the adverbial sense. I count this as a teaching choice, not an error.
6. **Original Optional 4 (漂流): RESOLVED, with one withdrawal.**
   - The Daijisen sense 1 citation is added: drifting at sea with wind or tide (風や潮のままに).
   - **Withdrawn:** my claim that 漂泊 is a homophone was my error. Complete JMdict 1617220 in `confirm-families-1.txt` gives 漂泊 as ひょうはく, against 漂流 ひょうりゅう. 漂白 (1489280) is also ひょうはく. No homophone note is needed.
7. **Original Optional 5 (unmentioned readings and forms): OPTIONAL, not adopted.**
   - This covers 涯 みぎわ, 淑 よ.い, 渉 かか.わる, 滋 しげ.る/ま.す, 添附, 副える and 滋味. None is required.
   - The 漂 card also dropped its Kanjipedia-only さらす note. That reduces disclosure but is not a defect: the reading is not in the frozen inventory, and other cards do not list such readings.

**New findings: none demonstrated.**

## Optional
- **漆 card, シチ wording.**
  - "Digital Daijisen also records シチ… These belong to the numeral use" could be read as saying Daijisen's シチ is numeral-specific. The supplied evidence only says Daijisen records シチ at the character heading.
  - The learner conclusion (シチ is not a reading of うるし or しっき) is sound. Optionally tighten "These" to "JMdict's しち and なな".
- **交渉:** the 関連 overlap could say that 交渉's relations sense concerns dealings between parties, while 関連 concerns things being connected. The 没交渉 gloss already covers this.

## Limits
- **Source access.**
  - I had no fresh Daijisen or Kanjipedia access. My earlier fetch attempt was denied by the permission layer, and I made no new fetch this round.
  - The Daijisen points (寄り添う sense 2, 渦中 sense 1, 沿う sense 2, 漂流 sense 1, 人命) come from the author's `confirm-source-evidence.json`: heading, sense number and a short clause. The evidence is internally consistent and does not conflict with JMdict. I credit it as author-supplied, not independently verified.
- **JMdict:** the JMdict conclusions come from the supplied `confirm-families-1.txt` extract, not a live fetch.
- Other facets and native or device verification are not reviewed. I make no model ranking.
