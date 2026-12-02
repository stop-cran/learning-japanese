"""Off-runtime B182 draft; publication requires independent review and delivery gates."""
BASE = "0a00adb3fcde41ae5fef2f334d96417feb51cb9f"
MEMBERS = list("班瑠璃甲疎疫疾痘痢痴")
WEBLIO_WORDS = set()
ADDITIONAL_FORMS = {
    "comparisons": ["団体", "主宰", "人口", "遠い", "青", "青い", "不平", "苦情",
                    "こぼす", "がたがた", "がちゃがちゃ", "ぐずぐず", "ぶうぶう", "ぶつぶつ"],
    "readings": ["疾い", "疾る", "疾っくに", "疫病", "痴か"],
}
ADDITIONAL_IDS = {
    "瑠璃": ["1651220", "1569400"],
    "甲板": ["2835045"],
    "疫病": ["1175070"],
    "愚痴": ["2795180"],
    "音痴": ["1517000"],
}
REUSES = {
    "速い": {"spelling": "疾い", "entryId": "1404975", "senses": [1], "senseNumber": 1, "rare": True},
    "走る": {"spelling": "疾る", "entryId": "1402540", "senses": [1], "senseNumber": 1, "rare": True},
    "とっくに": {"spelling": "疾っくに", "entryId": "1320570", "senses": [1], "senseNumber": 1, "rare": True},
}
COMMON_EXTRA = {"疾": ["速い", "走る", "とっくに"]}
SUPPORT_SPELLINGS = {}
ROW_DISPLAY = {
    ("疫", "ヤク"): "&疫病 やくびょう — epidemic; plague (an additional reading of the article's えきびょう)",
}
ROW_NOTES = {
    ("甲", "カン"): "Read the whole deck word かんぱん; 板 is ぱん here. The same word also has the reading こうはん.",
    ("疫", "ヤク"): "JMdict and Kanjipedia explicitly recognize やくびょう. Here 疫 supplies やく and 病 supplies びょう; the linked article teaches both readings.",
    ("疾", "シツ"): "The complete words are しっかん and しっそう, with a small っ rather than an unchanged しつ before the second element.",
}

