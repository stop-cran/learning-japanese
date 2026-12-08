B218 independent Japanese/source correctness and scoped-coverage review. Candidate: dd2edee8e82a00f501643b0902b3d55e0474e0a4. Parent: acf0e92b7597125d4f692cd39adf40eaf81367c5. contentVersion: 959323af2eeaec96. The review was read-only and I made no edits. There were no access denials.

## Overall

- Correctness is CLEAN on all 13 paths.
- Coverage is CLEAN on 11 paths. Two have low–medium coverage gaps (NEEDS FIX): 優渥 and 澪つくし.
- No blocking errors were found.

## Verdicts by path

| Path | Correctness | Coverage |
| --- | --- | --- |
| 渚 | CLEAN | CLEAN |
| 渚畔 | CLEAN | CLEAN |
| 渥 | CLEAN | CLEAN |
| 澪 | CLEAN | CLEAN |
| 熙 | CLEAN, with one optional wording fix | CLEAN |
| 優渥 | CLEAN | NEEDS FIX (low–medium) |
| 澪つくし | CLEAN | NEEDS FIX (low–medium) |
| 康熙字典 | CLEAN | CLEAN |
| 優, 典, 字, 康, 畔 (retained) | CLEAN | CLEAN |

### Retained paths (優, 典, 字, 康, 畔)

The diff only adds reading rows and JMdict metadata for 1539090, 1278710 and 1883400. Each row maps the right reading:

- 優: ユウ in ゆうあく
- 典: テン in じてん
- 字: ジ in じ
- 康: コウ in こう
- 畔: ハン in しょはん

## Defects

**D1 — 優渥 coverage (low–medium, confidence high)**
- **Location:** the 優渥 word article in 02-articles-02.txt, in the description and example 1's English/note.
- **Problem:** the article never says that 優渥 classically describes the graciousness of a superior, especially the Emperor, or that speakers use it deferentially. Example 1's English also leaves out that the Emperor and Empress gave the words.
- **Impact:** learners miss the word's register and may use it for ordinary kindness between equals.
- **Fix:** add one sentence on the register, for example: "used of a superior's (classically the Emperor's) gracious favor or words; deferential and formal". Name the imperial speaker in example 1.
- **Evidence:**
  - Daijisen gives the example 「聖慮の―なるに感泣し」.
  - Nihon Kokugo Daijiten (NKD) gives the examples 太上皇 and 帝家.
  - Jitsū gives the sense 恩沢・天恩.
  - Diet speech 1 (Upper House, 1993-06-02, speech 19, 板垣正) reports gracious words from the Emperor and Empress to representatives of the bereaved families.
  - Diet speech 2 (Lower House, 1984-04-12, speech 330) is a deferential use toward a 御提言.
  - Both retellings in the article are accurate.

**D2 — 澪つくし coverage (low–medium, confidence high)**
- **Location:** the 澪つくし word article in 02-articles-02.txt.
- **Problem:** the article omits that the word is a poetic term (JMdict 2025520 flags it as poetical) and omits the classic waka pun on 身を尽くし.
- **Impact:** learners miss the word's main literary use.
- **Fix:** add one sentence on its poetic use and the 身を尽くし pun.
- **Evidence:**
  - JMdict 2025520 flags the word as poetical.
  - The Osaka city emblem page says 「古歌にもよまれている」.
  - The Heibonsha encyclopedia (世界大百科, via Kotobank) describes the play on 身を尽くし and traces this poetic usage to the Man’yō period.
