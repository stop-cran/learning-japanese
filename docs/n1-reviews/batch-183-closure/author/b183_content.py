"""Off-runtime B183 draft; independent review and delivery gates remain required."""
BASE = "fdca8eea714f51db318e1b7909c4eb8d698dccea"
MEMBERS = list("癒皇盟盲眉眼睦瞭矯硝")
WEBLIO_WORDS = {"焦眉", "親睦", "眼", "開眼"}
ADDITIONAL_FORMS = {
    "comparisons": ["王子", "組合", "合同", "欠点", "弱点", "欠陥", "加わる",
                    "親友", "瞳", "犬", "煙", "急ぎ", "緊急", "治療", "眼下"],
    "recognition": ["瞭らか", "癒える", "癒す", "癒やす",
                    "睦まじい", "睦む", "睦ぶ", "眉間"],
}
ADDITIONAL_IDS = {
    "眼": ["1604890", "2842931"],
    "開眼": ["1202590"],
    "焦眉": ["1853710"],
    "皇子": ["1693760"],
}
REUSES = {
    "天皇": {"spelling": "天皇", "entryId": "1582030", "senses": [1], "senseNumber": 1},
    "眼鏡": {"spelling": "眼鏡", "entryId": "1577670", "senses": [1], "senseNumber": 1},
    "目": {"spelling": "眼", "entryId": "1604890", "senses": [1], "senseNumber": 1},
    "誓う": {"spelling": "盟う", "entryId": "1381210", "senses": [1], "senseNumber": 1},
    "ガラス": {"spelling": "硝子", "entryId": "1040380", "senses": [1], "senseNumber": 1, "rare": True},
}
COMMON_EXTRA = {"皇": ["天皇"], "盟": ["誓う"], "眼": ["眼鏡", "目"], "硝": ["ガラス"]}
SUPPORT_SPELLINGS = {}
ROW_DISPLAY = {}
ROW_NOTES = {
    ("皇", "オウ"): "In おうじ, 皇 is おう and 子 is じ. The separate 天皇 is the established whole reading てんのう.",
    ("眼", "ゲン"): "The linked article uses かいげん for Buddhist consecration and figurative awakening; its separate かいがん reading also has an eyesight sense.",
}