# reading, entry, selected senses, title, type, tags, direct exclusions, body
words = {
    "班": ("はん", "1481640", [1, 2], "task group; squad", "kango",
            "noun, groups", ["組", "集団", "グループ", "チーム", "団体"], """
## Meaning

班 is a group or team organized as a unit, for example for a classroom activity or a shared task. It can also name a military squad or section. It does not specify a fixed number of members.

- 五人ずつの班に分かれてください。 (ごにんずつのはんにわかれてください。) — Please divide into groups of five.
- 私たちの班は受付を担当します。 (わたしたちのはんはうけつけをたんとうします。) — Our group will handle reception.

The first sentence gives the number of people in each group, not the number of groups. 班に分かれる means to split into groups; 班で作業する (はんでさぎょうする) means to work as a group.

## How the kanji combine

The single @班 writes はん, its on reading. There is no second character to divide. The dictionary also records ぱん in suffix uses; learn numbered or fixed expressions with their actual reading rather than changing the standalone はん.

## Synonyms and antonyms

&組, &グループ and &チーム overlap in group or team uses. &集団 and &団体 can refer more broadly to a group considered together or an organized body. These are tendencies, not rigid boundaries. A &班長 is the group's leader, not the whole group.

## Distinctive meaning

班 often presents a subdivision for a particular activity. A class can split into several 班 without changing its class name. It is not a general replacement for every compound containing 組, and the classroom examples do not imply a military setting.
"""),
    "班長": ("はんちょう", "1481650", [1], "group leader; squad leader", "kango",
              "noun, groups, role", ["主宰"], """
## Meaning

班長 is the leader of a group or squad called a 班. The role may belong to a classroom activity, a work group or a military unit.

- 班長を一人選びましょう。 (はんちょうをひとりえらびましょう。) — Let's choose one group leader.
- 班長が班の意見をまとめた。 (はんちょうがはんのいけんをまとめた。) — The group leader brought together the group's opinions.

In the first sentence, 一人 counts the leader being chosen. In the second, が marks the leader as the person who organizes the opinions.

## How the kanji combine

@班 is the group and @長 its head or leader here: the head of a group. ハン + チョウ gives はんちょう, with a long final vowel. 長 does not mean physical length in this compound.

## Synonyms and antonyms

&班 names the group itself. 班員 (はんいん) is a member of that group. A leader is also a member, so these are roles rather than strict opposites. &主宰 has a broader directing or presiding sense; it does not specifically identify the leader of a 班.

## Distinctive meaning

班長 does not by itself identify a teacher, company president or military rank. The group and setting establish the responsibility. Calling a student 班長 need not imply authority outside that activity.
"""),
    "瑠璃": ("るり", "1555900", [1, 2, 5], "lapis lazuli; lapis blue", "kango",
              "noun, gemstone, color", ["青", "青い", "ガラス"], """
## Meaning

瑠璃 names lapis lazuli, a blue ornamental stone. It can also name its rich blue color, as a shortened form of 瑠璃色 (るりいろ).

- 博物館で瑠璃の玉を見た。 (はくぶつかんでるりのたまをみた。) — I saw a lapis-lazuli bead at the museum.
- 布を瑠璃色に染めた。 (ぬのをるりいろにそめた。) — I dyed the cloth lapis blue.

The first example concerns a stone object. In the second, 瑠璃色 identifies a color; it does not say that the cloth contains the stone.

## How the kanji combine

@瑠 supplies る and @璃 supplies り in the established word. Both have jewel-related associations, but this is not an ordinary descriptive phrase meaning 'lapis plus glass'. Kanjipedia traces the word to Sanskrit; the two characters together write a borrowed name. The classification here groups it with vocabulary transmitted through Chinese-character words.

## Synonyms and antonyms

ラピスラズリ is another name for lapis lazuli. &青 and &青い are broader blue words, not names of this particular stone. &ガラス is the ordinary modern word for glass material.

## Distinctive meaning

Older uses of 瑠璃 can refer to glass, and Buddhist or literary contexts may require a more specific interpretation. Do not replace ガラス with 瑠璃 in an everyday sentence about a windowpane. The related 玻璃 (はり) has crystal/glass senses; it is not simply another spelling of the lapis-lazuli word.

Word history and senses: [Kanjipedia, 瑠璃](https://www.kanjipedia.jp/kotoba/0007224900).
"""),
    "甲板": ("かんぱん", "1578750", [1], "deck of a ship", "kango",
              "noun, transport", [], """
## Meaning

甲板 is the deck of a ship. This article uses かんぱん; こうはん is another dictionary reading for the same deck sense.

- 乗客は甲板に出た。 (じょうきゃくはかんぱんにでた。) — The passengers went out onto the deck.
- 甲板の上で海を眺めた。 (かんぱんのうえでうみをながめた。) — I looked out at the sea from the deck.

甲板に identifies the place reached in the first example. 甲板の上で locates the viewing in the second.

## How the kanji combine

@甲 contributes the covering or outer-surface association and @板 a board or panel. Together they name the ship's deck. In かんぱん, 甲 is かん and 板 is ぱん; in こうはん they are こう and はん. Learn these whole readings rather than assuming 板 is always ばん after another character.

## Synonyms and antonyms

&船 (ふね) is the ship or boat, not its deck. &床 (ゆか) names a floor surface more broadly. A ship's deck need not be made of wood despite the board character.

## Distinctive meaning

The same spelling also has a separate word read こういた for a tabletop or similar top board. That does not make every table surface a ship's deck or turn こういた into a reading for the two ship examples.
"""),
    "装甲": ("そうこう", "1402300", [1], "armor plating; armoring", "kango",
              "noun, suru-verb, equipment", [], """
## Meaning

装甲 is armor or armor plating, and can also mean equipping something with armor. It is useful for protective coverings on vehicles or vessels.

- この車両は厚い装甲で守られている。 (このしゃりょうはあついそうこうでまもられている。) — This vehicle is protected by thick armor.
- 展示には装甲の構造を説明する図があった。 (てんじにはそうこうのこうぞうをせつめいするずがあった。) — The exhibition had a diagram explaining the armor's structure.

装甲した車両 (そうこうしたしゃりょう) means an armored vehicle. The word alone does not specify the material or thickness.

## How the kanji combine

@装 contributes equipping or outfitting; @甲 contributes armor. The combination can be understood as equipping with armor, and also names the armor itself. The readings are ソウ + コウ, そうこう.

## Synonyms and antonyms

鎧 (よろい) is armor, often discussed as something worn. &殻 (から) is an outer casing such as a shell or husk, not normally a vehicle's manufactured armor plating. &甲板 (かんぱん) names a ship's deck, a different use of 甲.

## Distinctive meaning

Armor is protective equipment, not the vehicle itself. Nor does the presence of 装 mean that 装甲 is ordinary clothing. Translate the established whole word rather than separately substituting 'clothes' and 'first class'.
"""),
    "過疎": ("かそ", "1196220", [1], "underpopulation; depopulation", "kango",
              "noun, population", [], """
## Meaning

過疎 concerns an area with too few residents or a process of depopulation. It is a noun; 過疎の地域 (かそのちいき) describes an underpopulated area.

- この村では過疎が進んでいる。 (このむらではかそがすすんでいる。) — Depopulation is progressing in this village.
- 過疎の問題について話し合った。 (かそのもんだいについてはなしあった。) — We discussed the problem of underpopulation.

過疎が進む presents the situation as developing. The word does not itself specify a numerical population threshold.

## How the kanji combine

@過 contributes excess and @疎 sparseness: being excessively sparsely populated. カ + ソ gives かそ. 'Too sparse' concerns population here, not a mistake made in the past.

## Synonyms and antonyms

&人口 (じんこう) is population as a count. 人口減少 (じんこうげんしょう) is population decline; a declining population is not automatically described as 過疎. 過密 (かみつ), excessive density or overcrowding, supplies the contrasting idea.

## Distinctive meaning

過疎 does not mean that nobody lives in the place. It also does not describe every sparsely arranged set of objects. Learn the population sense rather than using it for a few books on a shelf.
"""),
    "疎遠": ("そえん", "1396680", [1], "estrangement; loss of contact", "kango",
              "noun, na-adjective, relationships", [], """
## Meaning

疎遠 describes a distant relationship or a loss of contact. It can be a noun or a な-adjective.

- 卒業してから、友人と疎遠になった。 (そつぎょうしてから、ゆうじんとそえんになった。) — After graduating, I lost touch with a friend.
- 疎遠になっていた親戚から手紙が来た。 (そえんになっていたしんせきからてがみがきた。) — A letter came from a relative I had fallen out of touch with.

Xと疎遠になる means to become distant from X. 疎遠な関係 (そえんなかんけい) describes a distant relationship.

## How the kanji combine

@疎 contributes lack of closeness and @遠 distance. Their related meanings reinforce social distance here: ソ + エン, そえん.

## Synonyms and antonyms

&遠い (とおい) broadly describes distance. 疎遠 particularly concerns a relationship, so living far away and being out of touch are not the same fact. 親しい (したしい), close or intimate, supplies a useful relationship contrast.

## Distinctive meaning

疎遠 does not require a quarrel or deliberate rejection. The first example can describe friends whose contact simply faded after school. Nor does it mean that the two people have never met.
"""),
    "免疫": ("めんえき", "1533090", [1, 2], "immunity; being accustomed to", "kango",
              "noun, health", [], """
## Meaning

免疫 means immunity. It also has a figurative use for being used to something and not easily affected by it.

- 授業で免疫の仕組みを学んだ。 (じゅぎょうでめんえきのしくみをまなんだ。) — We learned how immunity works in class.
- 彼は多少の批判には免疫がある。 (かれはたしょうのひはんにはめんえきがある。) — He is accustomed to a certain amount of criticism.

免疫がある means to have immunity, or figuratively to be hardened to something. The second sentence is not a medical statement about criticism.

## How the kanji combine

@免 contributes escaping or being spared, and @疫 disease. This provides a useful association for immunity: メン + エキ, めんえき. The character combination is not a complete explanation of the body's defenses.

## Synonyms and antonyms

&疫病 (えきびょう or やくびょう) names an epidemic disease or plague, not immunity. 予防接種 (よぼうせっしゅ) means vaccination; it names a procedure rather than the same concept as immunity.

## Distinctive meaning

The word does not promise that a person cannot become ill. When a sentence says someone has 免疫, the context must establish what it concerns. In the figurative use, 'used to' can be a better English translation than a literal medical phrase.
"""),
    "疫病": ("えきびょう", "1576550", [1], "epidemic disease; plague", "kango",
              "noun, disease", [], """
## Meaning

疫病 is an epidemic disease or plague. Both **えきびょう** and **やくびょう** are dictionary readings. This article's primary reading is えきびょう.

- 昔、この町で疫病が流行した。 (むかし、このまちでえきびょうがりゅうこうした。) — Long ago, an epidemic disease spread through this town.
- その記録には疫病による被害が書かれている。 (そのきろくにはえきびょうによるひがいがかかれている。) — That record describes the damage caused by the epidemic.

疫病が流行する describes its spread; 疫病による identifies it as a cause. The word itself does not name one particular disease.

## How the kanji combine

@疫 contributes epidemic disease and @病 illness. The related meanings reinforce the disease sense. 疫 is えき in えきびょう and やく in やくびょう; 病 is びょう in both.

## Synonyms and antonyms

&病気 (びょうき) is the broader everyday illness word. &免疫 (めんえき) is immunity, not the disease or the epidemic. These associated ideas are not interchangeable nouns.

## Distinctive meaning

English 'plague' may refer to a particular disease or more broadly to a widespread scourge. 疫病 alone does not identify a specific pathogen. In 疫病神 (やくびょうがみ), a god of pestilence or figurative bringer of bad luck, learn the whole expression; using it about a person can be insulting.

Additional reading: [Kanjipedia, 疫病](https://www.kanjipedia.jp/kotoba/0000414100) explicitly also gives ヤクビョウ.
"""),
    "疾患": ("しっかん", "1320580", [1], "disease; medical disorder", "kango",
              "noun, health, medicine", ["病気"], """
## Meaning

疾患 means a disease, disorder or medical condition. It is a medical-context noun, not a verb meaning to diagnose or treat.

- この疾患について医師に質問した。 (このしっかんについていしにしつもんした。) — I asked the doctor about this condition.
- 医師は疾患の特徴を説明した。 (いしはしっかんのとくちょうをせつめいした。) — The doctor explained the characteristics of the disease.

この疾患 means 'this disease/condition'; 疾患の特徴 identifies its characteristics. Neither example names a particular diagnosis.

## How the kanji combine

@疾 and @患 both contribute illness or affliction. Their related meanings reinforce each other. Read the whole word しっかん, with a small っ: シツ + カン does not surface as しつかん here.

## Synonyms and antonyms

&病気 (びょうき) is a broadly useful everyday illness word. 疾病 (しっぺい) also means illness or disease. A symptom, 症状 (しょうじょう), is not automatically the same thing as the disease being discussed.

## Distinctive meaning

The medical label does not by itself mean that the condition is severe, infectious or incurable. 疾 also has a swift/rapid sense in &疾走 (しっそう), but that is not the sense to use when interpreting 疾患.
"""),
    "疾走": ("しっそう", "1320590", [1], "sprint; dash", "kango",
              "noun, suru-verb, movement", ["走る"], """
## Meaning

疾走 is a sprint or dash: running rapidly. It is a noun and can take する.

- 馬が草原を疾走している。 (うまがそうげんをしっそうしている。) — A horse is racing across the grassland.
- 選手たちはゴールに向かって疾走した。 (せんしゅたちはゴールにむかってしっそうした。) — The competitors sprinted toward the finish.

In the first example, を marks the area crossed, not an object acted on. In the second, に向かって gives the direction.

## How the kanji combine

@疾 contributes swiftness and @走 running: rapid running. The complete reading is しっそう, with a small っ and a long final vowel.

## Synonyms and antonyms

&走る (はしる) is the more general verb 'run'. &速い (はやい) describes speed; 速く走る (はやくはしる) means to run fast. 疾走 is not limited to a formally measured sprint race.

## Distinctive meaning

The two examples describe movement, not an illness. Compare &疾患 (しっかん), where 疾 instead contributes disease. Shared characters do not force their compounds to have one fixed meaning.
"""),
    "天然痘": ("てんねんとう", "1439670", [1], "smallpox", "kango",
                "noun, disease, history", [], """
## Meaning

天然痘 means smallpox. It names a particular disease, not every illness that produces spots on the skin.

- 天然痘の歴史について本で調べた。 (てんねんとうのれきしについてほんでしらべた。) — I researched the history of smallpox in a book.
- この資料には天然痘の流行が記録されている。 (このしりょうにはてんねんとうのりゅうこうがきろくされている。) — This document records an outbreak of smallpox.

天然痘の歴史 and 天然痘の流行 specify the disease whose history or outbreak is being discussed.

## How the kanji combine

@天 and @然 together form 天然 (てんねん), 'natural', followed by @痘, pox. Learn 天然痘 as the established disease name, not a free description that could name any naturally occurring rash. The readings give てんねんとう.

## Synonyms and antonyms

&種痘 (しゅとう) names vaccination against smallpox, not the disease. 水痘 (すいとう), also called 水疱瘡 (みずぼうそう), is chickenpox: a different disease despite sharing 痘.

## Distinctive meaning

English 'pox' can appear in several disease names. The full word 天然痘 is needed for smallpox here. These examples teach historical discussion and vocabulary, not how to diagnose a skin condition.
"""),
    "種痘": ("しゅとう", "1328850", [1], "smallpox vaccination", "kango",
              "noun, suru-verb, history, health", [], """
## Meaning

種痘 is vaccination or inoculation against smallpox. It is a noun and can take する.

- この本で種痘の歴史を学んだ。 (このほんでしゅとうのれきしをまなんだ。) — I learned about the history of smallpox vaccination from this book.
- 資料には昔の種痘の記録が残っている。 (しりょうにはむかしのしゅとうのきろくがのこっている。) — The documents preserve records of smallpox vaccinations in the past.

The first example identifies the subject studied. The second concerns records, not an instruction to undergo a procedure.

## How the kanji combine

@種 has a planting or introducing association, while @痘 identifies the pox-related subject. Together they form the established vaccination term. シュ + トウ gives しゅとう; the first syllable is short.

## Synonyms and antonyms

予防接種 (よぼうせっしゅ) is the broader vaccination word. &天然痘 (てんねんとう) is smallpox itself, not vaccination against it. &免疫 (めんえき) concerns immunity rather than naming this particular procedure.

## Distinctive meaning

Do not use 種痘 as a generic word for every vaccine or injection. Its smallpox-specific meaning matters when reading historical records. The characters are a vocabulary aid, not instructions about materials or methods.
"""),
    "下痢": ("げり", "1186540", [1], "diarrhea", "kango",
              "noun, suru-verb, health", [], """
## Meaning

下痢 means diarrhea. It can be used as a noun or with する.

- 昨日から下痢が続いている。 (きのうからげりがつづいている。) — The diarrhea has continued since yesterday.
- 医師に「下痢をしています」と伝えた。 (いしに「げりをしています」とつたえた。) — I told the doctor, 'I have diarrhea.'

下痢が続く describes the symptom continuing; 下痢をする is a useful expression for having diarrhea. The word does not identify its cause.

## How the kanji combine

@下 contributes a downward association and @痢 diarrhea. The established reading is ゲ + リ, げり, not かり or したり.

## Synonyms and antonyms

腹痛 (ふくつう) is abdominal pain, a different symptom that may or may not occur at the same time. &病気 (びょうき) is a broader illness word. Neither is an exact replacement for 下痢.

## Distinctive meaning

Use the word to identify the symptom, not as the name of every stomach problem. The sentences provide language for describing it; they do not establish a diagnosis or treatment.
"""),
    "愚痴": ("ぐち", "1245170", [1, 2], "grumbling; idle complaint", "kango",
              "noun, speech, feelings",
              ["文句", "不満", "不平", "苦情", "こぼす", "がたがた", "がちゃがちゃ",
               "ぐずぐず", "ぶうぶう", "ぶつぶつ"], """
## Meaning

愚痴 means grumbling or an idle complaint, especially expressing dissatisfaction rather than presenting a solution.

- 友人に仕事の愚痴をこぼした。 (ゆうじんにしごとのぐちをこぼした。) — I grumbled to a friend about work.
- 今日は少しだけ愚痴を聞いてください。 (きょうはすこしだけぐちをきいてください。) — Please listen to me grumble for a little while today.

愚痴をこぼす (ぐちをこぼす) is an established expression for complaining. In the first example, に marks the listener and 仕事の identifies what the complaints concern.

## How the kanji combine

@愚 and @痴 both have foolishness or ignorance associations. Their related meanings reinforce one another in the older Buddhist sense of ignorance or folly. The everyday grumbling meaning belongs to the established whole word; do not translate it as two separate insults. The reading is グ + チ.

## Synonyms and antonyms

&文句 overlaps in complaint or grumbling. &不満 and &不平 concern dissatisfaction and complaints. &苦情 can be a complaint made about a problem or service; not every formal complaint is best described as 愚痴.

## Distinctive meaning

Calling someone's words 愚痴 can sound dismissive. People also use it about their own venting, as in the second example. It names the complaint or grumbling, not a person who has an illness or low intelligence.
"""),
    "音痴": ("おんち", "1607660", [1, 2], "tone-deafness; ineptness in a field", "kango",
              "noun, na-adjective, ability", ["下手", "苦手"], """
## Meaning

音痴 describes having no ear for music or being tone-deaf. As a compound ending, it also expresses having little sense or ability in a particular field.

- 私は音痴なので、人前で歌うのが苦手だ。 (わたしはおんちなので、ひとまえでうたうのがにがてだ。) — I am tone-deaf, so I am uncomfortable singing in front of people.
- 私は方向音痴で、よく道に迷う。 (わたしはほうこうおんちで、よくみちにまよう。) — I have a poor sense of direction and often get lost.

音痴な人 (おんちなひと) uses な before a noun. In the second example, 方向音痴 (ほうこうおんち) is the established expression for having a poor sense of direction, not a statement about music.

## How the kanji combine

@音 contributes sound and @痴 a lack of understanding or aptitude here: オン + チ, おんち. In extended compounds, learn the field named before 音痴. Do not infer a general judgment about a person's intelligence from the characters.

## Synonyms and antonyms

&下手 (へた) broadly means unskillful or bad at something. &苦手 (にがて) can concern ability or personal discomfort. These overlap in particular contexts, but 苦手 does not necessarily mean tone-deaf.

## Distinctive meaning

音痴 is not the ordinary word for being unable to hear. In everyday conversation it can be a blunt personal criticism, even when used lightly or about oneself. The examples describe particular abilities, not a medical diagnosis or every aspect of a person's competence.
"""),
}

