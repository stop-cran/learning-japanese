Snapshot: 9a74cbf81320f539a4983677e2e48111010cec4f

B235 R2 independent correctness and scoped-coverage review (base 929b7783ccad87f4aac36b58698778c085eeb65a). Read-only. I read the packet in place and made no edits or commands. Model: Claude Opus 5.5 (claude-opus-5.5).

## Verdicts (correctness / scoped coverage)
| Path | Correctness | Coverage |
|---|---|---|
| kanji/遼 | CLEAN | CLEAN |
| kanji/邑 | CLEAN | CLEAN |
| kanji/郁 | CLEAN | CLEAN |
| kanji/銑 | CLEAN | CLEAN |
| kanji/錘 | CLEAN | CLEAN |
| words/遼遠 | NEEDS FIX (low, F1) | CLEAN |
| words/都邑 | CLEAN | CLEAN |
| words/郁郁 | CLEAN | CLEAN |
| words/銑鉄 | CLEAN | CLEAN |
| words/紡錘形 | CLEAN | CLEAN |
| kanji/形 (retained, changed passages) | CLEAN | CLEAN |
| kanji/紡 (retained) | CLEAN | CLEAN |
| kanji/遠 (retained) | CLEAN | CLEAN |
| kanji/都 (retained) | CLEAN | CLEAN |
| kanji/鉄 (retained) | CLEAN | CLEAN |

## Actionable finding
**F1. Low. words/遼遠, Distinctive-meaning passage: "The dictionary examples of 遼遠 all come from written texts" (or equivalent wording with "all").**
- **Impact:** This is a minor factual overstatement about the sources. It could mislead a learner into thinking 遼遠 is attested only in literary quotations, when dictionaries also give everyday set phrases such as 前途遼遠.
- **Evidence:** Live Kanjipedia (kotoba/0007186500) gives a made-up example about the road to a goal still being long. The Daijisen entry also has the dictionary-made 前途遼遠 phrase (per the packet). Only the fragment from Setsurei's 真善美日本人 about lands lying far away is a textual citation. The written, formal register claim itself is correct. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
- **Remedy:** Reword to "the literary examples the dictionaries cite come from written texts", or drop "all" and say that dictionary usage examples are formal set phrases like 前途遼遠.
- **Confidence:** High.

No other errors found.

## Optional suggestions (not defects)
- **邑 and 錘 Notes (no reading question):** State explicitly that おう (邑) and つい (錘) are themselves valid readings (Kanjipedia 邑 オウ; Kadokawa via Kanjipedia 錘 音符垂(スイ)→(ツイ); 字通 スイ・ツイ). That is why offering them as wrong choices would be unfair. The current wording implies this but does not say it.
- **銑:** If the card calls 説文解字 "the oldest Chinese character dictionary", "the earliest surviving / classic early character dictionary" is safer.
- **銑鉄:** JMdict marks it news2 and spec2, so it is technically a JMdict-common (P) word. The card makes no commonness claim, so this is no error. Just avoid calling it uncommon in JMdict terms if that is ever added.

## What I verified (highlights)
**遼遠**
- Daijisen live entry: Setsurei's sentence from 真善美日本人 about not knowing the far-off lands beyond China and India. The attribution, the fragment boundary and the なる (older attributive) usage are correct. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
- Earliest attestations: 兵範記 仁安二年 1167 and 真善美日本人 1891.
- JMdict lists it as a noun and a な-adjective.

**都邑**
- Daijisen live entry: Yanagita's sentence from 山の人生 saying that strange stone-throwing incidents often happen even in towns. The attribution and fragment are faithful. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
- The 石打 explanation (stones thrown by an unseen agent, linked to 天狗の礫 / mountain-hut lore) is consistent with the Aozora text evidence. The translation is faithful.
- 続日本紀 708 and 文明論之概略's phrase about building houses and founding towns (1875) are correct. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]

**郁郁**
- Live Daijisen: a タリ adjective marked as classical, with sense 1 a flourishing culture and sense 2 a rich fragrance, plus an example with 青々. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
- Live Kanjipedia examples: walking through a fragrant plum grove (郁郁とした) and sensing a flourishing culture (郁郁たる). These support the たる and と / とした usages. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
- JMdict: adj-t and adv-to, and lists 郁々. The iteration-mark spelling note and the "type 郁 twice, not 々" hint are consistent.
- The Analects (八佾), on the flourishing culture of Zhou, is confirmed via the Seisenban and 字通. 郁郁青青 and 岳陽楼記 are confirmed via Kanjipedia. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]