# reading, entry, selected senses, title, type, tags, direct exclusions, body
words = {
    "治癒": ("ちゆ", "1316880", [1], "healing; recovery", "kango",
             "noun, suru-verb, health", ["治る", "治す", "回復", "直す"], """
## Meaning

治癒 means healing or recovery from an illness or injury. 治癒する is intransitive: the wound or illness is what heals.

- 傷が治癒するまで運動を控えた。 (きずがちゆするまでうんどうをひかえた。) — I avoided exercise until the wound healed.
- 医師は治癒の経過を確認した。 (いしはちゆのけいかをかくにんした。) — The doctor checked the progress of healing.

傷が治癒する presents the wound as healing. It is not the same construction as a person treating an injury.

## How the kanji combine

@治 and @癒 both contribute healing here. Their related meanings reinforce recovery: チ + ユ, ちゆ. Neither character supplies a long vowel in this word.

## Synonyms and antonyms

&治る (なおる) is the everyday verb for getting better or healing. &治す (なおす) is transitive, curing something. &回復 (かいふく) overlaps in recovery but also covers strength, economic conditions and other restored states.

## Distinctive meaning

治療 (ちりょう) names treatment; 治癒 concerns healing. Undergoing treatment does not itself establish that healing has occurred. 治癒まで (ちゆまで), "until healing," can refer to an outcome that has not happened yet, so read the whole sentence rather than treating every mention as a completed cure.
"""),
    "癒着": ("ゆちゃく", "1538760", [1, 2], "tissue adhesion; collusion", "kango",
             "noun, suru-verb, health, relationships", [], """
## Meaning

癒着 has a medical sense for tissues adhering to one another and a figurative sense for an improperly close, collusive relationship.

- 医師は手術後の癒着について説明した。 (いしはしゅじゅつごのゆちゃくについてせつめいした。) — The doctor explained adhesions after surgery.
- 報道は企業と行政の癒着を指摘した。 (ほうどうはきぎょうとぎょうせいのゆちゃくをしてきした。) — The report pointed out collusion between businesses and the administration.

The first example concerns tissues; the second criticizes a relationship between organizations. XとYの癒着 identifies the two sides involved.

## How the kanji combine

@癒 contributes a healing association and @着 attaching or sticking here: ユ + チャク, ゆちゃく. The established medical word concerns tissues joining together; its figurative use applies the attachment image to relationships.

## Synonyms and antonyms

&治癒 (ちゆ) means healing or recovery, not specifically adhesion. &親睦 (しんぼく) concerns friendly relations; it does not carry the collusion criticism of the second example.

## Distinctive meaning

Do not interpret 癒着 as a compliment meaning that two organizations are simply friendly. Conversely, the medical sense is not an accusation of misconduct. Context determines which meaning is intended; the characters do not make every attachment healthy or desirable.
"""),
    "皇帝": ("こうてい", "1280490", [1], "emperor", "kango",
             "noun, people, titles", ["天皇", "王", "国王"], """
## Meaning

皇帝 is the title "emperor." It is useful when reading about rulers of empires, including historical ones.

- 博物館には皇帝の肖像画があった。 (はくぶつかんにはこうていのしょうぞうががあった。) — The museum had a portrait of an emperor.
- その皇帝は長い間国を治めた。 (そのこうていはながいあいだくにをおさめた。) — That emperor ruled the country for a long time.

皇帝の connects the emperor to the portrait in the first sentence; は makes the emperor the topic in the second.

## How the kanji combine

@皇 and @帝 both have imperial-ruler associations. Their related meanings reinforce the title: コウ + テイ, こうてい. The two characters do not identify two different people.

## Synonyms and antonyms

&天皇 (てんのう) is the established modern Japanese imperial title. &王 (おう) and &国王 (こくおう) concern a king or sovereign. These titles overlap in their reference to rulers, but established names depend on the country and period.

## Distinctive meaning

皇帝 is broader than Japan's title 天皇; do not replace 天皇 automatically with 皇帝 in ordinary reference to the Japanese emperor. Nor does an imperial title alone establish the ruler's actual political powers.
"""),
    "皇子": ("おうじ", "1280410", [1], "imperial prince", "kango",
             "noun, people, royalty", ["王子"], """
## Meaning

皇子, read おうじ here, means an imperial prince, a son of an emperor.

- この物語には若い皇子が登場する。 (このものがたりにはわかいおうじがとうじょうする。) — A young imperial prince appears in this story.
- 皇子の名前を歴史の本で調べた。 (おうじのなまえをれきしのほんでしらべた。) — I looked up the imperial prince's name in a history book.

The first sentence introduces the person; the second uses 皇子の to specify whose name was looked up.

## How the kanji combine

@皇 contributes imperial or emperor and @子 child: an emperor's son. 皇 is おう and 子 is じ in the complete reading おうじ. Keep the long おう; this is not おじ.

## Synonyms and antonyms

&王子 has the same reading おうじ and the broader English translation "prince," especially a king's son. &皇帝 names the emperor rather than the prince. 皇太子 (こうたいし), "crown prince," specifically concerns the succession role.

## Distinctive meaning

Being a 皇子 does not by itself mean being heir to the throne. In historical writing, 皇子 can also be read みこ; the dictionary records that in a separate family for an emperor's child. This article selects the おうじ prince sense, not every reading or title used for the imperial family.
"""),
    "同盟": ("どうめい", "1599290", [1], "alliance; union", "kango",
             "noun, suru-verb, organizations", ["連合", "組合", "合同"], """
## Meaning

同盟 is an alliance or union formed to pursue a shared purpose. It can concern countries, political groups or other organizations.

- 二つの国が同盟を結んだ。 (ふたつのくにがどうめいをむすんだ。) — The two countries formed an alliance.
- その同盟には三つの団体が参加している。 (そのどうめいにはみっつのだんたいがさんかしている。) — Three organizations participate in that alliance.

同盟を結ぶ is a useful phrase for forming an alliance. 同盟する is also recorded as an intransitive する-verb.

## How the kanji combine

@同 contributes sameness or shared purpose and @盟 a pledge or alliance. Together they suggest parties bound by a common commitment: ドウ + メイ, どうめい.

## Synonyms and antonyms

&連合 (れんごう) overlaps in union or coalition. &組合 (くみあい) is an association or union, often of people with shared interests. &加盟 (かめい) names joining an association or agreement, rather than the alliance itself.

## Distinctive meaning

同盟 does not require the parties to become one country or one organization. It also does not by itself specify military action: the purpose comes from context. The same spelling has a historical organization-name use, but that is not the general alliance sense selected here.
"""),
    "加盟": ("かめい", "1190580", [1], "joining an association", "kango",
             "noun, suru-verb, organizations", ["参加", "加わる"], """
## Meaning

加盟 means joining an association, federation or agreement. 加盟する is intransitive: **joining person or organization が + association に加盟する**.

- この国は国際機関に加盟した。 (このくにはこくさいきかんにかめいした。) — This country joined an international organization.
- 私たちの団体はその連盟に加盟している。 (わたしたちのだんたいはそのれんめいにかめいしている。) — Our organization is a member of that federation.

In the second example, 加盟している describes the resulting membership, not someone physically entering a room.

## How the kanji combine

@加 contributes adding or joining and @盟 an alliance or association: joining that association. カ + メイ gives かめい. Learn the に pattern above rather than assuming 加 makes this a transitive verb.

## Synonyms and antonyms

&参加 (さんか) broadly means participation; attending a single event need not make someone a member. &加わる (くわわる) also means joining or becoming part of something. &同盟 (どうめい) is an alliance, whereas 加盟 names joining.

## Distinctive meaning

加盟 commonly concerns membership in a larger body or accession to an agreement, not just taking part in an activity once. It does not itself say that every member has equal powers or obligations. Read the actual organization or agreement named with に.
"""),
    "盲導犬": ("もうどうけん", "1534290", [1], "guide dog", "kango",
               "noun, animals, assistance", [], """
## Meaning

盲導犬 is a guide dog that assists a blind or visually impaired person.

- 駅で盲導犬を見かけた。 (えきでもうどうけんをみかけた。) — I saw a guide dog at the station.
- この本は盲導犬の仕事を紹介している。 (このほんはもうどうけんのしごとをしょうかいしている。) — This book describes the work of guide dogs.

In the first example, で marks where the dog was seen. In the second, の connects the dog to its work.

## How the kanji combine

@盲 supplies the association with being unable to see, @導 guiding and @犬 dog. The established compound names a dog that guides a person, not a dog that is blind. モウ + ドウ + ケン gives もうどうけん.

## Synonyms and antonyms

&犬 (いぬ) is the broader everyday dog word. 盲導犬 specifies an assistance role; not every pet or trained dog is a 盲導犬.

## Distinctive meaning

Learn 盲導犬 as the established complete word. It does not license using every older word containing 盲 to refer to a person. In particular, the separate reading めくら is sensitive and can be offensive when applied to people; it is not the reading used here.
"""),
    "盲点": ("もうてん", "1534280", [1, 2], "blind spot; overlooked weakness", "kango",
             "noun, perception, problems", ["弱点", "欠点", "欠陥"], """
## Meaning

盲点 is a blind spot. It can be the part of the retina that does not respond to light, or a point that people overlook in their thinking or arrangements.

- 授業で目の盲点について学んだ。 (じゅぎょうでめのもうてんについてまなんだ。) — We learned about the eye's blind spot in class.
- 話し合いで計画の盲点が見つかった。 (はなしあいでけいかくのもうてんがみつかった。) — The discussion revealed an overlooked weakness in the plan.

The first sentence concerns vision. The second uses the same image for something that escaped attention.

## How the kanji combine

@盲 contributes not seeing and @点 a point or area: a point that is not seen. モウ + テン gives もうてん. The figurative "point" need not be a visible dot.

## Synonyms and antonyms

&弱点 (じゃくてん) and &欠点 (けってん) name weak points or shortcomings. &欠陥 (けっかん) is a defect or flaw. These overlap in some plan or system contexts, while 盲点 emphasizes what is missed.

## Distinctive meaning

Calling something a 盲点 does not claim that anyone has impaired vision. Nor is every area hidden behind an object necessarily the retinal blind spot. Keep the physical and figurative senses tied to the actual subject.

Senses: [Kanjipedia, 盲点](https://www.kanjipedia.jp/kotoba/0006727400).
"""),
    "眉": ("まゆ", "1486270", [1], "eyebrow", "wago",
           "noun, body", [], """
## Meaning

眉 means an eyebrow or eyebrows. Japanese does not require a separate plural form here.

- 鏡を見ながら眉を整えた。 (かがみをみながらまゆをととのえた。) — I tidied my eyebrows while looking in the mirror.
- 彼女は眉をひそめた。 (かのじょはまゆをひそめた。) — She furrowed her brow.

眉をひそめる describes drawing the brows together; the situation may suggest worry or disapproval. It is not an instruction to hide one's eyebrows.

## How the kanji combine

This is the single character @眉 with the native reading まゆ. There is no compound to divide. The dictionary also records the old reading まみえ; まゆ is the reading used in these examples.

## Synonyms and antonyms

眉毛 (まゆげ) also means eyebrow. 眉間 (みけん) is the area between the eyebrows, not another name for one eyebrow. &目 (め) is the eye itself.

## Distinctive meaning

Eyebrows are above the eyes; eyelashes are まつげ, a different word. In 眉をひそめる, を marks the brows being drawn together. The expression can describe a reaction without identifying exactly what the person is thinking.
"""),
    "焦眉": ("しょうび", "1656690", [1], "pressing urgency", "kango",
             "noun, urgency, formal", [], """
## Meaning

焦眉 concerns an urgent situation or danger close at hand. A useful expression is **焦眉の問題** (しょうびのもんだい), "an urgent problem."

- 水の確保が焦眉の問題となった。 (みずのかくほがしょうびのもんだいとなった。) — Securing water became an urgent problem.
- 会議では焦眉の問題を先に話し合った。 (かいぎではしょうびのもんだいをさきにはなしあった。) — At the meeting, we discussed the urgent problem first.

焦眉の qualifies 問題 in both examples. This is a more formal expression than simply saying that something must be done soon.

## How the kanji combine

@焦 contributes scorching and @眉 eyebrows. The traditional image is danger so close that fire could scorch the eyebrows; the established meaning is urgency, not an ordinary description of eyebrow grooming. ショウ + ビ gives しょうび.

## Synonyms and antonyms

焦眉の急 (しょうびのきゅう) is another established expression for urgent need. 緊急 (きんきゅう), "urgent; emergency," is related vocabulary. &眉 (まゆ) alone names the eyebrow and does not mean urgency.

## Distinctive meaning

The fire image is figurative in the examples: no eyebrows are actually burning. 焦眉 is not a general replacement for "soon" or a statement that a person feels impatient. Use it for the pressing situation, especially in the の phrases introduced here.

Image and usage: [Digital Daijisen, 焦眉](https://www.weblio.jp/content/焦眉), しょうび heading and its short 焦眉の問題 example.
"""),
    "眼": ("まなこ", "2662230", [1], "eye; eyeball", "wago",
           "noun, body", ["目", "瞳"], """
## Meaning

眼 is read **まなこ** in this article and means an eye or eyeball. It is useful in descriptive expressions such as 寝ぼけ眼 (ねぼけまなこ), sleepy or half-awake eyes.

- 彼は眼を大きく見開いた。 (かれはまなこをおおきくみひらいた。) — He opened his eyes wide.
- 寝ぼけ眼で時計を見た。 (ねぼけまなこでとけいをみた。) — I looked at the clock with sleepy eyes.

The second sentence describes the person's sleepy-eyed state; it does not name a medical condition.

## How the kanji combine

@眼 writes the whole native reading まなこ here. This is a single-character word, not an on-reading compound. The same spelling also has other readings, including め and がん, in their own lexical uses.

## Synonyms and antonyms

&目 (め) is the ordinary everyday eye word and also recognizes the spelling 眼 for the eye sense. &瞳 (ひとみ) often concerns the pupil but can also mean the eyes. Do not invent a rule that まなこ always means only the dark pupil.

## Distinctive meaning

The dictionary records older insight and field-of-vision senses separately. This article selects the physical-eye sense. Recognize まなこ in its complete expressions rather than replacing every occurrence of 目 with it.

Usage: [Digital Daijisen, 眼](https://www.weblio.jp/content/眼), the まなこ heading; [Kanjipedia, 眼](https://www.kanjipedia.jp/kotoba/0001162900).
"""),
    "眼科": ("がんか", "1217150", [1], "ophthalmology; eye medicine", "kango",
             "noun, health, medicine", [], """
## Meaning

眼科 is ophthalmology, the branch of medicine concerned with the eyes. In practical conversation it can identify the eye department or practice one visits.

- 目が痛いので、眼科に行った。 (めがいたいので、がんかにいった。) — My eye hurt, so I went to an eye clinic.
- 姉は眼科で働いている。 (あねはがんかではたらいている。) — My older sister works in an ophthalmology department.

In the first sentence, に marks the destination. In the second, で locates the work. Neither sentence alone says whether the institution is a standalone clinic or part of a hospital.

## How the kanji combine

@眼 contributes eye and @科 a department or branch of study: the eye-medicine branch. ガン + カ gives がんか.

## Synonyms and antonyms

&目 (め) names the eye itself. 眼科医 (がんかい) names an ophthalmologist, a doctor in this specialty; 眼科 alone is not normally a countable person.

## Distinctive meaning

Do not confuse 眼科 with the same-sounding 眼下 (がんか), "below one's eyes." Context and spelling distinguish the medical specialty from a view beneath someone.
"""),
    "開眼": ("かいげん", "1202590", [1, 2, 4], "awakening; Buddhist consecration", "kango",
             "noun, suru-verb, religion, understanding", [], """
## Meaning

開眼, read **かいげん** here, can mean awakening to a truth or grasping the essence of an art. In Buddhism it also names the consecration of a newly made image, traditionally by completing its eyes.

- 奈良で大仏の開眼について学んだ。 (ならでだいぶつのかいげんについてまなんだ。) — In Nara, I learned about the consecration of the Great Buddha.
- 長年の練習の末、演技に開眼した。 (ながねんのれんしゅうのすえ、えんぎにかいげんした。) — After years of practice, I grasped the essence of acting.

The first sentence concerns a religious ceremony. The second describes a breakthrough in understanding, not a change in eyesight. The field can be marked with に, as in 演技に開眼する.

## How the kanji combine

@開 contributes opening and @眼 eyes: カイ + ゲン, かいげん. The eye-opening image extends to understanding and has a specific ceremonial use.

## Synonyms and antonyms

理解 (りかい), "understanding," is a broader everyday term. 開眼 can emphasize a deeper realization or mastery rather than any routine understanding of an instruction.

## Distinctive meaning

**かいがん** is another reading. It is used for gaining or restoring eyesight and is also recorded for figurative awakening. Do not treat the two readings as interchangeable in every sense: the Buddhist image-consecration sense taught here uses かいげん. The kana readings supplied with the examples identify the intended use.

Reading and sense distinctions: [Digital Daijisen, 開眼](https://www.weblio.jp/content/開眼), separate かいがん and かいげん headings; [Kanjipedia, 開眼](https://www.kanjipedia.jp/kotoba/0000807100).
"""),
    "親睦": ("しんぼく", "1365370", [1], "friendly relations; friendship", "kango",
             "noun, suru-verb, relationships", ["友情", "友好", "仲良し", "親しい"], """
## Meaning

親睦 means friendly relations or friendship, especially when people get to know one another and foster goodwill.

- 交流会で会員同士の親睦を深めた。 (こうりゅうかいでかいいんどうしのしんぼくをふかめた。) — At the social gathering, the members strengthened their friendly relations.
- 来週、職場の親睦会を開く。 (らいしゅう、しょくばのしんぼくかいをひらく。) — Next week, we will hold a workplace social gathering.

親睦を深める means to deepen friendly relations. 親睦会 (しんぼくかい) names a gathering intended to promote them. The dictionary also records 親睦する; the noun phrases above are useful starting patterns.

## How the kanji combine

@親 contributes closeness and @睦 being on friendly terms. Their related meanings reinforce getting along: シン + ボク, しんぼく. 親 does not mean "parent" in this compound.

## Synonyms and antonyms

&友情 (ゆうじょう) concerns the bond or feeling of friendship. &仲良し (なかよし) can describe close friendship or a close friend, while &親しい (したしい) is an adjective. They overlap in friendly relationships without sharing every grammatical construction.

## Distinctive meaning

A 親睦会 expresses the gathering's social purpose; it does not prove that everyone is already a close friend. 親睦 is not the name of a friend and does not by itself require romance or a family connection.

Usage: [Digital Daijisen, 親睦](https://www.weblio.jp/content/親睦), しんぼく heading.
"""),
    "明瞭": ("めいりょう", "1532620", [1], "clear; distinct; articulate", "kango",
             "noun, na-adjective, communication", ["明らか", "明確", "はっきり"], """
## Meaning

明瞭 means clear or distinct, including speech that is easy to make out. It is a な-adjective: 明瞭な before a noun, 明瞭だ or 明瞭です as a predicate, and 明瞭に before a verb.

- 彼女の発音は明瞭だ。 (かのじょのはつおんはめいりょうだ。) — Her pronunciation is clear.
- 質問には明瞭に答えてください。 (しつもんにはめいりょうにこたえてください。) — Please answer the questions clearly.

The first example describes pronunciation; the second asks for an answer that can be clearly understood.

## How the kanji combine

@明 and @瞭 both contribute clarity. Their related meanings reinforce being clear or distinct. メイ + リョウ gives めいりょう, with the small ょ and final う.

## Synonyms and antonyms

&明確 (めいかく) emphasizes being clearly defined or definite; &明らか (あきらか) often presents something as evident. &はっきり also expresses clarity with different grammar. These are tendencies, not rigid compartments: the meanings can overlap.

## Distinctive meaning

Clear speech need not be loud, and a clearly stated answer can still be wrong. 明瞭 describes clarity, not automatic truth. 不明瞭 (ふめいりょう) supplies the direct negative idea, "unclear; indistinct."
"""),
    "矯正": ("きょうせい", "1237800", [1], "correction; straightening", "kango",
             "noun, suru-verb, correction", ["修正", "直す"], """
## Meaning

矯正 is correction of a defect, fault or undesirable condition. 矯正する is transitive: the thing corrected takes を. Straightening teeth is one familiar use.

- 歯並びを矯正するために通院している。 (はならびをきょうせいするためにつういんしている。) — I am attending appointments to straighten my teeth.
- 姿勢の矯正について説明を受けた。 (しせいのきょうせいについてせつめいをうけた。) — I received an explanation about correcting posture.

The first sentence states a purpose, not that the teeth are already straight. In the second, の specifies what the correction concerns.

## How the kanji combine

@矯 contributes straightening or correcting and @正 correctness. Their related meanings reinforce putting something right: キョウ + セイ, きょうせい.

## Synonyms and antonyms

&修正 (しゅうせい) overlaps in correction or revision, often of text, figures or a plan. &直す (なおす) is a broader verb for fixing or correcting. The appropriate word depends on what is being changed.

## Distinctive meaning

Do not confuse 矯正 with **強制** (きょうせい), compulsion or coercion. Their identical pronunciation does not make "straightening" and "forcing someone" the same meaning. The word 矯正 also does not guarantee that the intended correction succeeds.
"""),
    "硝酸": ("しょうさん", "1351170", [1], "nitric acid", "kango",
             "noun, chemistry", [], """
## Meaning

硝酸 is nitric acid. It names a particular chemical substance, not every acid or every sour-tasting material.

- 教科書で硝酸について読んだ。 (きょうかしょでしょうさんについてよんだ。) — I read about nitric acid in a textbook.
- 瓶のラベルには「硝酸」と書いてあった。 (びんのらべるには「しょうさん」とかいてあった。) — The bottle's label said "nitric acid."

The first sentence concerns reading about the substance. The second reports the label, not a procedure for using it.

## How the kanji combine

@硝 supplies the nitrate or saltpeter association, and @酸 acid. The first element identifies the kind of acid. ショウ + サン gives しょうさん.

## Synonyms and antonyms

硝酸塩 (しょうさんえん) means a nitrate salt; 硝石 (しょうせき) means saltpeter. These are related chemical names, not interchangeable names for nitric acid. &硝煙 (しょうえん) is gunpowder smoke, a different complete word containing 硝.

## Distinctive meaning

The 酸 character also has a sourness association, but that is not permission to identify chemicals by taste. Learn the established substance name. Nothing in these vocabulary examples is an instruction for handling or making it.
"""),
    "硝煙": ("しょうえん", "1351160", [1], "gunpowder smoke", "kango",
             "noun, smoke", ["煙"], """
## Meaning

硝煙 means smoke produced by burning gunpowder. It occurs in descriptions of firing, explosions and their aftermath.

- 発砲のあと、硝煙が漂っていた。 (はっぽうのあと、しょうえんがただよっていた。) — After the firing, gunpowder smoke hung in the air.
- その小説は硝煙のにおいを描写している。 (そのしょうせつはしょうえんのにおいをびょうしゃしている。) — The novel describes the smell of gunpowder smoke.

In the first sentence, が marks the drifting smoke. In the second, の specifies which smell the novel describes.

## How the kanji combine

@硝 contributes gunpowder here and @煙 smoke: smoke from gunpowder. ショウ + エン gives しょうえん. Keep both vowels across うえ.

## Synonyms and antonyms

&煙 (けむり) is the broader smoke word. 硝煙 identifies the source, so it is not the normal term for cigarette smoke or steam. &硝酸 (しょうさん) is nitric acid, not this smoke.

## Distinctive meaning

硝煙 names the smoke rather than the sound of a shot or the weapon itself. A literary description of 硝煙 may evoke a battle scene, but the word alone does not establish who fired or why.

Usage: [Kanjipedia, 硝煙](https://www.kanjipedia.jp/kotoba/0003416800).
"""),
}