- **Already correct:** the parts explanation (みお + particle つ + くし "stake", per Daijisen's heading みお‐つ‐くし) and the readings みおつくし／みおじるし／れいひょう／みおづくし (obsolete).

## Optional points

- **熙:** the article says "Jitsū discusses [the 説文 燥く sense] as an old interpretation". Jitsū actually says 「乾燥の意ではなく」, so it rejects that sense. Suggest "Jitsū rejects the 説文 'dry' reading". This is low severity.
- **Quiz reading for 渚:** the selected quiz reading is ショ, not the main reading なぎさ. This is a policy choice, not a defect.
- **Shin Jigen attribution (withdrawn):** I first suspected the Shin Jigen attributions for the 屋, 零 and 熙 sound components were unsupported. They are supported. Kanjipedia's なりたち sections are quoted from 『角川新字源 改訂新版』:
  - 渥: 形声, with 屋 as the sound component, read ヲク→アク.
  - 澪: 零 as the sound component.
  - 熙: 形声, with fire plus a sound component read キ.

  Jitsū also agrees on 屋 and 零.

## Sources viewed directly

**Packet**
- shared-read-list.json
- 00 through 05, read in full (04-declarations.json in three ranges)
- 21-print-source-bindings.json

**NDL scans**
- Crops: garden-a.jpg, garden-b.jpg and lake.jpg.
- Full IIIF pages.
- The 1935 garden guide locates the snow-viewing lantern at the water's edge and gives the dimensions retold in 渚畔 example 1.
- 1895 essay: 「…釣遊せし西湖の渚畔…」. This matches 渚畔 example 2, which renders the lake 西湖 generically as 湖. That is acceptable.

**Diet API speeches**
- The two 優渥 speeches above.
- 116404132X00120060605_233 (2006-06-05, Lower House, Minister 小坂憲次) describes the old-form 國 as a 康熙字典-style printed form. This supports the article's 國/国 context.

**Kotobank**
- 渚: Daijisen, NKD and Jitsū. They give なぎさ・す, 者 as the sound component, sense 2 す (a sandbank), and NKD adds rivers.
- 渚畔: Jitsū gives しよはん = なぎさ.
- 渥: Daijisen gives アク with the senses 手厚い and ねんごろ. Jitsū gives the sound readings アク・オウ, the native readings あつい・ひたす・うるおう, and 声符は屋.
- 優渥: Daijisen, NKD and Jitsū, as cited under D1.
- 熙: Daijisen gives three senses and notes 煕 as the 正字 and 熈 as a variant. Jitsū heads the entry 14画 with (旧字)煕 13画.
- 澪: Daijisen gives レイ and みお, with the senses channel and wake. Jitsū gives 声符は零 and the native readings みお・しずく.
- 澪つくし: Daijisen and 世界大百科.

**JMdict (via the jisho API)**
- 熙熙 (きき), marked rare.
- 熙春茶 (ひちゅんちゃ, hyson tea).
- 2025520 (澪標／澪つくし).
- 1278710 (康煕／康熙字典, こうきじてん, 1716, 214 radicals).
- 1883400 (渚畔), marked archaic.

**Kanjipedia**
- 渥: 12 strokes. Readings アク and あつい・うるおい. Senses あつい「渥恩」「優渥」 and うるおう. Compounds 渥恩 and 渥い.
- 熙: 15 strokes. Readings キ and ひかる・ひろい・やわらぐ・よろこぶ・たのしむ・ああ. Variants 煕 and 熈. Compounds 熙熙 and 熙る.
- 澪: 16 strokes. Readings レイ and みお. Gives 澪標 (レイヒョウ／みおつくし).
- 渚: readings ショ and なぎさ・みぎわ. Senses なぎさ and す (中州).
- All of these match the articles and the declarations: 熙 やわらぐ and ああ, 渚 みぎわ, and 渥 うるおい.

**Osaka**
- City emblem page: みおつくし, 古歌, 難波江 shallows, and the emblem dates from 明治27年4月 (April 1894).
- The council's emblem page describes three combined markers, supporting the three-marker claim.

**Other**
- Tokyo Metropolitan Library digital showcase 016/01: spelled 康煕字典, completed 康煕55年 (1716), over 47,000 characters, arranged by radical and stroke count. The page shown is 子集下 「十」部 一画. Verified.
- CODH/NIJL 200017248: 統一書名 is 康煕字典. The catalogue entry exists.

## Accepted as recorded, not independently checked

- The 1935 and 1895 publication dates (I only saw the page scans).
- The Daijisen 康熙字典 headword page, which I did not fetch. Its facts are covered by JMdict and the Tokyo library page.
- The speech audio and API IDs beyond the three speeches above.
- The stroke diagram images.

## Limits

I did not view Jitsū or Shin Jigen in print; I relied on the kotobank and Kanjipedia excerpts. Exact line numbers are not given for D1 and D2; they apply to those two whole articles.