# title, distractors, direct exclusions, selected examples, meaning, mnemonic, notes, source-only rows
cards = {
    "班": ("group; squad", ["現", "理", "球"], ["組", "団", "隊"],
        {"ハン": ["班", "班長"]},
        "班 concerns an organized group or subdivision, as in &班 and its leader &班長. It need not be military. The indexing radical is 玉; the two 王-like sides belong to the visible character.",
        "Notice the two 王-like sides with strokes between them. Imagine a larger gathering divided into two working groups. This is a memory aid, not a claim about the character's historical formation.",
        "- @組 and @団 also concern groups, and @隊 a squad or troop. These meanings overlap; their English glosses are not safe opposing choices.\n- @現 concerns appearing/present, @理 reason and @球 a ball or sphere. Similar jade-side shapes do not make those words names for teams.",
        {}),
    "瑠": ("lapis lazuli", ["留", "理", "流"], ["璃", "玉", "珠"],
        {"ル": ["瑠璃"]},
        "瑠 is chiefly useful as the first character of &瑠璃 (るり), lapis lazuli and its blue color. Learn that complete word rather than treating 瑠 as an ordinary standalone Japanese noun. 玉 is the indexing radical, appearing as the 王-like left side.",
        "Find the jewel-side shape beside 留. Imagine keeping a blue stone there. The image is a modern mnemonic, not etymology.",
        "- @璃 supplies the second part of 瑠璃. Both characters have jewel/lapis associations; do not invent a semantic rule that separates them into two different minerals.\n- @留 means stay/retain, @理 reason and @流 flow. Keep the left-hand jewel-side strokes when writing 瑠.",
        {"リュウ": ("The frozen source preserves リュウ. No independently checked useful word with this allocation is selected here. The actual linked 瑠璃 is るり, not りゅうり; this source-only reading is not quizzed.", [])}),
    "璃": ("glass; lapis lazuli", ["離", "理", "流"], ["瑠", "玉", "珠", "晶"],
        {"リ": ["瑠璃"]},
        "璃 occurs in jewel-related words such as &瑠璃 (るり), lapis lazuli, and 玻璃 (はり), crystal or glass. These are complete words, not an instruction to use 璃 alone for a modern windowpane. 玉 is the indexing radical, visible as the 王-like left side.",
        "Notice the jewel-side shape and the right-hand component also seen in 離. Imagine a polished stone set apart for display. This is not a historical explanation.",
        "- @瑠 and 璃 share lapis/jewel associations in 瑠璃. @晶 has crystal associations; these overlapping glosses are kept apart in meaning choices.\n- @離 concerns separating, @理 reason and @流 flowing.\n- The 15-stroke count follows this deck's frozen KANJIDIC2 source and stroke animation. Kanjipedia lists 14; the source difference is retained explicitly rather than silently changing the deck's sequence.",
        {}),
    "甲": ("armor; shell; first rank", ["申", "由", "田"], ["殻"],
        {"コウ": ["装甲"], "カン": ["甲板"]},
        "甲 has hard outer-covering and armor associations, as in &装甲, and also marks a first rank or a first party. It is こう in 手の甲 (てのこう), the back of the hand, and 足の甲 (あしのこう), the instep. Learn these uses as words rather than forcing one English gloss into every compound.",
        "The box-like shape with a line extending below can suggest a protective plate. That picture is a modern memory aid, not an account of the earliest written form.",
        "- @殻 overlaps in shell or casing. Kanjipedia also records a nail/claw association for 甲; the ordinary word 爪 (つめ) means a nail or claw.\n- In 甲乙 (こうおつ), 甲 and @乙 label first/second or A/B. Contract labels do not by themselves tell you which party is a buyer, employer or plaintiff in every document.\n- Distinguish @申, whose central line extends above and below, from 甲, whose line extends below. @由 extends upward; @田 is field.",
        {"きのえ": ("甲 (きのえ) is the first of the ten traditional calendar signs called heavenly stems. It is not the name of one of the twelve zodiac animals. This specialized source-only reading is retained but not selected for questions.", ["2397580"])}),
    "疎": ("sparse; estranged; neglect", ["束", "整", "密"], ["粗", "怠", "遠", "通", "徹"],
        {"ソ": ["過疎", "疎遠"]},
        "疎 can describe sparseness, lack of closeness or neglect. &過疎 concerns underpopulation; &疎遠 a distant relationship. There is also a passage/communication branch, as in 疎通 (そつう). The indexing radical 疋 corresponds to the left-hand component.",
        "Notice the left-hand shape beside 束. Picture bundles spaced far apart, with gaps between them. This is a modern-shape mnemonic, not a historical derivation.",
        "- @密 gives a density or closeness contrast; @粗 overlaps in roughness. These are lexical relationships, not a rule that all sparse things are carelessly made.\n- 疎い often uses Nに疎い for knowing little about N. 疎む is a separate transitive verb for shunning someone; do not substitute the adjective for the verb.\n- 疎通 (そつう) can mean communication or unobstructed passage. That branch overlaps the passage associations of @通 and @徹; it does not mean estrangement.\n- @怠 overlaps in neglect, while @遠 overlaps in distance. @束 means bundle and @整 putting in order.",
        {
            "ショ": ("The frozen source and Kanjipedia retain ショ, marked outside the standard-use table there. The linked everyday examples use ソ. No useful independently verified ショ example is selected; this row is source-only.", []),
            "うと.い": ("疎い (うとい) — distant from someone; unfamiliar or ill-informed about something. The pinned spelling has no qualifying priority tag, so this is source-only recognition rather than a new word article or question.", ["1396620"]),
            "うと.む": ("疎む (うとむ) — shun or avoid someone, a transitive godan verb. JMdict notes frequent passive use. No qualifying spelling tag is present; retained as source-only, not quizzed.", ["1396650"]),
            "まば.ら": ("疎ら (まばら) — sparse or scattered. JMdict usually writes the word in kana and gives its priority tag to the reading, not this kanji spelling. The source-only row preserves that distinction; no tag is transferred to 疎ら.", ["1396660"]),
        }),
    "疫": ("epidemic disease", ["役", "投", "疲"], [],
        {"エキ": ["免疫", "疫病"], "ヤク": ["疫病"]},
        "疫 concerns epidemic disease. &疫病 names such a disease or plague, while &免疫 means immunity. The left-and-top component is the illness radical 疒.",
        "Notice the illness-side shape and the right-hand strokes shared with 役. Imagine an outbreak requiring a response. This is a memory aid, not a proposed origin.",
        "- エキ and ヤク are both retained standard readings. The linked 疫病 article explicitly teaches えきびょう and やくびょう; it does not hide the alternative behind one primary metadata reading.\n- @役 concerns a role or duty, @投 throwing and @疲 fatigue. A similar right-hand component does not give them an epidemic meaning.\n- The illness-side component also appears in @疾, @痘 and @痢. Read the full words rather than treating all illness terms as interchangeable.",
        {}),
    "疾": ("illness; swift", ["矢", "知", "疲"], ["病", "症", "速", "早", "敏"],
        {"シツ": ["疾患", "疾走"]},
        "疾 has both illness and swift/rapid branches. &疾患 (しっかん) is a medical disorder; &疾走 (しっそう) rapid running. Neither branch should replace the other mechanically. 疒 is the illness-side radical.",
        "Notice 矢 inside the illness-side shape. Use two memory images: illness on one side and an arrow's speed on the other. This is a modern mnemonic, not a claim that the two meanings have one literal composition.",
        "- @病 and @症 overlap the illness branch. @速, @早 and @敏 overlap fast/quick associations; they are not safe opposing meaning choices here.\n- In rare 疾い (はやい), 疾 writes はや and い remains kana. The linked &速い article handles the speed sense, not an early-arrival example through &早い.\n- Rare 疾る (はしる) and 疾っくに (とっくに) are recognized in &走る and &とっくに. These spellings do not replace the ordinary primary forms or create extra selected readings.\n- @矢 is an arrow, @知 knowing and @疲 fatigue. Distinguish the surrounding illness-side strokes.",
        {"はや.い": ("疾い (はやい) is a rare spelling in the &速い / &早い family. It is recognized through 速い for fast/swift, not through the early-only restricted senses. The canonical primary metadata is preserved; this source-only kun reading is not quizzed.", ["1404975"])}),
    "痘": ("pox; smallpox", ["豆", "短", "疲"], [],
        {"トウ": ["天然痘", "種痘"]},
        "痘 appears in pox-related disease words. &天然痘 is smallpox and &種痘 vaccination against it. 水痘 (すいとう) instead names chickenpox, so 痘 alone does not uniquely identify smallpox. 疒 is the illness-side radical.",
        "Find 豆 inside the illness-side shape and picture small bean-like spots. This is a visual memory aid, not a medical diagnosis or an etymological claim.",
        "- @豆 means bean; @短 short; @疲 fatigue. The shared 豆 shape in 短 does not give it a disease meaning.\n- Learn 天然痘 and 水痘 as distinct whole words. A rash by itself is not evidence that either named disease is present.",
        {}),
    "痢": ("diarrhea", ["利", "梨", "疲"], [],
        {"リ": ["下痢"]},
        "痢 concerns diarrhea, especially in the useful word &下痢 (げり). 赤痢 (せきり) is dysentery, a particular disease term rather than a label for every case of diarrhea. 疒 is the illness-side radical.",
        "Notice 利 inside the illness-side shape. Use the enclosure to remember that this is the symptom-related character, not the useful/profit character 利 alone. This is a modern-shape mnemonic.",
        "- @利 concerns benefit or advantage and @梨 a pear. Similar internal strokes do not make either a name for diarrhea.\n- @疲 concerns fatigue, not the bowel symptom. Learn the complete 下痢 reading げり; 下 is げ here.",
        {}),
    "痴": ("foolishness; infatuation", ["知", "疾", "疲"], ["愚"],
        {"チ": ["愚痴", "音痴"]},
        "痴 has foolishness or ignorance associations and can concern being absorbed in desire. In useful complete words, &愚痴 is grumbling and &音痴 tone-deafness or a lack of aptitude in a field. Do not use the component to diagnose or insult a person. The indexing radical is 疒.",
        "Find 知 within the illness-side shape. Use the extra enclosure to distinguish 痴 from the ordinary knowing character. This is a shape mnemonic, not a claim that intellectual ability is an illness.",
        "- @愚 overlaps in foolishness. @知 is knowing, @疾 illness or swiftness and @疲 fatigue.\n- 痴れる (しれる) is not 知れる (しれる), 'become known'. The matching pronunciation does not make the words synonyms.\n- 痴漢 (ちかん) ordinarily means a groper or molester, not simply a foolish person. The meaning of the whole word matters.",
        {
            "し.れる": ("痴れる (しれる) — become befuddled or entranced, often in 酔い痴れる (よいしれる). The pinned spelling has no qualifying tag; this source-only reading is not selected for a question.", ["2864699"]),
            "おろか": ("Kanjipedia records 痴か (おろか), a foolish or absorbed state, outside the standard-use readings. In that spelling the final か is kana. The undotted frozen label おろか is retained as source-only; the pinned JMdict query has no 痴か headword and is not used to invent one.", []),
        }),
}