# title, distractors, direct exclusions, selected examples, meaning, mnemonic, notes, source-only rows
cards = {
    "癒": ("heal; recovery", ["輸", "愉", "病"], ["治", "療"],
        {"ユ": ["治癒", "癒着"]},
        "癒 concerns healing or relief. &治癒 names healing or recovery; &癒着 has a tissue-adhesion sense and a separate collusion sense. The illness-side radical is 疒. A shared healing character does not make every compound a description of a good outcome.",
        "Notice 愈 inside the illness-side enclosure. Picture someone recovering within a place of care. This is a modern memory image, not a claim about the character's historical formation.",
        "- @治 and @療 overlap in healing. @輸 concerns transport and @愉 delight; their similar right-hand shapes do not make them healing characters. @病 concerns illness rather than healing and has a simpler interior.\n- 癒える is intransitive; 癒す and 癒やす write the same transitive word いやす. The kana boundary differs between those two spellings.\n- The reading rows marked source-only are for recognition, not reading-quiz practice.",
        {
            "い.える": ("癒える (いえる) — heal; recover, an intransitive verb. 癒 writes い and える remains kana. Source-only here.", ["1538740"]),
            "いや.す": ("癒す (いやす) — heal or soothe something, a transitive godan verb. 癒 writes いや and す remains kana. Source-only here.", ["1538750"]),
            "い.やす": ("癒やす (いやす) — the same word as 癒す with a different kana boundary: 癒 writes い and やす remains kana. Source-only here.", ["1538750"]),
        }),
    "皇": ("emperor; imperial ruler", ["星", "呈", "旺"], ["帝", "王", "君"],
        {"コウ": ["皇帝"], "オウ": ["皇子"]},
        "皇 has imperial-ruler associations. &皇帝 is an emperor, &皇子 an imperial prince, and &天皇 the Japanese emperor's established title. 白 is the indexing radical in this nine-stroke character.",
        "The modern shape has 白 above a 王-like base. Imagine an imperial emblem above a throne. This is only a memory aid, not a derivation from 'white king'.",
        "- @帝 and @王 overlap in ruler meanings; @君 can also mean a ruler. @星 is a star, @呈 presenting or offering, and @旺 flourishing.\n- 天皇 is てんのう. Its sound change is explained in the linked word article; do not invent a general 皇 reading ノウ from it.\n- Kanjipedia also lists the outside-table readings きみ and すめらぎ. These are recognition information, not new practice keys here.",
        {}),
    "盟": ("alliance; oath", ["明", "血", "盛"], ["誓", "約", "契"],
        {"メイ": ["同盟", "加盟"]},
        "盟 concerns pledging or forming an alliance. &同盟 names an alliance and &加盟 joining an association or agreement. Its indexing radical is 皿, the dish-shaped bottom component.",
        "Find 明 over 皿 and imagine people making a shared pledge around a dish. This is a modern-shape mnemonic, not a historical account.",
        "- @誓 and @約 overlap in vows and promises; @契 also concerns pledges or agreements. Different English labels do not make these safe opposing answers.\n- Kanjipedia and JMdict also recognize 盟う (ちかう), a spelling of &誓う. In that spelling 盟 writes ちか and う remains kana; the usual article identity is unchanged.\n- @明 means bright or clear, @血 blood and @盛 thriving or heaping up. A visible component is not automatically the meaning of the whole character.",
        {}),
    "盲": ("blindness; unable to see", ["目", "日", "白"], [],
        {"モウ": ["盲導犬", "盲点"]},
        "盲 concerns being unable to see. &盲導犬 is a guide dog and &盲点 a blind spot, including a figurative point that is overlooked. The eye radical 目 appears at the bottom.",
        "Notice 亡 over 目. Remember the bottom eye shape and use the complete words 盲導犬 and 盲点 as anchors. This is a shape aid, not a judgment about a person's abilities or an etymological claim.",
        "- The dictionary reading めくら is sensitive and can be offensive when used for people. Recognize it in older material; do not use it as the everyday model for addressing or describing someone.\n- Kanjipedia also records ボウ and くらい outside the standard-use table. They are additional recognition information, not new quiz selections.\n- Compare @目, eye, with @日, sun or day, and @白, white. 盲 adds the 亡-shaped top to 目; 日 has only one inner stroke, and 白 has its own short stroke above the box.",
        {"めくら": ("盲 (めくら) — an older, sensitive term for blindness or a blind person. Source-only recognition here, not a recommended everyday expression or a reading-quiz target.", ["1584760"])}),
    "眉": ("eyebrow; brow", ["尾", "声", "看"], [],
        {"ビ": ["焦眉"], "まゆ": ["眉"]},
        "眉 is the eyebrow or brow. &眉 (まゆ) is the everyday word; &焦眉 (しょうび) uses the eyebrow image in an expression of pressing urgency. The indexing radical is 目.",
        "Notice the eye-shaped lower part with strokes extending above it. Picture a brow above an eye. This is a modern visual mnemonic rather than a reconstruction of the earliest form.",
        "- ミ appears in 眉間 (みけん), the area between the eyebrows, not an eyelash. Kanjipedia also notes びかん for that word.\n- @尾 is a tail, @声 a voice and @看 watching or looking. Similar upper strokes do not make them eyebrow words.\n- Source-only means the reading is retained for recognition here, not selected for reading questions.",
        {"ミ": ("眉間 (みけん) — the area between the eyebrows; 眉 is み and 間 is けん. Source-only here.", ["1486290"])}),
    "眼": ("eye; vision; discernment", ["銀", "根", "限"], ["目", "瞳"],
        {"ガン": ["眼科"], "ゲン": ["開眼"], "まなこ": ["眼"]},
        "眼 concerns eyes and seeing, and can extend to discernment or a main focus. &眼科 is eye medicine; &開眼 uses an eye-opening image. 目 is the eye radical on the left.",
        "Compare the eye-side shape with the left sides in 銀, 根 and 限. Imagine an eye examining something closely. This is a modern memory aid, not a historical derivation.",
        "- @目 overlaps in eye meanings; @瞳 can mean a pupil or the eyes. Do not force them into perfectly separate anatomical compartments.\n- &眼鏡 is the whole special reading めがね. It is not ガン plus キョウ, and it does not establish a general がね reading for 鏡.\n- @銀 means silver, @根 root or foundation, and @限 a limit. Their similar right sides do not give them an eye meaning.",
        {"め": ("眼 (め) — eye; see &目. Recognize this alternate spelling, but keep 目 as the everyday model. Source-only here means recognition rather than reading-quiz practice; not every use of 目 can be written 眼.", ["1604890"])}),
    "睦": ("friendly harmony; get along", ["陸", "眼", "眠"], ["親", "和", "友", "仲"],
        {"ボク": ["親睦"]},
        "睦 concerns getting along and friendly closeness. &親睦 (しんぼく) means friendly relations. 和睦 (わぼく) concerns reconciliation or peace. The indexing radical is 目 on the left.",
        "Notice the eye-side shape beside the component also visible on the right of 陸. Picture neighbors looking at one another on friendly terms. This is a mnemonic, not etymology.",
        "- @親, @和, @友 and @仲 overlap in closeness, harmony or friendly relations; their vocabulary is not freely interchangeable in every sentence.\n- @陸 is land, @眼 an eye, and @眠 sleep. Keep the left-hand component distinct from 陸.\n- The source-only readings below remain recognition information, not practice questions. Missing word-priority tags do not establish that a word is archaic.",
        {
            "モク": ("モク is a dictionary on reading, marked outside the standard-use table by Kanjipedia. The linked example 親睦 uses ボク; no modern example is asserted for モク here. Source-only.", []),
            "むつ.まじい": ("睦まじい (むつまじい) — harmonious or affectionate, as of a couple or family. 睦 writes むつ; まじい remains kana. Source-only here.", ["1521880"]),
            "むつ.む": ("睦む (むつむ) — be on friendly terms; get along, an intransitive godan verb. Source-only here.", ["2039530"]),
            "むつ.ぶ": ("睦ぶ (むつぶ) — be on friendly terms; get along, also an intransitive godan verb. Source-only here.", ["2039520"]),
        }),
    "瞭": ("clear; distinct", ["療", "涼", "僚"], ["明", "確"],
        {"リョウ": ["明瞭"]},
        "瞭 concerns clarity or being distinctly visible. &明瞭 (めいりょう) describes something clear or distinct. The indexing radical is 目 on the left.",
        "Compare the eye-side shape with the different left sides of 療, 涼 and 僚. Imagine bringing a blurred view into focus. This is a modern mnemonic, not a historical explanation.",
        "- @明 and @確 overlap in clarity or certainty. @療 concerns healing, @涼 coolness and @僚 a colleague.\n- The special spelling 瞭らか is recorded by Kanjipedia, outside the standard-use readings. The usual &明らか article remains a separate primary spelling; absence from the pinned JMdict query does not make 瞭らか nonexistent.\n- Source-only below means recognition information, not a reading question.",
        {"あきらか": ("瞭らか (あきらか) — clear; distinctly visible. Kanjipedia divides it あき-らか: 瞭 writes あき and らか remains kana. Read the whole word あきらか, but write らか in kana; source-only here.", [])}),
    "矯": ("straighten; correct", ["橋", "矢", "短"], ["正", "直", "改"],
        {"キョウ": ["矯正"]},
        "矯 concerns straightening or correcting a distortion or fault, as in &矯正. It also has a pretence branch in 矯飾 (きょうしょく), affectation. 矢 is the arrow radical on the left.",
        "Notice 矢 beside the right-hand component also seen in 橋. Imagine straightening a bent arrow. This is a modern memory aid, not a claim that every word containing 矯 is about arrows.",
        "- @正 and @直 overlap in correcting or straightening; @改 can concern reform. These do not form safe opposing meaning choices.\n- @橋 is a bridge, @矢 an arrow and @短 short. Keep the arrow-side strokes when writing 矯.\n- 矯める can mean bending something into the desired shape as well as straightening it. Its source-only row is recognition information, not a quiz selection.",
        {"た.める": ("矯める (ためる) — straighten, bend into shape, or correct faults; a transitive ichidan verb. 矯 writes た and める remains kana. Source-only here.", ["1237770"])}),
    "硝": ("saltpeter; gunpowder", ["消", "宵", "削"], [],
        {"ショウ": ["硝酸", "硝煙"]},
        "硝 occurs in nitrate or saltpeter vocabulary and gunpowder-related words. &硝酸 is nitric acid and &硝煙 gunpowder smoke. 石 is the stone radical on the left.",
        "Notice 石 beside the right-hand component also seen in 消 and 宵. Picture a labeled mineral sample. This is a memory aid, not a chemical formula or a historical derivation.",
        "- Rare 硝子 is a spelling of &ガラス, the loanword for glass. ガラス belongs to the whole word; do not assign ガ or ラス as separate character readings.\n- @消 concerns erasing or extinguishing, @宵 early evening and @削 shaving or paring. A shared component does not make their meanings chemical.\n- 硝石 (しょうせき) is saltpeter; learn the complete substance name rather than treating every compound with 硝 as the same chemical.",
        {}),
}