**銑鉄 and 溶銑**
- Live Daijisen 銑鉄: reduced from iron ore in a blast furnace; 3–4% carbon; small amounts of silicon, sulfur and phosphorus; hard and brittle; mostly used for steelmaking, partly for castings; also called ずく鉄.
- The 世界大百科 line on more than 2.0% carbon is consistent.
- Live Daijisen 溶銑: "melting pig iron by heating; also, molten pig iron". The スラグ用語集 gives "molten iron / hot metal". The card's senses are correct.

**銑**
- 精錬された金属 (original sense) and 字通's sound element 先, with its 説文 quotation on metal with a lustre, are confirmed. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
- Removed from the Jōyō list in 2010 and moved to 人名用漢字: correct.
- 14 strokes: correct.

**錘**
- Live Kanjipedia: 16 strokes; スイ, つむ, おもり; 紡錘 and 鉛錘; formation 形声 音符垂(スイ)→(ツイ), meaning the weight hung on a steelyard (balance-beam weight). The ツイ formation note and the balance-weight original sense are therefore confirmed.
- The つむ and おもり headings and the 2010 Jōyō removal are confirmed.

**邑**
- Live Daijisen: 人名用漢字, ユウ (イフ), kun むら, 郷邑 / 城邑 / 村邑 / 都邑, 采邑 / 封邑, and the おおざと radical name.
- 7 strokes and the Kanjipedia 会意 formation are consistent with the card.

**郁**
- Live Daijisen: イク; senses かぐわしい (馥郁) and 文化が盛ん (郁郁).
- 名のり あや・か・かおる・たかし・ふみ.
- 形声 with 音符有 is confirmed.

**遼**
- 15 strokes (KANJIDIC2 also lists 14 as a variant; 字通 gives 15 / old form 16).
- 形声 with 音符尞.
- Liao dynasty 916–1125 (Khitan / 契丹): correct.

**紡錘形**
- JMdict lists it as a noun and a の-adjective.
- 博物図教授法 (1876–77) is confirmed.
- Seisenban gloss つむがた (紡錘(つむ)に糸を巻いた形) is confirmed.
- The fish-morphology usage (Wikipedia 魚類用語) is confirmed.

**Rejected support candidate 紡錘 (06-publisher-evidence rejectedSupportCandidates; the brief's "04-declarations" label is off)**
- JMdict 1519920 has an unrestricted つむ reading, which collides with the retained 積む and 摘む cards. Rejecting it is sound.
- 紡錘 is still explained inside the 錘 and 紡錘形 cards, so there is no coverage gap.

**Reading allocation**
- Selected readings: 遼 リョウ, 郁 イク, 銑 セン.
- Recognition-only: 邑 ユウ, 錘 スイ / つむ / おもり. Source-only: 邑 むら.
- The 邑 and 錘 exclusion is justified by the collision evidence (おう appeared as a wrong option in 31 arms, つい in 7).

**Retained diffs (形, 紡, 遠, 都, 鉄)**
- These only add links, word rows and JMdict IDs for the new words. All are accurate, and nothing outside the direct interactions changed.

**Learner coverage**
- Each card gives what is needed to recognize and use the item: the reading, core senses, register and grammar pattern, a typical collocation, and look-alike or allocation notes.
- I saw no missing must-have usage.

## Material read and limits
- **Packet, read in order, all complete with no access denials:** shared-read-list.json; 01-snapshot.json; 02-articles-01..05; 03-retained.diff; 04-declarations.json; 05-relevant-families-01.xml and -02.xml; 06-publisher-evidence.json.
- **Packet files not read:** family-index.json, families-*.xml, preselection-*.json/.tsv, 07-strokes.json and word-donor-screen.json. I took stroke counts from the KANJIDIC2 data in 04 and from Kanjipedia.
- **Live public pages checked:**
  - Weblio (Digital Daijisen etc.): 遼遠, 都邑, 郁郁, 銑鉄, 溶銑, 邑, 郁.
  - Kanjipedia: 郁郁 (kotoba/0000197200), 遼遠 (kotoba/0007186500), 錘 (kanji/0003765000).
- **Checked only via publisher notes in the packet, not live:** 字通 entries, Nikkoku Seisenban dates and citations, Kanjipedia 邑 / 遼 / 郁 / 銑 formation details, 世界大百科 2.0% carbon, 博物図教授法, Kanjipedia 邑 巴 / seated-person explanation, 字通 郁 "originally a place name", Daijisen 封邑 (封邑 was also seen live), and the Aozora 山の人生 passage (supplementary evidence only). Of these, only the 字通 郁 place-name and Kanjipedia 邑 巴 points are effectively unverified independently; I found nothing contradicting them.
- I used no Git, primary checkout, other agents or other reports.